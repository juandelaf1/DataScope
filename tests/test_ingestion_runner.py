import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from governance.connectors import FixtureConnector  # noqa: E402
from governance.ingestion import IngestionRunner  # noqa: E402
from governance.permissions import PermissionGate  # noqa: E402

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


def registry(path: Path, *, approved: bool = True) -> Path:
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
                "allow_storage": "true",
                "allow_processing": "true",
                "allow_retention": "true",
                "allow_redistribution": "false",
                "authorization_expires_at": "2027-12-31",
                "authorization_evidence": "synthetic fixture",
            }
        )
    return path


def test_dry_run_does_not_fetch(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv"))
    connector = FixtureConnector(
        "synthetic_source",
        [{"role_normalized": "Data Engineer", "salary_eur": 1}],
        gate,
    )
    report = IngestionRunner(
        {"synthetic_source": connector}, gate=gate, dry_run=True
    ).run()
    assert report.status == "dry_run"
    assert report.planned_sources == ["synthetic_source"]
    assert report.executed_sources == []
    assert connector.fetch_calls == 0


def test_execute_runs_only_authorized_sources(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv"))
    connector = FixtureConnector(
        "synthetic_source",
        [{"role_normalized": "Data Engineer", "salary_eur": 1}],
        gate,
    )
    report = IngestionRunner(
        {"synthetic_source": connector}, gate=gate, dry_run=False
    ).run()
    assert report.status == "completed"
    assert report.executed_sources == ["synthetic_source"]
    assert connector.fetch_calls == 1


def test_denied_source_is_skipped_without_fetch(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv", approved=False))
    connector = FixtureConnector(
        "synthetic_source",
        [{"role_normalized": "Data Engineer", "salary_eur": 1}],
        gate,
    )
    report = IngestionRunner(
        {"synthetic_source": connector}, gate=gate, dry_run=False
    ).run()
    assert report.status == "no_authorized_sources"
    assert report.executed_sources == []
    assert report.skipped
    assert connector.fetch_calls == 0


def test_no_connectors_is_a_noop(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv"))
    report = IngestionRunner({}, gate=gate).run()
    assert report.status == "no_connectors"
    assert report.executed_sources == []


def test_invalid_registry_is_reported_as_configuration_error(tmp_path):
    gate = PermissionGate(tmp_path / "missing-registry.csv")
    connector = FixtureConnector(
        "synthetic_source",
        [{"role_normalized": "Data Engineer", "salary_eur": 1}],
        gate,
    )
    report = IngestionRunner(
        {"synthetic_source": connector}, gate=gate, dry_run=False
    ).run()
    assert report.status == "configuration_error"
    assert connector.fetch_calls == 0


def test_manual_workflow_is_dispatch_only_and_dry_run():
    workflow = (ROOT / ".github/workflows/ingestion.yml").read_text(encoding="utf-8")
    assert "workflow_dispatch:" in workflow
    assert "push:" not in workflow
    assert "pull_request:" not in workflow
    assert "contents: read" in workflow
    assert "run_ingestion.py --dry-run" in workflow
    assert "secrets." not in workflow
