"""Canonical salary observation contract validation (P0.2).

Reusable, market-agnostic rules. Spain-first is configuration/data, not logic.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

OBSERVATION_TYPES = {"observed", "published_range", "official_statistic", "synthetic", "unknown"}
DERIVATION_TYPES = {"original", "parsed", "normalized", "sampled", "aggregated", "calculated", "proxy"}
DATA_LAYERS = {"raw", "staging", "intermediate", "mart"}
LEGAL_STATUSES = {"approved", "review_required", "restricted", "quarantine"}
PUBLICATION_STATUSES = {"approved", "candidate_aggregate", "review_required", "restricted"}
GROSS_NET = {"gross", "net", "unknown"}
SALARY_PERIODS = {"hour", "day", "week", "month", "year", "unknown"}

REQUIRED_FIELDS = {
    "observation_id",
    "source_id",
    "country_code",
    "observation_type",
    "derivation_type",
    "data_layer",
    "legal_status",
    "publication_status",
    "methodology_version",
}


@dataclass
class ValidationResult:
    ok: bool
    errors: list[str]


def _is_number(v: Any) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def validate_observation(row: dict[str, Any]) -> ValidationResult:
    errors: list[str] = []

    for field in sorted(REQUIRED_FIELDS):
        if field not in row or row[field] in (None, ""):
            errors.append(f"missing_required:{field}")

    cc = row.get("country_code")
    if isinstance(cc, str) and cc and (len(cc) != 2 or not cc.isalpha() or cc.upper() != cc):
        errors.append("invalid_country_code")

    obs = row.get("observation_type")
    if obs and obs not in OBSERVATION_TYPES:
        errors.append("invalid_observation_type")
    der = row.get("derivation_type")
    if der and der not in DERIVATION_TYPES:
        errors.append("invalid_derivation_type")
    layer = row.get("data_layer")
    if layer and layer not in DATA_LAYERS:
        errors.append("invalid_data_layer")
    legal = row.get("legal_status")
    if legal and legal not in LEGAL_STATUSES:
        errors.append("invalid_legal_status")
    pub = row.get("publication_status")
    if pub and pub not in PUBLICATION_STATUSES:
        errors.append("invalid_publication_status")

    period = row.get("salary_period")
    if period and period not in SALARY_PERIODS:
        errors.append("invalid_salary_period")
    gn = row.get("salary_gross_net")
    if gn and gn not in GROSS_NET:
        errors.append("invalid_salary_gross_net")

    # salary bounds
    min_v = row.get("salary_min_original")
    max_v = row.get("salary_max_original")
    for name, v in [("salary_min_original", min_v), ("salary_max_original", max_v)]:
        if v is not None and (not _is_number(v) or v < 0):
            errors.append(f"invalid_salary_value:{name}")
    if _is_number(min_v) and _is_number(max_v) and min_v > max_v:
        errors.append("salary_min_gt_max")

    # annualized/calculated consistency
    ann_min = row.get("salary_min_annualized")
    ann_max = row.get("salary_max_annualized")
    if (ann_min is not None or ann_max is not None) and not row.get("annualization_method"):
        errors.append("missing_annualization_method")
    if row.get("currency_conversion_method") and not row.get("currency_code"):
        errors.append("missing_currency_code_for_conversion")

    # evidence/governance rules
    if obs == "synthetic" and der not in {None, "sampled", "calculated", "normalized", "aggregated"}:
        errors.append("synthetic_requires_synthetic_derivation")
    if obs == "unknown" and pub == "approved":
        errors.append("unknown_observation_cannot_be_approved")
    if obs == "synthetic" and pub == "approved":
        errors.append("synthetic_observation_cannot_be_approved")
    if legal in {"restricted", "quarantine"} and pub == "approved":
        errors.append("restricted_legal_cannot_be_approved")
    if legal == "review_required" and pub == "approved":
        errors.append("review_required_cannot_be_approved")
    if pub == "approved" and legal != "approved":
        errors.append("approved_publication_requires_approved_legal")

    # proxy must not be labeled as official PPP in method naming
    method = (row.get("currency_conversion_method") or "").lower()
    if "official_ppp" in method or method == "ppp":
        errors.append("official_ppp_method_not_allowed")

    return ValidationResult(ok=len(errors) == 0, errors=errors)


def can_publish_public_benchmark(row: dict[str, Any]) -> bool:
    """Conservative gate for public salary benchmark eligibility."""
    if not validate_observation(row).ok:
        return False
    if row.get("observation_type") in {"unknown", "synthetic"}:
        return False
    if row.get("legal_status") != "approved":
        return False
    if row.get("publication_status") != "approved":
        return False
    return True
