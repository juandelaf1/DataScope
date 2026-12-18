import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from analytics.salary_analytics import (  # noqa: E402
    build_canonical_dataset,
    eligibility_reasons,
    geographic_comparison,
    percentile,
    role_seniority_analysis,
    sample_quality_report,
)


def eligible_row(i, salary, **overrides):
    row = {
        "observation_id": f"obs:{i}",
        "source_id": "approved_source",
        "country_code": "ES",
        "observation_type": "observed",
        "derivation_type": "original",
        "data_layer": "staging",
        "legal_status": "approved",
        "publication_status": "approved",
        "methodology_version": "p0.2-v1",
        "role_normalized": "Data Engineer",
        "seniority": "Senior",
        "currency_code": "EUR",
        "salary_period": "year",
        "salary_gross_net": "gross",
        "salary_min_annualized": salary,
        "salary_max_annualized": salary,
        "annualization_method": "annual_salary_as_reported",
    }
    row.update(overrides)
    return row


def test_percentile_linear_interpolation():
    assert percentile([10, 20, 30, 40], 50) == 25
    assert percentile([10, 20, 30, 40], 25) == 17.5
    assert percentile([10], 50) == 10


def test_canonical_dataset_excludes_ineligible_with_reasons():
    rows = [
        eligible_row(1, 50000),
        eligible_row(2, 51000, observation_type="synthetic"),
        eligible_row(3, 52000, legal_status="restricted"),
        eligible_row(4, 53000, publication_status="restricted"),
        eligible_row(5, 54000, salary_min_annualized=None, salary_max_annualized=None),
        eligible_row(6, 55000, annualization_method=None),
    ]
    dataset, excluded = build_canonical_dataset(rows)
    assert [r["observation_id"] for r in dataset] == ["obs:1"]
    assert dataset[0]["analytical_value"] == 50000
    assert dataset[0]["value_basis"] == "midpoint_of_range"
    reasons = {e["observation_id"]: e["reasons"] for e in excluded}
    assert "observation_type_not_eligible" in reasons["obs:2"]
    assert "legal_status_not_approved" in reasons["obs:3"]
    assert "publication_status_not_eligible" in reasons["obs:4"]
    assert "missing_annualized_salary" in reasons["obs:5"]
    assert "missing_annualization_method" in reasons["obs:6"]


def test_single_bound_value_not_fabricated():
    row = eligible_row(1, 0, salary_min_annualized=45000, salary_max_annualized=None)
    dataset, excluded = build_canonical_dataset([row])
    assert not excluded
    assert dataset[0]["analytical_value"] == 45000
    assert dataset[0]["value_basis"] == "single_bound"


def test_role_seniority_metrics_and_suppression():
    rows = [eligible_row(i, 40000 + 1000 * i) for i in range(5)]
    rows += [eligible_row(10 + i, 90000, seniority="Junior") for i in range(2)]
    dataset, _ = build_canonical_dataset(rows)
    result = role_seniority_analysis(dataset, min_n=3)
    senior = [r for r in result["by_role_seniority"] if r["seniority"] == "Senior"]
    assert senior and senior[0]["n"] == 5 and senior[0]["median"] == 42000
    assert ("Data Engineer", "Junior") in result["suppressed"]


def test_geography_suppresses_small_groups():
    rows = [eligible_row(i, 50000) for i in range(4)]
    rows += [eligible_row(10 + i, 60000, country_code="FR") for i in range(2)]
    dataset, _ = build_canonical_dataset(rows)
    published, suppressed = geographic_comparison(dataset, min_n=3)
    assert [r["country_code"] for r in published] == ["ES"]
    assert [r["country_code"] for r in suppressed] == ["FR"]


def test_sample_quality_report_counts():
    rows = [eligible_row(i, 50000) for i in range(3)]
    rows.append(eligible_row(9, 51000, observation_type="unknown", salary_gross_net="unknown"))
    dataset, excluded = build_canonical_dataset(rows)
    report = sample_quality_report(rows, dataset, excluded)
    assert report["input_rows"] == 4
    assert report["eligible_rows"] == 3
    assert report["exclusion_reason_counts"]["observation_type_not_eligible"] == 1
    assert eligibility_reasons(rows[0]) == []
