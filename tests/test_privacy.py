import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from governance.privacy import (  # noqa: E402
    AggregationPolicy,
    PrivacyError,
    assert_aggregate_export,
    assert_no_pii,
    detect_pii,
    generalize_country,
    generalize_role,
    generalize_seniority,
    minimize_record,
    safe_aggregate,
    sanitize_error,
    sanitize_text,
)


def test_minimize_record_removes_identifiers_and_free_text():
    record = {
        "role_normalized": "Data Engineer",
        "salary_eur": 42000,
        "country": "ES",
        "email": "person@example.com",
        "description": "Call +34 600 123 456 or visit https://example.com",
    }
    minimized = minimize_record(record)
    assert minimized == {
        "role_normalized": "Data Engineer",
        "salary_eur": 42000,
        "country": "ES",
    }
    assert detect_pii(record) == {"email", "description"}


def test_assert_no_pii_rejects_direct_identifiers():
    with pytest.raises(PrivacyError):
        assert_no_pii({"role_normalized": "Data Engineer", "email": "a@b.com"})
    assert_no_pii({"role_normalized": "Data Engineer", "salary_eur": 1})


def test_sanitize_text_redacts_contacts_and_secrets():
    text = (
        "mail person@example.com phone +34 600 123 456 url https://example.com "
        "token=super-secret Authorization: Bearer abc.def.ghi"
    )
    sanitized = sanitize_text(text)
    assert "person@example.com" not in sanitized
    assert "600 123 456" not in sanitized
    assert "https://example.com" not in sanitized
    assert "super-secret" not in sanitized
    assert "abc.def.ghi" not in sanitized
    assert "[redacted-email]" in sanitized
    assert "[redacted-secret]" in sanitized


def test_sanitize_error_does_not_leak_secret():
    message = sanitize_error(RuntimeError("token=super-secret"))
    assert "super-secret" not in message
    assert "[redacted-secret]" in message


def test_generalization_is_coarse():
    assert generalize_country("ES") == "Southern Europe"
    assert generalize_country("US") == "North America"
    assert generalize_country("ZZ") == "Other"
    assert generalize_role("Senior Data Engineer") == "Data Engineering"
    assert generalize_role("Data Analyst") == "Data Analysis"
    assert generalize_role("Unknown") == "Other"
    assert generalize_seniority("Junior") == "Early career"
    assert generalize_seniority("Senior") == "Senior"
    assert generalize_seniority("Director") == "Leadership"
    assert generalize_seniority("Mid") == "Mid career"


def test_safe_aggregate_suppresses_small_groups_and_complements():
    df = pd.DataFrame(
        [{"role_normalized": "Data Engineer", "salary_eur": 40000}] * 12
        + [{"role_normalized": "Data Analyst", "salary_eur": 30000}] * 12
        + [{"role_normalized": "Other", "salary_eur": 20000}] * 2
    )
    policy = AggregationPolicy(min_group_size=10, complementary_suppression=True)
    result = safe_aggregate(df, ["role_normalized"], "salary_eur", policy=policy)
    assert len(result) == 1
    assert result.attrs["suppressed_groups"] == 2
    assert result["n"].min() >= 10


def test_safe_aggregate_can_disable_complementary_suppression():
    df = pd.DataFrame(
        [{"role_normalized": "Data Engineer", "salary_eur": 40000}] * 12
        + [{"role_normalized": "Data Analyst", "salary_eur": 30000}] * 12
        + [{"role_normalized": "Other", "salary_eur": 20000}] * 2
    )
    policy = AggregationPolicy(
        min_group_size=10,
        complementary_suppression=False,
        generalize_role=False,
    )
    result = safe_aggregate(df, ["role_normalized"], "salary_eur", policy=policy)
    assert len(result) == 2
    assert result["n"].min() >= 10


def test_safe_aggregate_requires_columns():
    with pytest.raises(PrivacyError):
        safe_aggregate(pd.DataFrame({"role_normalized": ["x"]}), [], "salary_eur")


def test_assert_aggregate_export_rejects_small_cells_and_identifiers():
    policy = AggregationPolicy(min_group_size=10)
    with pytest.raises(PrivacyError):
        assert_aggregate_export(pd.DataFrame({"n": [5]}), policy=policy)
    with pytest.raises(PrivacyError):
        assert_aggregate_export(
            pd.DataFrame({"n": [12], "email": ["a@b.com"]}), policy=policy
        )
    assert_aggregate_export(pd.DataFrame({"n": [10]}), policy=policy)
