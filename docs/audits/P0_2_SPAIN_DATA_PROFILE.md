# P0.2 Spain Data Profile (reproducible)

- Generated from committed input via scripts/quality/profile_spain_data.py (deterministic, aggregate-only).
- Command: uv run python scripts/quality/profile_spain_data.py --md-out docs/audits/P0_2_SPAIN_DATA_PROFILE.md --json-out .local/profiles/spain_profile.json
- Machine-readable JSON is intentionally written to .local/ (gitignored) to avoid publishing restricted-derived artifacts.

## Methodology
- Profile uses the committed CSV as-is (no mutation, no row deletion).
- Reports structure, missingness, exact duplicates, heuristic business-key duplicates, salary quality, evidence/governance columns, coverage, and conservative publication assessment.
- No raw source rows or individual restricted salary observations are published.


- Dataset: `data/espana/spain_salaries_2026_unified.csv`
- SHA-256: `74635838ff6417258933a095167c686cb98857db88e4efb9e79be6a27b9e4c2f`
- Rows: **2932**
- Columns: **10**

## Structure

- Exact duplicate rows: **830**
- Potential duplicate business-key rows (source, job_title, role_normalized, seniority, salary_eur, country, year): **830**

## Missingness (selected)

| Column | Missing | Missing % |
|---|---:|---:|

## Salary quality

- non_numeric: `0`
- negative: `0`
- zero: `0`
- min: `20000.0`
- max: `253750.0`
- median: `40000.0`

## Evidence / governance

- source_counts: `{'Manfred 2026': 2700, 'Kaggle DS 2024': 127, 'Glassdoor ES': 105}`
- source_id_counts: `{'__missing_column__': 2932}`
- observation_type_counts: `{'__missing_column__': 2932}`
- derivation_type_counts: `{'__missing_column__': 2932}`
- data_layer_counts: `{'__missing_column__': 2932}`
- legal_status_counts: `{'__missing_column__': 2932}`
- publication_status_counts: `{'__missing_column__': 2932}`
- provenance_columns_present: `[]`
- provenance_columns_missing: `['source_id', 'observation_type', 'derivation_type', 'legal_status', 'publication_status', 'methodology_version']`

## Coverage

- role_normalized_nunique: `17`
- role_normalized_top: `{'Data Scientist': 278, 'Data Engineer': 241, 'Data Analyst': 235, 'ML Engineer': 219, 'Backend Engineer': 215, 'DevOps Engineer': 215, 'AI Engineer': 205, 'Frontend Engineer': 200, 'Fullstack Engineer': 200, 'Mobile Engineer': 200}`
- seniority_nunique: `4`
- seniority_top: `{'Mid': 1076, 'Senior': 963, 'Junior': 609, 'Lead': 284}`
- country_nunique: `1`
- country_name_nunique: `1`
- country_name_top: `{'Spain': 2932}`
- year_nunique: `6`
- year_top: `{'2026': 2805, '2023': 70, '2022': 41, '2024': 9, '2021': 5, '2020': 2}`

## Assessment (conservative)

- structural_validity: **pass**
- salary_validity: **review_required**
- evidence_consistency: **fail**
- provenance_completeness: **incomplete**
- publication_eligibility: **not_eligible**

## Limitations
- Aggregated profile only; no raw restricted rows included.
- Duplicate business-key is heuristic and does not prove record duplication.
- Publication eligibility is conservative default; requires rights/provenance review.

