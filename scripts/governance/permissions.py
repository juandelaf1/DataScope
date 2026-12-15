"""Fail-closed, per-operation source permission gate.

The source registry is the single source of truth. A source may only be used when
the registry row is reviewed, the requested operation is explicitly allowed, and
any review expiry has not passed. Unknown sources and invalid registries are
denied: callers must not fall back to an unguarded path.
"""
from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from datetime import UTC, date, datetime
from enum import StrEnum
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_REGISTRY = ROOT / "data" / "source_registry.csv"


class Permission(StrEnum):
    """Independent operations that can be authorized by the registry."""

    ACCESS = "allow_access"
    COLLECTION = "allow_collection"
    STORAGE = "allow_storage"
    PROCESSING = "allow_processing"
    RETENTION = "allow_retention"
    REDISTRIBUTION = "allow_redistribution"


PERMISSION_COLUMNS: dict[Permission, str] = {
    Permission.ACCESS: "allow_access",
    Permission.COLLECTION: "allow_collection",
    Permission.STORAGE: "allow_storage",
    Permission.PROCESSING: "allow_processing",
    Permission.RETENTION: "allow_retention",
    Permission.REDISTRIBUTION: "allow_redistribution",
}

# A source is not usable merely because a row exists. Terms must have been
# reviewed and the license must not be in a non-approved state.
NON_APPROVED_TERMS = {"", "pending", "review_required", "restricted", "blocked"}
NON_APPROVED_LICENSE = {"", "unknown", "review_required", "restricted", "blocked"}
NON_APPROVED_REDISTRIBUTION = {
    "",
    "unknown",
    "review_required",
    "restricted",
    "blocked",
    "quarantine",
}

REQUIRED_COLUMNS = {
    "source_id",
    "license_status",
    "terms_review_status",
    "redistribution_status",
    "authorization_expires_at",
    "authorization_evidence",
    *PERMISSION_COLUMNS.values(),
}


class RegistryError(RuntimeError):
    """The source registry is missing or invalid; access must fail closed."""


class PermissionDenied(PermissionError):
    """A concrete source operation was denied."""

    def __init__(self, source_id: str, permission: Permission, reason: str):
        self.source_id = source_id
        self.permission = permission
        self.reason = reason
        super().__init__(f"{source_id}: {permission.value} denied: {reason}")


@dataclass(frozen=True)
class SourcePolicy:
    source_id: str
    permissions: frozenset[Permission]
    expires_at: date | None
    evidence: str
    license_status: str
    terms_review_status: str
    redistribution_status: str


@dataclass(frozen=True)
class AccessDecision:
    allowed: bool
    source_id: str
    permission: Permission
    reason: str
    expires_at: date | None = None


def _parse_bool(value: str, column: str, source_id: str) -> bool:
    normalized = (value or "").strip().lower()
    if normalized in {"true", "1", "yes"}:
        return True
    if normalized in {"false", "0", "no", ""}:
        return False
    raise RegistryError(
        f"invalid boolean for {column} in source {source_id!r}: {value!r}"
    )


def _parse_expiry(value: str, source_id: str) -> date | None:
    text = (value or "").strip()
    if not text:
        return None
    try:
        return date.fromisoformat(text)
    except ValueError as exc:
        raise RegistryError(
            f"invalid authorization_expires_at for source {source_id!r}: {text!r}"
        ) from exc


