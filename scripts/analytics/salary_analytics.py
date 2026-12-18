"""Salary analytics methodology and canonical analytical model (P0.4, issues #22-#26).

Rules (methodology v1, owner-tunable constants in this module):

- An observation is analytically eligible only when it passes the canonical salary
  contract, has ``legal_status=approved``, has ``publication_status`` in
  {approved, candidate_aggregate}, is not synthetic/unknown, and carries a numeric
  annualized salary value. Everything else is excluded with a recorded reason.
- The analytical value is derived only from present bounds: the midpoint when both
  annualized bounds exist (``midpoint_of_range``), otherwise the single present
  bound (``single_bound``). No bound is ever fabricated.
- Annualized values require ``annualization_method``; converted values require
  ``currency_conversion_method``.
- Group metrics are suppressed below a minimum group size (default 30). Small
  groups are reported as suppressed, never published as benchmarks.
- Gross/net ``unknown`` stays a separate quality flag; metrics are never silently
  pooled as if the basis were known (the share is reported in quality reports).
"""
from __future__ import annotations

from statistics import mean
from typing import Any

from quality.salary_contract import validate_observation

METHODOLOGY_VERSION = "p0.4-v1"
MIN_GROUP_N = 30
ELIGIBLE_OBSERVATION_TYPES = {"observed", "published_range", "official_statistic"}
ELIGIBLE_PUBLICATION_STATUSES = {"approved", "candidate_aggregate"}
SENIORITY_ORDER = [
    "Intern", "Junior", "Mid", "Senior", "Lead", "Staff", "Principal",
    "Manager", "Director", "VP", "unknown",
]


def _num(value: Any) -> float | None:
    if isinstance(value, bool) or value is None or value == "":
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def percentile(values: list[float], pct: float) -> float:
    """Linear-interpolation percentile (deterministic, no external dependency)."""
    if not values:
        raise ValueError("percentile of empty sequence")
    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]
    rank = (pct / 100.0) * (len(ordered) - 1)
    lo = int(rank)
    hi = min(lo + 1, len(ordered) - 1)
    frac = rank - lo
    return ordered[lo] + (ordered[hi] - ordered[lo]) * frac


def eligibility_reasons(row: dict[str, Any]) -> list[str]:
    """Return every reason a row is NOT analytically eligible ([] means eligible)."""
    reasons: list[str] = []
    result = validate_observation(row)
    if not result.ok:
        reasons.extend(f"contract:{e}" for e in result.errors)
    if row.get("legal_status") != "approved":
        reasons.append("legal_status_not_approved")
    if row.get("publication_status") not in ELIGIBLE_PUBLICATION_STATUSES:
        reasons.append("publication_status_not_eligible")
    if row.get("observation_type") not in ELIGIBLE_OBSERVATION_TYPES:
        reasons.append("observation_type_not_eligible")
    lo, hi = _num(row.get("salary_min_annualized")), _num(row.get("salary_max_annualized"))
    if lo is None and hi is None:
        reasons.append("missing_annualized_salary")
    elif not row.get("annualization_method"):
        reasons.append("missing_annualization_method")
    if str(row.get("currency_converted", "")).lower() in {"true", "1", "yes"} and not row.get(
        "currency_conversion_method"
    ):
        reasons.append("missing_currency_conversion_method")
    return reasons


def analytical_value(row: dict[str, Any]) -> tuple[float, str]:
    lo, hi = _num(row.get("salary_min_annualized")), _num(row.get("salary_max_annualized"))
    if lo is not None and hi is not None:
        return (lo + hi) / 2.0, "midpoint_of_range"
    if lo is not None:
        return lo, "single_bound"
    return hi, "single_bound"  # type: ignore[return-value]


