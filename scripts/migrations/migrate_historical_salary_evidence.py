"""Conservative migration for historical salary datasets to P0.2 evidence model.

Usage:
  uv run python scripts/migrations/migrate_historical_salary_evidence.py --input data/espana/spain_salaries_2026_unified.csv --output .local/migrations/spain_migrated.csv --dry-run
  uv run python scripts/migrations/migrate_historical_salary_evidence.py --input data/espana/spain_salaries_2026_unified.csv --output .local/migrations/spain_migrated.csv

Safety:
- Never overwrites input.
- Dry-run supported.
- Preserves original row values/count.
- Adds canonical evidence/governance columns conservatively.
- Does NOT approve restricted/unknown/review-required evidence.
- Outputs should be kept local (excluded from Git).
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
MIGRATION_VERSION = "p0.2.1-migration-v1"
DEFAULT_METHODOLOGY_VERSION = "p0.2-v1"
REQUIRED_INPUT_COLUMNS = {"source", "salary_eur"}

# Conservative source mapping based on committed Spain loader behavior.
SPAIN_SOURCE_MAP = {
    "Manfred 2026": {
        "source_id": "es_manfred_guide",
        "observation_type": "synthetic",
        "derivation_type": "sampled",
        "data_layer": "intermediate",
        "legal_status": "review_required",
        "publication_status": "restricted",
        "source_evidence_reference": "published_range:manfred_2026",
    },
    "Kaggle DS 2024": {
        "source_id": "global_kaggle_ds_salaries",
        "observation_type": "unknown",
        "derivation_type": "normalized",
        "data_layer": "staging",
        "legal_status": "review_required",
        "publication_status": "review_required",
        "source_evidence_reference": "third_party:kaggle_ds_2024",
    },
    "Glassdoor ES": {
        "source_id": "es_glassdoor",
        "observation_type": "synthetic",
        "derivation_type": "sampled",
        "data_layer": "intermediate",
        "legal_status": "restricted",
        "publication_status": "restricted",
        "source_evidence_reference": "hardcoded_range_demo_review_required",
    },
    "Spain Scraped": {
        "source_id": "es_scraped_legacy",
        "observation_type": "unknown",
        "derivation_type": "parsed",
        "data_layer": "staging",
        "legal_status": "restricted",
        "publication_status": "restricted",
        "source_evidence_reference": "legacy_scraped_spain",
    },
}

CANONICAL_COLUMNS = [
    "source_id",
    "observation_type",
    "derivation_type",
    "data_layer",
    "legal_status",
    "publication_status",
    "methodology_version",
    "ingestion_run_id",
    "source_evidence_reference",
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def resolve_mapping(source: str) -> dict:
    if source not in SPAIN_SOURCE_MAP:
        raise ValueError(f"Unknown source mapping for source={source!r}. Refusing to fabricate provenance.")
    return dict(SPAIN_SOURCE_MAP[source])


def migrate(df: pd.DataFrame, *, input_name: str) -> tuple[pd.DataFrame, dict]:
    missing = REQUIRED_INPUT_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required input columns: {sorted(missing)}")
    if "source" not in df.columns:
        raise ValueError("Missing required column: source")

    out = df.copy()
    # preserve original values by not touching existing columns except adding canonical ones
    unknown_sources = sorted(set(out["source"].dropna().astype(str)) - set(SPAIN_SOURCE_MAP.keys()))
    if unknown_sources:
        raise ValueError(f"Unknown source mapping for source values: {unknown_sources}")

    mappings = out["source"].astype(str).map(resolve_mapping)
    for col in CANONICAL_COLUMNS:
        if col == "methodology_version":
            out[col] = out.get(col, DEFAULT_METHODOLOGY_VERSION).fillna(DEFAULT_METHODOLOGY_VERSION) if col in out.columns else DEFAULT_METHODOLOGY_VERSION
        elif col == "ingestion_run_id":
            out[col] = out.get(col, f"migration:{MIGRATION_VERSION}:{Path(input_name).name}").fillna(f"migration:{MIGRATION_VERSION}:{Path(input_name).name}") if col in out.columns else f"migration:{MIGRATION_VERSION}:{Path(input_name).name}"
        else:
            values = mappings.map(lambda m: m[col])
            if col in out.columns:
                # do not overwrite existing non-null values; fill only missing
                out[col] = out[col].where(out[col].notna() & (out[col].astype(str) != ""), values)
            else:
                out[col] = values

    # conservative currency/period defaults only when absent; never relabel non-EUR
    if "currency_code" not in out.columns:
        out["currency_code"] = "EUR"
    if "salary_period" not in out.columns:
        out["salary_period"] = "year"
    if "salary_gross_net" not in out.columns:
        out["salary_gross_net"] = "unknown"

    # safety checks
    if len(out) != len(df):
        raise ValueError("Row count changed during migration")
    for col in df.columns:
        if not out[col].equals(df[col]):
            # allow same values but dtype/object nuances? compare by values
            if not (out[col].astype(str).fillna("__NA__").equals(df[col].astype(str).fillna("__NA__"))):
                raise ValueError(f"Original column changed during migration: {col}")

    # no approval promotion
    bad = out[(out["publication_status"] == "approved") & (out["legal_status"] != "approved")]
    if len(bad) > 0:
        raise ValueError("Invalid approval state produced")
    bad2 = out[(out["observation_type"].isin(["unknown", "synthetic"])) & (out["publication_status"] == "approved")]
    if len(bad2) > 0:
        raise ValueError("Synthetic/unknown cannot be approved")

    report = {
        "migration_version": MIGRATION_VERSION,
        "input_rows": int(len(df)),
        "output_rows": int(len(out)),
        "columns_added": [c for c in CANONICAL_COLUMNS + ["currency_code", "salary_period", "salary_gross_net"] if c not in df.columns],
        "source_counts": {str(k): int(v) for k, v in out["source"].value_counts().items()},
        "observation_type_counts": {str(k): int(v) for k, v in out["observation_type"].value_counts().items()},
        "publication_status_counts": {str(k): int(v) for k, v in out["publication_status"].value_counts().items()},
        "unresolved_or_review_required_rows": int(out["publication_status"].isin(["review_required", "restricted"]).sum()),
    }
    return out, report


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--report-out", default="")
    args = ap.parse_args()

    inp = Path(args.input)
    if not inp.is_absolute():
        inp = ROOT / inp
    outp = Path(args.output)
    if not outp.is_absolute():
        outp = ROOT / outp

    if not inp.exists():
        raise SystemExit(f"Input not found: {inp}")
    if outp.resolve() == inp.resolve():
        raise SystemExit("Refusing to overwrite input file")
    # safety: prevent writing into tracked data dirs by default
    resolved = outp.resolve()
    data_dir = (ROOT / "data").resolve()
    if str(resolved).lower().startswith(str(data_dir).lower()):
        raise SystemExit("Refusing to write migrated output under data/. Use a local excluded path (e.g. .local/migrations/).")

    df = pd.read_csv(inp)
    migrated, report = migrate(df, input_name=str(inp))
    report["input_sha256"] = sha256(inp)

    if args.dry_run:
        print(json.dumps({"dry_run": True, **report}, indent=2, ensure_ascii=False))
        return

    outp.parent.mkdir(parents=True, exist_ok=True)
    migrated.to_csv(outp, index=False, encoding="utf-8")
    report["output"] = str(outp)
    report["output_sha256"] = sha256(outp)
    if args.report_out:
        rp = Path(args.report_out)
        if not rp.is_absolute():
            rp = ROOT / rp
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"dry_run": False, **report}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
