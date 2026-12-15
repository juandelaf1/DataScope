import csv
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from governance.connectors import (  # noqa: E402
    AccessStrategy,
    ConnectorError,
    ConnectorValidationError,
    FixtureConnector,
)
from governance.permissions import Permission, PermissionDenied, PermissionGate  # noqa: E402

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


def records():
    return [
        {
            "role_normalized": "Data Engineer",
            "salary_eur": 42000,
            "country": "ES",
            "email": "person@example.com",
            "description": "Contact person@example.com or https://example.com",
        }
    ]


def test_approved_connector_runs_and_minimizes(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv"))
    connector = FixtureConnector("synthetic_source", records(), gate)
    result = connector.run()
    assert result.source_id == "synthetic_source"
    assert result.records == [
        {"role_normalized": "Data Engineer", "salary_eur": 42000, "country": "ES"}
    ]
    assert result.provenance["records_received"] == 1
    assert result.provenance["records_accepted"] == 1
    assert result.provenance["connector_version"] == "fixture-0.1.0"


def test_denied_source_fails_before_fetch(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv", approved=False))
    connector = FixtureConnector("synthetic_source", records(), gate)
    with pytest.raises(PermissionDenied):
        connector.run()
    assert connector.fetch_calls == 0


def test_unknown_source_fails_before_fetch(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv"))
    connector = FixtureConnector("not_registered", records(), gate)
    with pytest.raises(PermissionDenied):
        connector.run()
    assert connector.fetch_calls == 0


def test_connector_retries_with_sanitized_error(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv"))
    connector = FixtureConnector(
        "synthetic_source", records(), gate, fail_times=1, max_retries=1
    )
    result = connector.run()
    assert result.provenance["request_count"] == 2
    assert connector.last_error is not None
    assert "super-secret" not in connector.last_error
    assert "[redacted-secret]" in connector.last_error


def test_connector_retry_exhaustion_raises_sanitized_error(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv"))
    connector = FixtureConnector(
        "synthetic_source", records(), gate, fail_times=2, max_retries=1
    )
    with pytest.raises(ConnectorError) as excinfo:
        connector.run()
    assert "super-secret" not in str(excinfo.value)
    assert "[redacted-secret]" in str(excinfo.value)


def test_connector_contract_validation(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv"))
    connector = FixtureConnector(
        "synthetic_source",
        [{"role_normalized": "Data Engineer"}],
        gate,
    )
    with pytest.raises(ConnectorValidationError):
        connector.run()


def test_connector_rate_limit_uses_injected_sleep(tmp_path):
    gate = PermissionGate(registry(tmp_path / "registry.csv"))
    ticks = iter([0.0, 1.0, 10.0])
    sleeps: list[float] = []
    connector = FixtureConnector(
        "synthetic_source",
        records(),
        gate,
        min_interval_seconds=10,
        clock=lambda: next(ticks),
        sleep=sleeps.append,
    )
    connector.run()
    connector.run()
    assert sleeps == [9.0]


def test_access_strategy_is_explicit():
    assert AccessStrategy.OFFICIAL_API.value == "official_api"
    assert AccessStrategy.AUTHORIZED_SCRAPING.value == "authorized_scraping"
    assert Permission.ACCESS.value == "allow_access"
