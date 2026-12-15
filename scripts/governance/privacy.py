"""Privacy controls for salary ingestion and aggregate export.

The module is intentionally conservative: direct identifiers and free text are
removed before normalization, small aggregates are suppressed, and geography /
role groups can be generalized. It is not a legal anonymization guarantee.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

import pandas as pd

DIRECT_IDENTIFIER_FIELDS = frozenset(
    {
        "name",
        "first_name",
        "last_name",
        "full_name",
        "email",
        "phone",
        "telephone",
        "address",
        "profile_url",
        "url",
        "job_url",
        "link",
        "user_id",
        "candidate_id",
        "company",
        "company_name",
        "employer",
        "contact",
        "cv",
        "resume",
    }
)

FREE_TEXT_FIELDS = frozenset(
    {
        "description",
        "job_description",
        "summary",
        "notes",
        "raw_text",
        "message",
        "comment",
    }
)

SAFE_SALARY_FIELDS = frozenset(
    {
        "source_id",
        "observation_type",
        "derivation_type",
        "data_layer",
        "legal_status",
        "publication_status",
        "methodology_version",
        "role_normalized",
        "role",
        "seniority",
        "seniority_group",
        "country",
        "country_group",
        "region",
        "year",
        "salary_eur",
        "salary_usd",
        "salary_period",
        "salary_gross_net",
        "currency_code",
        "experience_years",
        "skills",
        "remote_status",
        "n",
        "median",
        "mean",
        "p25",
        "p75",
    }
)

_EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
_URL_RE = re.compile(r"https?://\S+", re.IGNORECASE)
_PHONE_RE = re.compile(r"(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)")
_SECRET_RE = re.compile(
    r"(?i)\b(api[_-]?key|token|password|secret|authorization)\s*[:=]\s*[^\s,;]+"
)
_BEARER_RE = re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/=-]+")
_WHITESPACE_RE = re.compile(r"\s+")

_COUNTRY_GROUPS = {
    "ES": "Southern Europe",
    "PT": "Southern Europe",
    "IT": "Southern Europe",
    "GR": "Southern Europe",
    "FR": "Western Europe",
    "DE": "Western Europe",
    "NL": "Western Europe",
    "BE": "Western Europe",
    "IE": "Western Europe",
    "AT": "Western Europe",
    "UK": "Northern Europe",
    "GB": "Northern Europe",
    "SE": "Northern Europe",
    "DK": "Northern Europe",
    "FI": "Northern Europe",
    "NO": "Northern Europe",
    "US": "North America",
    "CA": "North America",
    "MX": "Latin America",
    "BR": "Latin America",
    "AR": "Latin America",
    "IN": "South Asia",
    "AU": "Oceania",
    "NZ": "Oceania",
}

_ROLE_GROUPS = (
    ("data engineer", "Data Engineering"),
    ("analytics engineer", "Data Engineering"),
    ("data scientist", "Data Science"),
    ("machine learning", "Machine Learning"),
    ("ml engineer", "Machine Learning"),
    ("data analyst", "Data Analysis"),
    ("business intelligence", "Data Analysis"),
    ("bi ", "Data Analysis"),
    ("software engineer", "Software Engineering"),
    ("backend", "Software Engineering"),
    ("frontend", "Software Engineering"),
    ("devops", "Platform Engineering"),
    ("cloud", "Platform Engineering"),
    ("platform", "Platform Engineering"),
    ("security", "Security"),
)


class PrivacyError(ValueError):
    """A record or aggregate violates the privacy policy."""


@dataclass(frozen=True)
class AggregationPolicy:
    """Conservative aggregate-release policy."""

    min_group_size: int = 10
    suppress_small_groups: bool = True
    complementary_suppression: bool = True
    generalize_country: bool = True
    generalize_role: bool = True

    def __post_init__(self) -> None:
        if self.min_group_size < 2:
            raise ValueError("min_group_size must be at least 2")


def sanitize_text(value: object, max_length: int = 300) -> str:
    """Redact common direct identifiers from a free-text value."""
    text = str(value)
    text = _EMAIL_RE.sub("[redacted-email]", text)
    text = _URL_RE.sub("[redacted-url]", text)
    text = _PHONE_RE.sub("[redacted-phone]", text)
    text = _BEARER_RE.sub("Bearer [redacted-secret]", text)
    text = _SECRET_RE.sub("[redacted-secret]", text)
    text = _WHITESPACE_RE.sub(" ", text).strip()
    if len(text) > max_length:
        text = text[:max_length] + "..."
    return text


def sanitize_error(exc: BaseException) -> str:
    """Return a safe error string suitable for lineage/audit records."""
    return f"{type(exc).__name__}: {sanitize_text(exc)}"


def detect_pii(record: dict) -> set[str]:
    """Return fields that look like direct identifiers or free text."""
    found: set[str] = set()
    for key, value in record.items():
        normalized = str(key).strip().lower()
        if normalized in DIRECT_IDENTIFIER_FIELDS or normalized in FREE_TEXT_FIELDS:
            found.add(normalized)
            continue
        if isinstance(value, str) and (
            _EMAIL_RE.search(value) or _URL_RE.search(value) or _PHONE_RE.search(value)
        ):
            found.add(normalized)
    return found


def assert_no_pii(record: dict) -> None:
    found = detect_pii(record)
    if found:
        raise PrivacyError("record contains direct identifiers or free text: " + ", ".join(sorted(found)))


def minimize_record(
    record: dict,
    *,
    allowed_fields: set[str] | frozenset[str] | None = None,
    drop_free_text: bool = True,
) -> dict:
    """Keep only approved analytical fields and drop identifiers/free text."""
    allowed = SAFE_SALARY_FIELDS if allowed_fields is None else frozenset(allowed_fields)
    minimized: dict = {}
    for key, value in record.items():
        normalized = str(key).strip().lower()
        if normalized in DIRECT_IDENTIFIER_FIELDS:
            continue
        if drop_free_text and normalized in FREE_TEXT_FIELDS:
            continue
        if normalized not in allowed:
            continue
        minimized[normalized] = value
    return minimized


def generalize_country(value: object) -> str:
    code = str(value or "").strip().upper()
    return _COUNTRY_GROUPS.get(code, "Other")


def generalize_role(value: object) -> str:
    text = str(value or "").strip().lower()
    for needle, group in _ROLE_GROUPS:
        if needle in text:
            return group
    return "Other"


def generalize_seniority(value: object) -> str:
    text = str(value or "").strip().lower()
    if any(token in text for token in ("intern", "junior", "entry", "trainee")):
        return "Early career"
    if any(token in text for token in ("senior", "lead", "staff", "principal")):
        return "Senior"
    if any(token in text for token in ("director", "head", "vp", "executive", "chief")):
        return "Leadership"
    if text:
        return "Mid career"
    return "Unknown"


def _generalize_columns(df: pd.DataFrame, policy: AggregationPolicy) -> pd.DataFrame:
    result = df.copy()
    if policy.generalize_country:
        for column in ("country", "country_code"):
            if column in result.columns:
                result["country_group"] = result[column].map(generalize_country)
                break
    if policy.generalize_role:
        for column in ("role_normalized", "role", "title"):
            if column in result.columns:
                result["role_group"] = result[column].map(generalize_role)
                break
    for column in ("seniority", "seniority_level", "experience_level"):
        if column in result.columns:
            result["seniority_group"] = result[column].map(generalize_seniority)
            break
    return result


def safe_aggregate(
    df: pd.DataFrame,
    group_cols: list[str],
    value_col: str,
    *,
    policy: AggregationPolicy | None = None,
) -> pd.DataFrame:
    """Aggregate and suppress groups below the minimum size.

    Complementary suppression removes the smallest remaining group when exactly
    one group would otherwise be suppressed, reducing differencing risk.
    """
    policy = policy or AggregationPolicy()
    if not group_cols:
        raise PrivacyError("at least one group column is required")
    missing = [column for column in [*group_cols, value_col] if column not in df.columns]
    if missing:
        raise PrivacyError("missing columns: " + ", ".join(missing))

    working = _generalize_columns(df, policy)
    effective_groups = [
        "country_group" if column == "country" and "country_group" in working.columns else column
        for column in group_cols
    ]
    effective_groups = [
        "role_group" if column in {"role", "role_normalized"} and "role_group" in working.columns else column
        for column in effective_groups
    ]
    effective_groups = [
        "seniority_group"
        if column in {"seniority", "seniority_level", "experience_level"}
        and "seniority_group" in working.columns
        else column
        for column in effective_groups
    ]
    effective_groups = list(dict.fromkeys(effective_groups))

    grouped = (
        working.groupby(effective_groups, dropna=False)[value_col]
        .agg(["count", "median", "mean"])
        .reset_index()
        .rename(columns={"count": "n"})
    )
    if not policy.suppress_small_groups:
        return grouped

    counts = grouped["n"]
    suppressed_index = set(grouped.index[counts < policy.min_group_size])
    if (
        policy.complementary_suppression
        and len(suppressed_index) == 1
        and len(grouped) > 1
    ):
        remaining = grouped.drop(index=list(suppressed_index))
        if not remaining.empty:
            suppressed_index.add(remaining["n"].idxmin())
    safe = grouped.drop(index=list(suppressed_index)).reset_index(drop=True)
    safe.attrs["suppressed_groups"] = len(suppressed_index)
    safe.attrs["min_group_size"] = policy.min_group_size
    return safe


def assert_aggregate_export(
    df: pd.DataFrame,
    *,
    policy: AggregationPolicy | None = None,
    count_col: str = "n",
) -> None:
    """Reject aggregate frames that contain identifiers or small cells."""
    policy = policy or AggregationPolicy()
    forbidden = sorted(set(df.columns) & DIRECT_IDENTIFIER_FIELDS)
    if forbidden:
        raise PrivacyError("aggregate export contains identifier columns: " + ", ".join(forbidden))
    if count_col in df.columns and (df[count_col] < policy.min_group_size).any():
        raise PrivacyError(
            f"aggregate export contains groups below min_group_size={policy.min_group_size}"
        )
