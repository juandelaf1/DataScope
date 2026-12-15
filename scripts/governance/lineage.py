"""Ingestion lineage, contract validation and quarantine records."""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4

from .permissions import DEFAULT_REGISTRY, AccessDecision, Permission, PermissionGate
from .privacy import minimize_record, sanitize_error

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_LINEAGE_DIR = ROOT / ".local" / "lineage"
DEFAULT_QUARANTINE_DIR = ROOT / ".local" / "quarantine"

SALARY_REQUIRED_FIELDS = ("role_normalized", "salary_eur")


class LineageError(RuntimeError):
    """A lineage record is invalid or would overwrite history."""


@dataclass
class RunRecord:
    ingestion_run_id: str
    source_id: str
    status: str
    started_at_utc: str
    finished_at_utc: str | None = None
    received_count: int = 0
    accepted_count: int = 0
    rejected_count: int = 0
    quarantined_count: int = 0
    connector_version: str = "unknown"
    schema_version: str = "unknown"
    methodology_version: str = "unknown"
    permission_review_version: str = "unknown"
    source_reference: str = ""
    artifact_sha256: dict[str, str] = field(default_factory=dict)
    sanitized_errors: list[str] = field(default_factory=list)
    permissions: list[dict] = field(default_factory=list)
    output_path: str | None = None

    def validate_counts(self) -> None:
        total = self.accepted_count + self.rejected_count + self.quarantined_count
        if total != self.received_count:
            raise LineageError(
                "inconsistent ingestion counts: "
                f"received={self.received_count}, accepted={self.accepted_count}, "
                f"rejected={self.rejected_count}, quarantined={self.quarantined_count}"
            )

    def to_dict(self) -> dict:
        return asdict(self)


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def registry_fingerprint(path: str | Path | None = None) -> str:
    registry_path = Path(path) if path is not None else DEFAULT_REGISTRY
    if not registry_path.is_file():
        return "missing"
    return sha256_file(registry_path)[:16]


class IngestionRun:
    """Build one immutable lineage JSON record for an ingestion run."""

    def __init__(
        self,
        source_id: str,
        *,
        gate: PermissionGate | None = None,
        lineage_dir: str | Path | None = None,
        run_id: str | None = None,
        connector_version: str = "unknown",
        schema_version: str = "unknown",
        methodology_version: str = "unknown",
        source_reference: str = "",
    ):
        if not source_id:
            raise LineageError("source_id is required")
        self.gate = gate or PermissionGate()
        self.lineage_dir = Path(lineage_dir) if lineage_dir else DEFAULT_LINEAGE_DIR
        self.record = RunRecord(
            ingestion_run_id=run_id
            or f"{source_id}-{datetime.now(UTC).strftime('%Y%m%dT%H%M%SZ')}-{uuid4().hex[:8]}",
            source_id=source_id,
            status="started",
            started_at_utc=datetime.now(UTC).replace(microsecond=0).isoformat(),
            connector_version=connector_version,
            schema_version=schema_version,
            methodology_version=methodology_version,
            permission_review_version=registry_fingerprint(self.gate.registry_path),
            source_reference=source_reference,
        )
        self._finished = False

    def record_permission(self, decision: AccessDecision) -> None:
        self.record.permissions.append(
            {
                "source_id": decision.source_id,
                "permission": decision.permission.value,
                "allowed": decision.allowed,
                "reason": decision.reason,
                "expires_at": decision.expires_at.isoformat()
                if decision.expires_at
                else None,
            }
        )

    def require(self, permission: Permission) -> AccessDecision:
        decision = self.gate.require(self.record.source_id, permission)
        self.record_permission(decision)
        return decision

    def start(self) -> None:
        self.require(Permission.ACCESS)
        self.record.status = "running"

    def set_counts(
        self,
        *,
        received: int,
        accepted: int,
        rejected: int = 0,
        quarantined: int = 0,
    ) -> None:
        if min(received, accepted, rejected, quarantined) < 0:
            raise LineageError("ingestion counts cannot be negative")
        self.record.received_count = received
        self.record.accepted_count = accepted
        self.record.rejected_count = rejected
        self.record.quarantined_count = quarantined

    def add_error(self, exc: BaseException) -> None:
        self.record.sanitized_errors.append(sanitize_error(exc))

    def add_artifact(self, path: str | Path) -> None:
        artifact = Path(path)
        self.record.artifact_sha256[artifact.name] = sha256_file(artifact)

    def finish(self, *, status: str = "success", output_path: str | None = None) -> Path:
        if self._finished:
            raise LineageError("ingestion run is already finished")
        self.record.validate_counts()
        self.record.status = status
        self.record.output_path = output_path
        self.record.finished_at_utc = datetime.now(UTC).replace(microsecond=0).isoformat()
        target = self.lineage_dir / f"{self.record.ingestion_run_id}.json"
        if target.exists():
            raise LineageError(f"refusing to overwrite lineage record: {target}")
        self.lineage_dir.mkdir(parents=True, exist_ok=True)
        temp = target.with_suffix(".json.tmp")
        temp.write_text(
            json.dumps(self.record.to_dict(), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        if target.exists():
            temp.unlink(missing_ok=True)
            raise LineageError(f"refusing to overwrite lineage record: {target}")
        temp.replace(target)
        self._finished = True
        return target


@dataclass
class ValidationResult:
    valid: list[dict]
    invalid: list[dict]
    errors: list[str]


def validate_contract(
    records: list[dict],
    *,
    required_fields: tuple[str, ...] = SALARY_REQUIRED_FIELDS,
) -> ValidationResult:
    """Validate required fields and return sanitized invalid records."""
    valid: list[dict] = []
    invalid: list[dict] = []
    errors: list[str] = []
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            invalid.append({"index": index, "reason": "record is not an object"})
            errors.append(f"record {index}: not an object")
            continue
        missing = [field_name for field_name in required_fields if field_name not in record]
        if missing:
            invalid.append(
                {
                    "index": index,
                    "reason": "missing required fields: " + ", ".join(missing),
                    "sanitized_record": minimize_record(record),
                }
            )
            errors.append(f"record {index}: missing {', '.join(missing)}")
            continue
        valid.append(record)
    return ValidationResult(valid=valid, invalid=invalid, errors=errors)


def quarantine_invalid(
    records: list[dict],
    *,
    gate: PermissionGate,
    source_id: str,
    run_id: str,
    quarantine_dir: str | Path | None = None,
) -> Path:
    """Persist sanitized rejected records only when storage is authorized."""
    gate.require(source_id, Permission.STORAGE)
    directory = Path(quarantine_dir) if quarantine_dir else DEFAULT_QUARANTINE_DIR
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / f"{run_id}.jsonl"
    if target.exists():
        raise LineageError(f"refusing to overwrite quarantine record: {target}")
    with target.open("x", encoding="utf-8") as handle:
        for record in records:
            safe = minimize_record(record)
            handle.write(json.dumps(safe, ensure_ascii=False) + "\n")
    return target
