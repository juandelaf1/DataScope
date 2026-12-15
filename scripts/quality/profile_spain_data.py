"""Reproducible profiling for Spain salary datasets (P0.2.1).

Usage:
  uv run python scripts/quality/profile_spain_data.py
  uv run python scripts/quality/profile_spain_data.py --json-out .local/profile_spain.json

Outputs a human-readable summary to stdout and optionally machine-readable JSON.
Machine-readable output may contain aggregate stats only; do not publish restricted raw rows.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = ROOT / "data/espana/spain_salaries_2026_unified.csv"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def profile_df(df: pd.DataFrame, source_path: Path) -> dict:
    report: dict = {}
    try:
        dataset_name = str(source_path.relative_to(ROOT))
    except ValueError:
        dataset_name = str(source_path)
    report["dataset"] = dataset_name.replace("\\", "/")
    report["sha256"] = sha256(source_path)
    report["rows"] = int(len(df))
    report["columns"] = list(df.columns)
    report["missingness"] = {c: {"missing": int(df[c].isna().sum()), "missing_pct": round(float(df[c].isna().mean() * 100), 3)} for c in df.columns}
    report["exact_duplicate_rows"] = int(df.duplicated().sum())
    # potential business-key duplicates (conservative key when fields exist)
    key_candidates = [c for c in ["source", "job_title", "role_normalized", "seniority", "salary_eur", "country", "year"] if c in df.columns]
    report["duplicate_business_key"] = {"fields": key_candidates, "duplicate_rows": int(df.duplicated(subset=key_candidates).sum()) if key_candidates else None}
    # salary quality
    sq: dict = {}
    if "salary_eur" in df.columns:
        s = pd.to_numeric(df["salary_eur"], errors="coerce")
        sq["non_numeric"] = int(s.isna().sum() - df["salary_eur"].isna().sum())
        sq["negative"] = int((s < 0).sum())
        sq["zero"] = int((s == 0).sum())
        sq["min"] = float(s.min()) if s.notna().any() else None
        sq["max"] = float(s.max()) if s.notna().any() else None
        sq["median"] = float(s.median()) if s.notna().any() else None
    for col in ["currency_code", "salary_period", "salary_gross_net", "salary_currency"]:
        if col in df.columns:
            sq[f"{col}_distribution"] = {str(k): int(v) for k, v in df[col].fillna("MISSING").value_counts().head(20).items()}
    if "salary_min_original" in df.columns and "salary_max_original" in df.columns:
        mn = pd.to_numeric(df["salary_min_original"], errors="coerce")
        mx = pd.to_numeric(df["salary_max_original"], errors="coerce")
        sq["min_gt_max_rows"] = int(((mn.notna()) & (mx.notna()) & (mn > mx)).sum())
        sq["missing_min"] = int(mn.isna().sum())
        sq["missing_max"] = int(mx.isna().sum())
    report["salary_quality"] = sq
    # evidence/source quality
    eq: dict = {}
    for col in ["source", "source_id", "observation_type", "derivation_type", "data_layer", "legal_status", "publication_status"]:
        if col in df.columns:
            eq[f"{col}_counts"] = {str(k): int(v) for k, v in df[col].fillna("MISSING").value_counts().items()}
        else:
            eq[f"{col}_counts"] = {"__missing_column__": int(len(df))}
    prov_cols = [c for c in ["source_id", "observation_type", "derivation_type", "legal_status", "publication_status", "methodology_version"] if c in df.columns]
    eq["provenance_columns_present"] = prov_cols
    eq["provenance_columns_missing"] = [c for c in ["source_id", "observation_type", "derivation_type", "legal_status", "publication_status", "methodology_version"] if c not in df.columns]
    report["evidence_quality"] = eq
    # coverage
    cov: dict = {}
    for col in ["role_normalized", "seniority", "country", "country_name", "year"]:
        if col in df.columns:
            cov[f"{col}_nunique"] = int(df[col].nunique(dropna=True))
            if col in ["role_normalized", "seniority", "country_name", "year"]:
                cov[f"{col}_top"] = {str(k): int(v) for k, v in df[col].fillna("MISSING").value_counts().head(10).items()}
    report["coverage"] = cov
    # quality assessment (conservative)
    assessment = {
        "structural_validity": "pass" if report["rows"] > 0 and len(df.columns) > 0 else "fail",
        "salary_validity": "review_required",
        "evidence_consistency": "fail" if eq["provenance_columns_missing"] else "review_required",
        "provenance_completeness": "incomplete" if eq["provenance_columns_missing"] else "review_required",
        "publication_eligibility": "not_eligible" ,  # conservative default
    }
    # If evidence columns exist, check for unknown/restricted
    if "observation_type" in df.columns:
        unknown = int((df["observation_type"].fillna("unknown") == "unknown").sum())
        synthetic = int((df["observation_type"].fillna("") == "synthetic").sum())
        assessment["unknown_observation_rows"] = unknown
        assessment["synthetic_observation_rows"] = synthetic
    report["assessment"] = assessment
    report["limitations"] = [
        "Aggregated profile only; no raw restricted rows included.",
        "Duplicate business-key is heuristic and does not prove record duplication.",
        "Publication eligibility is conservative default; requires rights/provenance review.",
    ]
    return report


def render_md(report: dict) -> str:
    lines = []
    lines.append("# Spain Data Profile")
    lines.append("")
    lines.append(f"- Dataset: `{report['dataset']}`")
    lines.append(f"- SHA-256: `{report['sha256']}`")
    lines.append(f"- Rows: **{report['rows']}**")
    lines.append(f"- Columns: **{len(report['columns'])}**")
    lines.append("")
    lines.append("## Structure")
    lines.append("")
    lines.append(f"- Exact duplicate rows: **{report['exact_duplicate_rows']}**")
    bk = report["duplicate_business_key"]
    lines.append(f"- Potential duplicate business-key rows ({', '.join(bk['fields'])}): **{bk['duplicate_rows']}**")
    lines.append("")
    lines.append("## Missingness (selected)")
    lines.append("")
    lines.append("| Column | Missing | Missing % |")
    lines.append("|---|---:|---:|")
    for c, v in report["missingness"].items():
        if v["missing"] > 0 or c in ["source_id","observation_type","derivation_type","legal_status","publication_status","salary_gross_net","currency_code"]:
            lines.append(f"| {c} | {v['missing']} | {v['missing_pct']}% |")
    lines.append("")
    lines.append("## Salary quality")
    lines.append("")
    for k, v in report["salary_quality"].items():
        lines.append(f"- {k}: `{v}`")
    lines.append("")
    lines.append("## Evidence / governance")
    lines.append("")
    for k, v in report["evidence_quality"].items():
        lines.append(f"- {k}: `{v}`")
    lines.append("")
    lines.append("## Coverage")
    lines.append("")
    for k, v in report["coverage"].items():
        lines.append(f"- {k}: `{v}`")
    lines.append("")
    lines.append("## Assessment (conservative)")
    lines.append("")
    for k, v in report["assessment"].items():
        lines.append(f"- {k}: **{v}**")
    lines.append("")
    lines.append("## Limitations")
    for l in report["limitations"]:
        lines.append(f"- {l}")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default=str(DEFAULT_INPUT))
    ap.add_argument("--json-out", default="")
    ap.add_argument("--md-out", default="")
    args = ap.parse_args()
    path = Path(args.input)
    if not path.is_absolute():
        path = ROOT / path
    df = pd.read_csv(path)
    report = profile_df(df, path)
    md = render_md(report)
    print(md)
    if args.json_out:
        out = Path(args.json_out)
        if not out.is_absolute():
            out = ROOT / out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote JSON: {out}")
    if args.md_out:
        out = Path(args.md_out)
        if not out.is_absolute():
            out = ROOT / out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(md, encoding="utf-8")
        print(f"Wrote MD: {out}")


if __name__ == "__main__":
    main()