def load_registry(path: str | Path | None = None) -> dict[str, SourcePolicy]:
    """Load and validate the source registry.

    Raises RegistryError on missing files, missing columns, duplicate source IDs
    or malformed values. Callers must treat this as a denial, never as permission.
    """
    registry_path = Path(path) if path is not None else DEFAULT_REGISTRY
    if not registry_path.is_file():
        raise RegistryError(f"source registry not found: {registry_path}")

    with registry_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        missing = sorted(REQUIRED_COLUMNS - fields)
        if missing:
            raise RegistryError(
                "source registry is missing required columns: " + ", ".join(missing)
            )
        policies: dict[str, SourcePolicy] = {}
        for row in reader:
            source_id = (row.get("source_id") or "").strip()
            if not source_id:
                raise RegistryError("source registry contains an empty source_id")
            if source_id in policies:
                raise RegistryError(f"duplicate source_id in registry: {source_id}")
            permissions = frozenset(
                permission
                for permission, column in PERMISSION_COLUMNS.items()
                if _parse_bool(row.get(column, ""), column, source_id)
            )
            policies[source_id] = SourcePolicy(
                source_id=source_id,
                permissions=permissions,
                expires_at=_parse_expiry(
                    row.get("authorization_expires_at", ""), source_id
                ),
                evidence=(row.get("authorization_evidence") or "").strip(),
                license_status=(row.get("license_status") or "").strip(),
                terms_review_status=(row.get("terms_review_status") or "").strip(),
                redistribution_status=(
                    row.get("redistribution_status") or ""
                ).strip(),
            )
    if not policies:
        raise RegistryError("source registry contains no sources")
    return policies


class PermissionGate:
    """Authorize one concrete operation against the source registry."""

    def __init__(
        self,
        registry_path: str | Path | None = None,
        *,
        policies: dict[str, SourcePolicy] | None = None,
        audit_log: str | Path | None = None,
        today: date | None = None,
    ):
        self.registry_path = Path(registry_path) if registry_path else DEFAULT_REGISTRY
        self._policies = policies
        self.audit_log = Path(audit_log) if audit_log else None
        self._today = today

    def _today_date(self) -> date:
        return self._today or datetime.now(UTC).date()

    def _get_policies(self) -> dict[str, SourcePolicy]:
        if self._policies is None:
            self._policies = load_registry(self.registry_path)
        return self._policies

    def check(self, source_id: str, permission: Permission) -> AccessDecision:
        """Return an auditable decision. Invalid configuration raises RegistryError."""
        policies = self._get_policies()
        policy = policies.get(source_id)
        if policy is None:
            decision = AccessDecision(
                False, source_id, permission, "unknown source is denied by default"
            )
        elif policy.terms_review_status in NON_APPROVED_TERMS:
            decision = AccessDecision(
                False,
                source_id,
                permission,
                f"terms review status is {policy.terms_review_status or 'missing'}",
                policy.expires_at,
            )
        elif policy.license_status in NON_APPROVED_LICENSE:
            decision = AccessDecision(
                False,
                source_id,
                permission,
                f"license status is {policy.license_status or 'missing'}",
                policy.expires_at,
            )
        elif policy.expires_at is not None and policy.expires_at < self._today_date():
            decision = AccessDecision(
                False,
                source_id,
                permission,
                f"authorization expired on {policy.expires_at.isoformat()}",
                policy.expires_at,
            )
        elif permission not in policy.permissions:
            decision = AccessDecision(
                False,
                source_id,
                permission,
                f"{permission.value} is not granted",
                policy.expires_at,
            )
        elif (
            permission is Permission.REDISTRIBUTION
            and policy.redistribution_status in NON_APPROVED_REDISTRIBUTION
        ):
            decision = AccessDecision(
                False,
                source_id,
                permission,
                "redistribution status is not approved",
                policy.expires_at,
            )
        else:
            decision = AccessDecision(
                True,
                source_id,
                permission,
                "explicitly authorized by the source registry",
                policy.expires_at,
            )
        self._record(decision)
        return decision

    def require(self, source_id: str, permission: Permission) -> AccessDecision:
        """Raise PermissionDenied unless the operation is explicitly authorized."""
        decision = self.check(source_id, permission)
        if not decision.allowed:
            raise PermissionDenied(source_id, permission, decision.reason)
        return decision

    def _record(self, decision: AccessDecision) -> None:
        if self.audit_log is None:
            return
        self.audit_log.parent.mkdir(parents=True, exist_ok=True)
        record = {
            "recorded_at_utc": datetime.now(UTC).replace(microsecond=0).isoformat(),
            "source_id": decision.source_id,
            "permission": decision.permission.value,
            "allowed": decision.allowed,
            "reason": decision.reason,
            "expires_at": decision.expires_at.isoformat()
            if decision.expires_at
            else None,
        }
        with self.audit_log.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
