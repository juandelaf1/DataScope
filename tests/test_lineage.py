import csv
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from governance.lineage import (  # noqa: E402
    IngestionRun,
    LineageError,
    quarantine_invalid,
    registry_fingerprint,
    sha256_file,
    validate_contract,
)
from governance.permissions import PermissionDenied, PermissionGate  # noqa: E402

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


def registry(path: Path, *, approved: bool) -> Path:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerow(
            {
                "source_id": "synthetic_source",
                "license_status": "open_reuse_with_attribution"
                if approved
                else "review_required",
                "terms_review_status": "reviewed" if approved else "pending",
                "redistribution_status": "approved_for_aggregated_context"
                if approved
                else "review_required",
                "allow_access": "true",
                "allow_collection": "true",
                "allow_storage": "true" if approved else "false",
                "allow_processing": "true",
                "allow_retention": "true",
                "allow_redistribution": "false",
                "authorization_expires_at": "2027-12-31",
                "authorization_evidence": "synthetic fixture",
            }
        )
    return path


def test_lineage_run_writes_immutable_json(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv", approved=True))
    artifact = tmp_path / "artifact.csv"
    artifact.write_text("role,salary\nData Engineer,42000\n", encoding="utf-8")
    run = IngestionRun(
        "synthetic_source",
        gate=gate,
        lineage_dir=tmp_path / "lineage",
        run_id="run-1",
        connector_version="fixture-0.1.0",
    )
    run.start()
    run.set_counts(received=3, accepted=2, rejected=1)
    run.add_error(RuntimeError("token=super-secret"))
    run.add_artifact(artifact)
    target = run.finish(status="completed")
    data = json.loads(target.read_text(encoding="utf-8"))
    assert data["ingestion_run_id"] == "run-1"
    assert data["status"] == "completed"
    assert data["received_count"] == 3
    assert data["accepted_count"] == 2
    assert data["rejected_count"] == 1
    assert data["quarantined_count"] == 0
    assert data["artifact_sha256"]["artifact.csv"] == sha256_file(artifact)
    assert data["permissions"][0]["permission"] == "allow_access"
    assert "super-secret" not in json.dumps(data)
    assert "[redacted-secret]" in data["sanitized_errors"][0]
    with pytest.raises(LineageError):
        run.finish()


def test_lineage_refuses_to_overwrite(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv", approved=True))
    first = IngestionRun(
        "synthetic_source", gate=gate, lineage_dir=tmp_path / "lineage", run_id="run-1"
    )
    first.finish()
    second = IngestionRun(
        "synthetic_source", gate=gate, lineage_dir=tmp_path / "lineage", run_id="run-1"
    )
    with pytest.raises(LineageError):
        second.finish()


def test_lineage_rejects_inconsistent_counts(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv", approved=True))
    run = IngestionRun(
        "synthetic_source", gate=gate, lineage_dir=tmp_path / "lineage", run_id="run-1"
    )
    run.set_counts(received=3, accepted=1)
    with pytest.raises(LineageError):
        run.finish()


def test_validate_contract_sanitizes_invalid_records():
    result = validate_contract(
        [
            {"role_normalized": "Data Engineer", "salary_eur": 1},
            {"role_normalized": "Data Analyst", "email": "person@example.com"},
            "not-an-object",
        ]
    )
    assert len(result.valid) == 1
    assert len(result.invalid) == 2
    serialized = json.dumps(result.invalid)
    assert "person@example.com" not in serialized
    assert result.invalid[0]["index"] == 1
    assert result.invalid[1]["index"] == 2


def test_quarantine_requires_storage_permission(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv", approved=False))
    with pytest.raises(PermissionDenied):
        quarantine_invalid(
            [{"role_normalized": "Data Engineer", "email": "person@example.com"}],
            gate=gate,
            source_id="synthetic_source",
            run_id="run-1",
            quarantine_dir=tmp_path / "quarantine",
        )
    assert not (tmp_path / "quarantine").exists()


def test_quarantine_writes_only_sanitized_records(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv", approved=True))
    target = quarantine_invalid(
        [
            {
                "role_normalized": "Data Engineer",
                "email": "person@example.com",
                "description": "contact person@example.com",
            }
        ],
        gate=gate,
        source_id="synthetic_source",
        run_id="run-1",
        quarantine_dir=tmp_path / "quarantine",
    )
    text = target.read_text(encoding="utf-8")
    assert "person@example.com" not in text
    assert "description" not in text
    assert "role_normalized" in text


def test_registry_fingerprint_is_stable_and_short(tmp_path):
    path = registry(tmp_path / "registry.csv", approved=True)
    fingerprint = registry_fingerprint(path)
    assert len(fingerprint) == 16
    assert fingerprint == registry_fingerprint(path)
