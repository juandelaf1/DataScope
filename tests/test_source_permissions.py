import csv
import json
import sys
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from governance.legacy import require_path, require_read, require_write  # noqa: E402
from governance.permissions import (  # noqa: E402
    Permission,
    PermissionDenied,
    PermissionGate,
    RegistryError,
)

COLUMNS = [
    "source_id",
    "license_status",
    "terms_review_status",
    "redistribution_status",
    "allow_access",
    "allow_collection",
    "allow_storage",
    "allow_processing",
    "allow_retention",
    "allow_redistribution",
    "authorization_expires_at",
    "authorization_evidence",
]


def write_registry(path: Path, rows: list[dict]) -> Path:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        for row in rows:
            writer.writerow({column: row.get(column, "") for column in COLUMNS})
    return path


def policy_row(source_id: str = "approved", **overrides) -> dict:
    row = {
        "source_id": source_id,
        "license_status": "open_reuse_with_attribution",
        "terms_review_status": "reviewed",
        "redistribution_status": "approved_for_aggregated_context",
        "allow_access": "true",
        "allow_collection": "true",
        "allow_storage": "true",
        "allow_processing": "true",
        "allow_retention": "true",
        "allow_redistribution": "false",
        "authorization_expires_at": "2027-12-31",
        "authorization_evidence": "test fixture evidence",
    }
    row.update(overrides)
    return row


def test_approved_operation_is_allowed(tmp_path):
    gate = PermissionGate(
        write_registry(tmp_path / "registry.csv", [policy_row()]),
        today=date(2026, 12, 15),
    )
    decision = gate.check("approved", Permission.ACCESS)
    assert decision.allowed
    assert decision.source_id == "approved"


def test_access_without_storage_is_independent(tmp_path):
    gate = PermissionGate(
        write_registry(
            tmp_path / "registry.csv",
            [policy_row(allow_storage="false")],
        ),
        today=date(2026, 12, 15),
    )
    assert gate.check("approved", Permission.ACCESS).allowed
    denied = gate.check("approved", Permission.STORAGE)
    assert not denied.allowed
    assert "allow_storage" in denied.reason


def test_storage_without_redistribution_is_independent(tmp_path):
    gate = PermissionGate(
        write_registry(
            tmp_path / "registry.csv",
            [policy_row(allow_redistribution="false")],
        ),
        today=date(2026, 12, 15),
    )
    assert gate.check("approved", Permission.STORAGE).allowed
    denied = gate.check("approved", Permission.REDISTRIBUTION)
    assert not denied.allowed
    assert "allow_redistribution" in denied.reason


@pytest.mark.parametrize("status", ["review_required", "restricted", "blocked"])
def test_non_approved_statuses_override_boolean_flags(tmp_path, status):
    gate = PermissionGate(
        write_registry(
            tmp_path / "registry.csv",
            [
                policy_row(
                    license_status=status,
                    terms_review_status="pending",
                    allow_access="true",
                    allow_collection="true",
                    allow_storage="true",
                    allow_processing="true",
                    allow_retention="true",
                    allow_redistribution="true",
                )
            ],
        ),
        today=date(2026, 12, 15),
    )
    for permission in Permission:
        assert not gate.check("approved", permission).allowed


def test_unknown_source_is_denied(tmp_path):
    gate = PermissionGate(
        write_registry(tmp_path / "registry.csv", [policy_row()]),
        today=date(2026, 12, 15),
    )
    decision = gate.check("does_not_exist", Permission.ACCESS)
    assert not decision.allowed
    assert "unknown" in decision.reason
    with pytest.raises(PermissionDenied):
        gate.require("does_not_exist", Permission.ACCESS)


def test_expired_authorization_is_denied(tmp_path):
    gate = PermissionGate(
        write_registry(
            tmp_path / "registry.csv",
            [policy_row(authorization_expires_at="2026-12-14")],
        ),
        today=date(2026, 12, 15),
    )
    decision = gate.check("approved", Permission.ACCESS)
    assert not decision.allowed
    assert "expired" in decision.reason


def test_invalid_registry_fails_closed(tmp_path):
    path = tmp_path / "registry.csv"
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["source_id", "license_status"])
        writer.writeheader()
        writer.writerow({"source_id": "approved", "license_status": "open"})
    with pytest.raises(RegistryError):
        PermissionGate(path).check("approved", Permission.ACCESS)


def test_invalid_boolean_fails_closed(tmp_path):
    gate = PermissionGate(
        write_registry(
            tmp_path / "registry.csv",
            [policy_row(allow_access="maybe")],
        )
    )
    with pytest.raises(RegistryError):
        gate.check("approved", Permission.ACCESS)


def test_audit_log_contains_sanitized_decision(tmp_path):
    log = tmp_path / "audit" / "access.jsonl"
    gate = PermissionGate(
        write_registry(tmp_path / "registry.csv", [policy_row()]),
        audit_log=log,
        today=date(2026, 12, 15),
    )
    gate.check("approved", Permission.ACCESS)
    record = json.loads(log.read_text(encoding="utf-8").strip())
    assert record["source_id"] == "approved"
    assert record["permission"] == "allow_access"
    assert record["allowed"] is True
    assert "secret" not in log.read_text(encoding="utf-8").lower()


def test_real_registry_is_conservative():
    gate = PermissionGate()
    assert gate.check("eu_eurostat", Permission.ACCESS).allowed
    assert gate.check("eu_eurostat", Permission.PROCESSING).allowed
    assert not gate.check("eu_eurostat", Permission.REDISTRIBUTION).allowed
    for source_id in (
        "es_infojobs",
        "es_glassdoor",
        "global_kaggle_linkedin_jobs",
        "global_kaggle_ds_salaries",
        "es_manfred_guide",
        "global_job_feeds",
    ):
        assert not gate.check(source_id, Permission.ACCESS).allowed


def test_legacy_paths_are_guarded():
    require_read("data/eurostat/ppp_rates.csv")
    require_write("data/eurostat/ppp_rates.csv")
    with pytest.raises(PermissionDenied):
        require_read("data/linkedin_data_roles_procesed.csv")
    with pytest.raises(PermissionDenied):
        require_read("data/analytics/01_median_salary_by_role.csv")
    with pytest.raises(PermissionDenied):
        require_write("data/analytics/01_median_salary_by_role.csv")
    with pytest.raises(PermissionDenied):
        require_read("data/unknown_dataset.csv")


def test_denied_loader_does_not_reach_network(monkeypatch):
    import pipeline.load_kaggle_ds as loader

    called = {"network": False}

    class FakeKagglehub:
        @staticmethod
        def dataset_download(*args, **kwargs):
            called["network"] = True
            raise AssertionError("network must not be reached")

    monkeypatch.setitem(sys.modules, "kagglehub", FakeKagglehub)
    with pytest.raises(PermissionDenied):
        loader.load_kaggle_ds()
    assert called["network"] is False
