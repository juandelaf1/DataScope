"""Data loading for the P0.5 analytics pages.

Pages read the canonical analytical dataset built by P0.4
(``scripts/analytics/salary_analytics.py``) from
``data/analytics/canonical_salaries.csv`` or the
``DATASCOPE_ANALYTICAL_DATASET`` environment variable. When no eligible dataset
exists, pages render an explicit no-data state instead of inventing values.
"""
from __future__ import annotations

import csv
import os
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / "scripts"))

from analytics.salary_analytics import (  # noqa: E402
    build_canonical_dataset,
    geographic_comparison,
    group_metrics,
    role_seniority_analysis,
    sample_quality_report,
)

DEFAULT_DATASET = BASE / "data" / "analytics" / "canonical_salaries.csv"
_NUMERIC_FIELDS = {"salary_min_annualized", "salary_max_annualized", "analytical_value"}


def dataset_path() -> Path:
    override = os.environ.get("DATASCOPE_ANALYTICAL_DATASET")
    return Path(override) if override else DEFAULT_DATASET


def load_rows(path: Path | None = None) -> list[dict]:
    target = path or dataset_path()
    if not target.exists():
        return []
    with target.open(newline="", encoding="utf-8") as handle:
        rows = []
        for raw in csv.DictReader(handle):
            row = dict(raw)
            for field in _NUMERIC_FIELDS:
                if row.get(field) not in (None, ""):
                    try:
                        row[field] = float(row[field])
                    except (TypeError, ValueError):
                        pass
            rows.append(row)
        return rows


def load_canonical(path: Path | None = None):
    """Return (dataset, excluded, quality_report) for the configured dataset."""
    rows = load_rows(path)
    dataset, excluded = build_canonical_dataset(rows)
    # Rows already carrying analytical_value (canonical CSV) stay eligible: rebuild
    # keeps them because eligibility re-derives the value from the bounds.
    report = sample_quality_report(rows, dataset, excluded)
    return dataset, excluded, report


__all__ = [
    "build_canonical_dataset",
    "dataset_path",
    "geographic_comparison",
    "group_metrics",
    "load_canonical",
    "load_rows",
    "role_seniority_analysis",
    "sample_quality_report",
]
