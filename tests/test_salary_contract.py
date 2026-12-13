import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from quality.salary_contract import can_publish_public_benchmark, validate_observation


def valid_row(**overrides):
    row = {
        "observation_id": "obs:1",
        "source_id": "es_manfred_guide",
        "country_code": "ES",
        "observation_type": "published_range",
        "derivation_type": "original",
        "data_layer": "staging",
        "legal_status": "review_required",
        "publication_status": "review_required",
        "methodology_version": "p0.2-v1",
        "currency_code": "EUR",
        "salary_period": "year",
        "salary_min_original": 46000,
        "salary_max_original": 60000,
        "salary_gross_net": "unknown",
    }
    row.update(overrides)
    return row


def test_valid_published_range_row_passes():
    r = validate_observation(valid_row())
    assert r.ok, r.errors


def test_missing_required_field_fails():
    row = valid_row()
    del row["source_id"]
    r = validate_observation(row)
    assert not r.ok
    assert "missing_required:source_id" in r.errors


def test_invalid_enum_fails():
    r = validate_observation(valid_row(observation_type="derived"))
    assert not r.ok
    assert "invalid_observation_type" in r.errors


def test_negative_or_inverted_salary_fails():
    r = validate_observation(valid_row(salary_min_original=-1))
    assert "invalid_salary_value:salary_min_original" in r.errors
    r = validate_observation(valid_row(salary_min_original=70000, salary_max_original=60000))
    assert "salary_min_gt_max" in r.errors


def test_synthetic_cannot_be_approved_publication():
    r = validate_observation(valid_row(observation_type="synthetic", derivation_type="sampled",
                                       legal_status="approved", publication_status="approved"))
    assert not r.ok
    assert "unknown_observation_cannot_be_approved" not in r.errors  # synthetic, not unknown
    assert "approved_publication_requires_approved_legal" not in r.errors
    # but benchmark gate must reject synthetic
    assert can_publish_public_benchmark(valid_row(observation_type="synthetic", derivation_type="sampled",
                                                   legal_status="approved", publication_status="approved")) is False


def test_unknown_or_restricted_cannot_be_public_approved():
    r = validate_observation(valid_row(observation_type="unknown", publication_status="approved", legal_status="approved"))
    assert "unknown_observation_cannot_be_approved" in r.errors
    r = validate_observation(valid_row(legal_status="restricted", publication_status="approved"))
    assert "restricted_legal_cannot_be_approved" in r.errors
    r = validate_observation(valid_row(legal_status="review_required", publication_status="approved"))
    assert "review_required_cannot_be_approved" in r.errors


def test_annualized_requires_method():
    r = validate_observation(valid_row(salary_min_annualized=50000))
    assert "missing_annualization_method" in r.errors


def test_official_ppp_method_rejected():
    r = validate_observation(valid_row(currency_conversion_method="official_ppp"))
    assert "official_ppp_method_not_allowed" in r.errors


def test_benchmark_gate_requires_approved_observed_and_valid():
    assert can_publish_public_benchmark(valid_row(observation_type="observed", derivation_type="original",
                                                  legal_status="approved", publication_status="approved")) is True
    assert can_publish_public_benchmark(valid_row(observation_type="observed", derivation_type="original",
                                                  legal_status="review_required", publication_status="review_required")) is False
