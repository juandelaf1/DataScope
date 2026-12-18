import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from dashboard.analytics_views import load_canonical, load_rows  # noqa: E402
from tests.test_salary_analytics import eligible_row  # noqa: E402

FIELDS = [
    "observation_id", "source_id", "country_code", "observation_type", "derivation_type",
    "data_layer", "legal_status", "publication_status", "methodology_version",
    "role_normalized", "seniority", "currency_code", "salary_period", "salary_gross_net",
    "salary_min_annualized", "salary_max_annualized", "annualization_method",
]


def test_missing_dataset_is_empty_not_error(tmp_path):
    assert load_rows(tmp_path / "absent.csv") == []
    dataset, excluded, report = load_canonical(tmp_path / "absent.csv")
    assert dataset == [] and report["input_rows"] == 0


def test_loader_partitions_eligible_only(tmp_path):
    path = tmp_path / "canonical_salaries.csv"
    rows = [eligible_row(1, 50000), eligible_row(2, 51000, legal_status="restricted")]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in FIELDS})
    dataset, excluded, report = load_canonical(path)
    assert [r["observation_id"] for r in dataset] == ["obs:1"]
    assert len(excluded) == 1
    assert report["eligible_rows"] == 1