def build_canonical_dataset(
    rows: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Build the canonical analytical dataset (#23) from contract observations.

    Returns (dataset, excluded) where excluded entries are {observation_id, reasons}.
    Dataset rows keep the contract fields plus analytical_value/value_basis and the
    P0.4 methodology version.
    """
    dataset: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []
    for row in rows:
        reasons = eligibility_reasons(row)
        if reasons:
            excluded.append({"observation_id": row.get("observation_id"), "reasons": reasons})
            continue
        value, basis = analytical_value(row)
        canonical = dict(row)
        canonical["analytical_value"] = value
        canonical["value_basis"] = basis
        canonical["methodology_version"] = METHODOLOGY_VERSION
        dataset.append(canonical)
    return dataset, excluded


def group_metrics(rows: list[dict[str, Any]], keys: tuple[str, ...]) -> list[dict[str, Any]]:
    groups: dict[tuple, list[float]] = {}
    gross_unknown: dict[tuple, int] = {}
    for row in rows:
        group = tuple(row.get(k) or "unknown" for k in keys)
        groups.setdefault(group, []).append(float(row["analytical_value"]))
        if row.get("salary_gross_net", "unknown") == "unknown":
            gross_unknown[group] = gross_unknown.get(group, 0) + 1
    out: list[dict[str, Any]] = []
    for group in sorted(groups):
        values = groups[group]
        p25, median, p75 = percentile(values, 25), percentile(values, 50), percentile(values, 75)
        entry = {k: v for k, v in zip(keys, group)}
        entry.update(
            n=len(values), min=min(values), p25=p25, median=median, p75=p75, max=max(values),
            mean=mean(values), iqr=p75 - p25,
            gross_net_unknown_share=gross_unknown.get(group, 0) / len(values),
        )
        out.append(entry)
    return out


def _seniority_rank(row: dict[str, Any]) -> int:
    seniority = row.get("seniority") or row.get("seniority_id") or "unknown"
    return SENIORITY_ORDER.index(seniority) if seniority in SENIORITY_ORDER else len(SENIORITY_ORDER) - 1


def role_seniority_analysis(
    dataset: list[dict[str, Any]], min_n: int = MIN_GROUP_N
) -> dict[str, Any]:
    """Role x seniority metrics (#24); groups below min_n are suppressed."""
    metrics = group_metrics(dataset, ("role_normalized",))
    role_seniority = group_metrics(dataset, ("role_normalized", "seniority"))
    role_seniority.sort(key=lambda r: (r["role_normalized"], _seniority_rank(r)))
    published = [r for r in role_seniority if r["n"] >= min_n]
    suppressed = [(r["role_normalized"], r["seniority"]) for r in role_seniority if r["n"] < min_n]
    return {"by_role": metrics, "by_role_seniority": published, "suppressed": suppressed}  # type: ignore[return-value]


def geographic_comparison(
    dataset: list[dict[str, Any]], min_n: int = MIN_GROUP_N
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Country metrics (#25) only for groups meeting the evidence threshold."""
    metrics = group_metrics(dataset, ("country_code",))
    published = [r for r in metrics if r["n"] >= min_n]
    suppressed = [r for r in metrics if r["n"] < min_n]
    return published, suppressed


def sample_quality_report(
    rows: list[dict[str, Any]],
    dataset: list[dict[str, Any]],
    excluded: list[dict[str, Any]],
) -> dict[str, Any]:
    """Sample quality and benchmark eligibility report (#26)."""
    reason_counts: dict[str, int] = {}
    for entry in excluded:
        for reason in entry["reasons"]:
            reason_counts[reason] = reason_counts.get(reason, 0) + 1
    required = ["country_code", "role_normalized", "seniority", "currency_code", "salary_period", "salary_gross_net"]
    missing = {f: sum(1 for r in rows if r.get(f) in (None, "")) for f in required}
    unknown_gross = sum(1 for r in dataset if r.get("salary_gross_net", "unknown") == "unknown")
    return {
        "methodology_version": METHODOLOGY_VERSION,
        "input_rows": len(rows),
        "eligible_rows": len(dataset),
        "excluded_rows": len(excluded),
        "eligibility_rate": (len(dataset) / len(rows)) if rows else 0.0,
        "exclusion_reason_counts": reason_counts,
        "missing_field_counts": missing,
        "gross_net_unknown_share_eligible": (unknown_gross / len(dataset)) if dataset else 0.0,
        "benchmark_groups_meeting_threshold": len(
            [r for r in group_metrics(dataset, ("country_code",)) if r["n"] >= MIN_GROUP_N]
        ),
    }
