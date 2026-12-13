# Data Semantics (P0.2)

## Purpose
Define canonical, reusable semantics for labour-market observations. Spain is the first implementation; rules are market-agnostic.

## 1) Evidence dimensions (independent)

### observation_type (what the record is)
- `observed` — directly observed record from an authorized source (e.g., verified offer record with documented permission).
- `published_range` — published salary range/band (min/max/median band), not an individual observed salary.
- `official_statistic` — aggregate statistic published by an official body (e.g., Eurostat).
- `synthetic` — generated/simulated value (e.g., sampled from a published range). Must never be presented as observed.
- `unknown` — provenance not confirmed; cannot be used for public benchmark claims.

### derivation_type (what happened to the value)
- `original` — source value as provided.
- `parsed` — extracted/parsed from text or structured source.
- `normalized` — standardized (role/title/currency code/period label) without changing meaning.
- `sampled` — generated from a range/distribution (synthetic).
- `aggregated` — grouped/rolled up from multiple records.
- `calculated` — deterministic calculation (e.g., annualization, midpoint where both bounds exist).
- `proxy` — approximation indicator (e.g., GDP-per-capita ratio used as purchasing-power proxy).

### data_layer (where it lives)
- `raw`
- `staging`
- `intermediate`
- `mart`

`derived` is **not** used as a substitute for these dimensions.

## 2) Governance fields (independent)
- `legal_status` — e.g., `approved`, `review_required`, `restricted`, `quarantine`.
- `publication_status` — e.g., `approved`, `candidate_aggregate`, `review_required`, `restricted`.
- `source_id` — stable registry identifier.
- `methodology_version` — transformation/contract version.
- `ingestion_run_id` — execution/load identifier.

Conservative defaults: `review_required` when rights/review are not documented. Only `approved` with documented redistribution permission/review evidence.

## 3) Valid/invalid combinations (rules)

- `synthetic` + `sampled` is valid; `synthetic` must never be relabeled `observed` after normalization/aggregation.
- `published_range` must preserve min/max bounds; do not fabricate midpoint as observed.
- `official_statistic` may be `original` or `calculated/proxy` depending on transformation; proxy must not be named official PPP.
- `unknown` observation_type cannot enter public benchmark marts.
- `restricted`/`quarantine` legal status cannot enter public marts.
- `publication_status=approved` requires documented rights/review evidence and eligible legal status.
- Aggregation does **not** grant redistribution permission.

## 4) Current mappings (conservative)
- Manfred range-sampled Spain values: `observation_type=synthetic`, `derivation_type=sampled`, `data_layer=intermediate/staging` (internal only).
- Glassdoor random range values in Spain loader: `synthetic` / `unknown` provenance until rights/provenance confirmed; internal only.
- Eurostat population/GDP context: official statistics; GDP-per-capita ratio is `derivation_type=proxy` purchasing-power proxy (**not official PPP**).
- Kaggle/LinkedIn/InfoJobs raw records: restricted/review-required; no raw republication.

## 5) Publication rule
Only `official_statistic`, approved `derived/aggregated` outputs from reviewed sources, or clearly labeled `synthetic` demo data may be published. `unknown`/restricted/quarantined raw records are never published. Aggregation alone does not change publication status.
