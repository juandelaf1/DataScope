# Data Semantics (P0.1)

## Evidence classes
- `observed`: directly observed record from an authorized source (e.g., official statistic row or verified offer record with documented permission).
- `published_range`: salary range published by a source (min/max/median band), not an individual observed salary.
- `official_statistic`: aggregate statistic published by an official body (e.g., Eurostat).
- `derived`: computed from other fields (midpoint, annualized value, normalized role, index, uplift).
- `synthetic`: generated/simulated value (e.g., sampled from a published range). Must never be presented as observed.
- `proxy`: indicator used as approximation (e.g., GDP-per-capita ratio used as purchasing-power proxy). Must not be named as official PPP.
- `unknown`: provenance not confirmed; cannot be used for public benchmark claims.

## Current mappings (conservative)
- Manfred range-sampled Spain values: `synthetic` (derived from published ranges, not observed individual salaries).
- Glassdoor random range values in Spain loader: `synthetic` / `unknown` until rights/provenance confirmed.
- Eurostat population/GDP/PPP-rate fields in current pipeline: `derived`/`proxy` (GDP-per-capita ratio proxy; not official PPP factor).
- Kaggle release analytics CSVs: `derived` aggregate outputs; publication status is `review_required` until source rights are documented.

## Publication rule
Only `official_statistic`, `derived` aggregates from approved sources, or clearly labeled `synthetic` demo data may be published. `unknown`/restricted/quarantined raw records are never published.

Aggregation does **not** by itself grant redistribution permission. An output may be called "approved for public release" only when source rights and applicable conditions have been reviewed and recorded.

## Duplicates
- Row equality in an aggregated output does **not** by itself prove duplication of origin.
- Do not delete rows automatically.
- Later task: investigate duplicates by source, observation type, and aggregation grain before any dedupe action.
