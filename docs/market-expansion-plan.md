# DataScope — Market Expansion Plan

## Goal
Scale DataScope as a **market salary intelligence module** (not a raw job scraper): produce comparable, trusted salary/role/company signals by market, served as aggregated marts/API for consumers (e.g., Skillmatch) in read-only mode.

## What already exists
- ETL + normalization + curated global/Spain datasets.
- DuckDB/dbt marts, feature mart (`salary_index`, `ppp_uplift_pct`, `confidence_level`, outlier rate).
- Public safe demo (GitHub Pages) + Kaggle aggregated dataset + FastAPI v1 contract.
- Governance: `DATA_NOTICE.md`, quarantine flow, `scripts/guard_skillmatch_import.py`, `scripts/robots_check.py`.
- Source registry starter: `data/source_registry.csv`.

## Expansion strategy (Spain first, then expand)

**Current decision (2026-12-13):** Spain is the initial market. International expansion is postponed until data quality, methodology, and coverage are validated in Spain.

## By market (future phases)
### Tier A — Global normalization base (low risk)
Eurostat/OECD/ILO/World Bank for PPP, wages, inflation, employment. Purpose: comparable salaries across countries.

### Tier B — Official market sources (per country)
Priority 10 markets: ES, US, UK, DE, FR, NL, IT, BR, MX, IN.
For each market: 1 official stats source + 1 demand signal source (open/API/ATS with terms review).

### Tier C — Demand signals (ATS/feeds, controlled)
Use RASPAL/ATS/public feeds for role/skill/location/company demand. Only with robots+ToS review, rate limits, attribution, PII scan. Output aggregated marts, not raw republication.

### Tier D — Licensed/partner data
For high-quality salary coverage at scale, use licensed/commercial/partner sources.

## Source onboarding checklist (gate)
1. Legal: license/ToS/robots reviewed (`legal_status`).
2. PII: scan + minimization.
3. Schema: mapped to canonical fields.
4. Quality: currency/period/range validation, dedupe, freshness.
5. Publish: aggregated mart only; raw stays quarantined.
6. Contract: versioned schema + provenance + confidence.

## Coverage KPIs (per market)
- `coverage_pct` (roles/countries with data)
- `salary_rows_n` / `demand_rows_n`
- `median_confidence` (by sample size/dispersion)
- `freshness_days`
- `% salary with both bounds + known currency`

## Differentiator (our edge)
1. **Trusted & comparable**: PPP-normalized, confidence-scored, provenance-tagged metrics (not just scraped listings).
2. **Analytics-engineering grade**: reproducible ETL + dbt tests/contracts + data quality gates.
3. **Safe-to-serve module**: read-only API/exports for products like Skillmatch, with quarantine/governance by default.
4. **Decision-ready outputs**: salary bands, seniority premium, market demand, company signals — actionable for hiring/valuation.

## 30/60/90 plan
- 30 days: source registry complete for 10 markets; onboard 3 official sources; publish `market_coverage` mart.
- 60 days: add demand-signal marts (aggregated) + confidence scoring; CI checks for source freshness/quality.
- 90 days: v1 "Market Intelligence" API (salary benchmark + demand + company signals) with per-source legal status.
