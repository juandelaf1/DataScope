# Canonical Salary Observation Contract (P0.2)

## Purpose
Reusable contract for salary observations across markets (Spain first). Preserves source evidence and separates transformations/governance.

## Required fields (minimum for a usable salary observation)
| Field | Type | Notes |
|---|---|---|
| observation_id | string | Stable unique id (source + source_record + hash) |
| source_id | string | Must exist in `data/source_registry.csv` |
| country_code | string | ISO 3166-1 alpha-2 |
| observation_type | enum | observed/published_range/official_statistic/synthetic/unknown |
| derivation_type | enum | original/parsed/normalized/sampled/aggregated/calculated/proxy |
| data_layer | enum | raw/staging/intermediate/mart |
| legal_status | enum | approved/review_required/restricted/quarantine |
| publication_status | enum | approved/candidate_aggregate/review_required/restricted |
| methodology_version | string | e.g. `p0.2-v1` |

## Optional / conditional fields
| Field | Type | Notes |
|---|---|---|
| source_record_id | string | Original source id/reference |
| ingestion_run_id | string | Pipeline/run identifier |
| location_id | string | Subnational location (separate from country_code) |
| market_segment_id | string | Market segment (separate from country_code) |
| role_id / role_normalized | string | Normalized role taxonomy id/name |
| seniority_id / seniority | string | Intern/Junior/Mid/Senior/Lead/Manager/Staff/Principal/Director/VP/unknown |
| skill_ids | array[string] | Only when available/justified |
| currency_code | string | ISO 4217 (original currency) |
| salary_period | enum | hour/day/week/month/year/unknown |
| salary_min_original | number|null | Original min; preserve range |
| salary_max_original | number|null | Original max; preserve range |
| salary_gross_net | enum | gross/net/unknown |
| reference_period_start/end | date|null | Validity period |
| salary_min_annualized | number|null | Calculated only with explicit method |
| salary_max_annualized | number|null | Calculated only with explicit method |
| annualization_method | string|null | Required when annualized values present |
| currency_conversion_method | string|null | Required when converted; nominal FX != official PPP |
| source_evidence_reference | string|null | URL/id/review note reference |

## Validation rules
- `salary_min_original <= salary_max_original` when both present.
- No negative salary values.
- If only one bound exists, do not fabricate midpoint/other bound.
- `gross/net` unknown must remain `unknown`.
- `synthetic` cannot be represented as `observed`.
- `unknown` observation_type cannot be used in benchmark marts.
- `restricted/quarantine/review_required` publication cannot be exposed as approved public output.
- `annualized` values require `annualization_method`; converted values require `currency_conversion_method`.
- Proxy values must be labeled proxy (not official PPP).

## Example (synthetic demo data only; not a real salary observation)
```json
{
  "observation_id": "demo:synthetic:es:data-engineer:senior:001",
  "source_id": "es_manfred_guide",
  "country_code": "ES",
  "market_segment_id": "spain_tech",
  "role_normalized": "Data Engineer",
  "seniority": "Senior",
  "currency_code": "EUR",
  "salary_period": "year",
  "salary_min_original": 46000,
  "salary_max_original": 60000,
  "salary_gross_net": "unknown",
  "observation_type": "synthetic",
  "derivation_type": "sampled",
  "data_layer": "intermediate",
  "legal_status": "review_required",
  "publication_status": "restricted",
  "methodology_version": "p0.2-v1",
  "annualization_method": null,
  "currency_conversion_method": null,
  "source_evidence_reference": "published_range:manfred_2026_demo"
}
```
