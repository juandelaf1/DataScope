# P0.2 Spain Data Foundation Audit

- Date: 2026-12-13
- Branch/worktree: `p0-2-spain-data-foundation` (isolated worktree from `91dfef4`)
- Scope: committed repository state at `91dfef4` (P0.1.4). Local-only WIP in main workspace was inventoried but NOT used as published evidence.

## 1. Repository / WIP state (verified)

- Main workspace branch: `p0-1-verified-claims-ci` @ `91dfef4` (`P0.1.4: reconcile public claims and release integrity`).
- PR #1 open/unmerged (per owner context). P0.2 work isolated in worktree/branch `p0-2-spain-data-foundation` based on `91dfef4`.
- Main workspace has unrelated local WIP (modified dashboard/data/analytics/uv.lock/kaggle_release metadata; untracked `api/`, `contracts/`, ingestion scripts, etc.). Not staged, not copied into P0.2.

## 2. Spain source & dataset inventory (committed)

| Source / dataset | Geography / period | Fields (observed) | Original currency / period | Gross/net | Evidence type (current) | Derivation | Rows (committed) | Missingness / duplicates | Provenance / legal | Publication eligibility |
|---|---|---|---|---|---|---|---:|---|---|---|
| `data/espana/spain_salaries_2026_unified.csv` (internal working dataset) | ES, 2020-2026 mixed | source, job_title, role_normalized, seniority, salary_eur, salary_usd, country, year (+dataset) | Mixed; stored as EUR/USD numeric | Unknown/not captured | **Mixed**: published-range sampled synthetic + third-party observed/scraped/unknown | sampled/normalized/converted | 2,932 | Not fully profiled in this pass; duplicates unknown | Rights/provenance review required; contains restricted third-party inputs | **Not publishable as benchmark** (`review_required`/restricted) |
| Manfred 2026 guide ranges (`scripts/load_spain_2026.py`) | ES, 2026 guide | role/seniority min-max annual EUR ranges | EUR annual (published range) | Not specified | `published_range` source; loader emits **synthetic sampled** values | sampled (triangular), annualized original range | 2,700 generated when run (n_per_role=200) | No source IDs; synthetic duplicates possible | Rights review required; published ranges != observed salaries | **Not publishable as observed salaries**; ranges usable only with rights review + labeling |
| Kaggle DS salaries 2024 (Spain subset, runtime) | ES company_location, 2020-2024 | job_title, salary, salary_currency/salary_in_usd, experience, work_year | source currency varies; loader maps `salary` to `salary_eur` | Not captured | third-party dataset, evidence uncertain | normalized/converted | 127 ES rows expected (per prior repo notes) | Runtime download; not version-pinned | Third-party terms review required | `review_required` |
| Existing scraped Spain data (`data/espana/spain_tech_salaries_scraped.csv`) | ES, 2026 | rol/rango_salarial/experiencia | EUR range text | Unknown | scraped/unknown | parsed midpoint/range | 116 rows (per code comment) | small; provenance limited | Restricted/review required | **Restricted** |
| Glassdoor ES benchmarks (embedded in loader) | ES, 2026 | role min-max | EUR (claimed) | Unknown | **synthetic/unknown provenance** (random uniform from hardcoded ranges) | sampled/randomized | 105 generated | no provenance IDs | Rights/provenance unverified | **Not publishable** |
| Eurostat demo_pjan/nama_10_gdp (`scripts/load_eurostat.py`) | EU/EEA+ countries, 1960-2025 | population, GDP, derived per-capita | EUR/MEUR | n/a | official_statistic inputs; derived proxy output | calculated/proxy | 1,268 proxy rows in release artifact | low structural risk | Eurostat reuse generally allowed; attribution/reuse terms apply | Proxy context publishable as **derived/proxy, not official PPP** |
| `data/global/global_salaries_unified.csv` (internal working dataset) | multi-country, 2020-2024 | unified salary fields | mixed | Unknown/mixed | mixed third-party/derived | normalized/converted | 5,370 | duplicates/provenance not fully audited | third-party restricted/review required | **Not public benchmark** |

## 3. Key findings (verified)

### Evidence / semantics
- Loader outputs lack canonical evidence fields (`observation_type`, `derivation_type`, `data_layer`, `legal_status`, `publication_status`, `source_id`, `methodology_version`, `ingestion_run_id`).
- Manfred values are generated via triangular sampling from published ranges (`generate_manfred_records`) — **synthetic/sampled**, not observed salaries.
- Glassdoor ES values are random uniform samples from hardcoded ranges — **synthetic/unknown provenance**.
- `load_spain_2026.py` mixes synthetic and third-party records into one unified salary dataset.

### Salary transformation risks
- Hardcoded FX conversion `salary_usd = salary_eur * 1.08` (no date/source/method metadata).
- Kaggle Spain loader assigns `salary_eur = df['salary']` without verifying currency is EUR (currency mislabeling risk).
- Midpoint parsing exists for scraped ranges; no guard is visible for "min-only" offers in this committed script (needs conservative handling where applicable).
- Gross/net status not captured.

### PPP / proxy
- `scripts/load_eurostat.py` computed GDP-per-capita ratio but named/printed it as "PPP rate" and used `ppp_rate` column. **Fixed in P0.2**: messaging now states purchasing-power proxy (not official PPP); added `purchasing_power_proxy_rate` column and kept `ppp_rate` as backward-compatible alias.

### Taxonomy
- `normalize_titles.py` mapped `Analytics Engineer` to `Data Analyst` (incorrect). **Fixed in P0.2** with explicit role mapping and tests; ADR added.

### Governance
- `data/source_registry.csv` was minimal and did not explicitly cover key Spain/third-party sources or conservative rights states.
- No canonical salary observation contract/schema existed in committed docs.

## 4. Assumptions / open questions

- Exact legal redistribution terms for Kaggle datasets, Manfred guide reuse, Glassdoor-derived data, and InfoJobs scraping remain **review required**.
- Committed Spain/global CSVs may contain rows whose provenance cannot be fully reconstructed from current code alone.
- Duplicate-rate and field-level missingness profiling should be computed by a reproducible profiling job in a later hardening pass (not estimated manually here).

## 5. P0.2 actions taken (this branch)

- Corrected Analytics Engineer taxonomy + tests.
- Corrected Eurostat proxy naming/messaging (kept backward-compatible alias).
- Added canonical data semantics (3 dimensions) and contract docs.
- Added Spain source pack and improved source registry.
- Added evidence/quality validation tests for semantics and contract rules.
