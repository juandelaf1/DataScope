# Ingestion Connector and Source-Registry Audit (P0.3, issue #14)

> Status: audit complete for the code present in `main` at commit
> `ef3ad2ea2528f118e64326e9d211a91082dde897` (2026-12-15), after P0.3.0 operations
> hardening and the removal of the unaudited optional scraping extra.
> This document is an inventory and gap analysis. It does **not** authorize any source,
> connection, download, scraping operation or publication.

## 1. Purpose and scope

Issue #14 requires a factual audit of the existing ingestion surface before any permission
gate, connector interface or privacy control is implemented. The audit covers:

- `data/source_registry.csv`.
- Python entrypoints under `scripts/` that read, download, normalize, persist or aggregate
  salary/labour-market data.
- The legacy data files they read or write under `data/`.
- The current governance fields and the gaps between code and the P0.2 salary observation
  contract.

Out of scope: `RASPAL_SCRAPER` (issue #17), the optional `raspal` package (issue #18),
new source connections, scraping, bulk downloads, benchmark publication, deployment and
Skillmatch.

## 2. Method and evidence

- Read the source registry and all first-party Python scripts under `scripts/`.
- Searched for network clients, dataset downloads, file reads/writes and scraping imports.
- Compared the observed fields with `docs/data/salary_observation_contract.md` and
  `docs/methodology/data_semantics.md`.
- No network request, download, scrape or data mutation was executed during the audit.
- The audit records what the code does, not whether a source is legally usable.

## 3. Source-registry baseline

`data/source_registry.csv` is the only machine-readable source inventory. Its statuses are
conservative and are the baseline for the future permission gate.

| Source ID | Source | Access method | License status | Redistribution status | PII risk |
|---|---|---|---|---|---|
| `eu_eurostat` | Eurostat population/GDP | `api_tsv_bulk` | `open_reuse_with_attribution` | `approved_for_aggregated_context` | low |
| `es_ine` | INE Spain | `web_api_future` | `review_required` | `review_required` | low |
| `es_eures` | EURES | `api_feed` | `review_required` | `review_required` | medium |
| `us_bls_oews` | BLS OEWS | `download` | `review_required` | `review_required` | low |
| `us_greenhouse_boards` | Greenhouse public boards | `api` | `review_required` | `quarantine` | medium |
| `uk_official_labour_sources` | ONS/official UK | `web_download` | `review_required` | `review_required` | low |
| `de_official_labour_sources` | BA/Eurostat Germany | `web_download` | `review_required` | `review_required` | low |
| `fr_official_labour_sources` | France Travail/INSEE | `web_download` | `review_required` | `review_required` | low |
| `es_manfred_guide` | Manfred salary guide | `manual_report` | `review_required` | `review_required` | low |
| `es_infojobs` | InfoJobs Spain | `web_scrape` | `restricted` | `restricted` | high |
| `es_glassdoor` | Glassdoor ES | `web_scrape` | `restricted` | `restricted` | high |
| `global_kaggle_ds_salaries` | Kaggle DS Salaries | `download` | `review_required` | `review_required` | low |
| `global_kaggle_linkedin_jobs` | LinkedIn Job Postings (Kaggle) | `scrape_aggregated_dataset` | `restricted` | `restricted` | medium |
| `global_job_feeds` | RemoteOK/WWR/Jobicy/Himalayas | `api_feed` | `review_required` | `quarantine` | medium |

**Baseline conclusion:** no source is approved for observed salary ingestion or public
salary benchmarking. `eu_eurostat` is approved only for aggregated context with
attribution. All other sources remain `review_required`, `restricted` or `quarantine`.

## 4. Entrypoint inventory

| Entrypoint | Registry source(s) | Access observed | Persistence observed | Governance fields | Main findings |
|---|---|---|---|---|---|
| `scripts/pipeline/load_kaggle_ds.py` | `global_kaggle_ds_salaries` (inferred: `ruchi798/data-science-job-salaries`) | `kagglehub.dataset_download` when called | None in this module | None | Network download without a permission gate; no source-registry lookup; missing values defaulted to `Full-time`/`Medium`. |
| `scripts/pipeline/load_linkedin.py` | `global_kaggle_linkedin_jobs` (inferred: `arshkon/linkedin-job-postings`), plus tracked local CSV | Reads `data/linkedin_data_roles_procesed.csv`; falls back to `kagglehub.dataset_download` | Writes `data/linkedin_data_roles_procesed.csv` | None | Restricted source; unknown locations default to `US`; company size/employment type assumed; download has no gate. |
| `scripts/pipeline/load_spain.py` | `es_glassdoor`, `es_infojobs`/feeds (inferred), `es_ine`, legacy scraped (no ID) | Reads local CSVs under `data/espana/` | None | None | No registry lookup; no PII checks; all Spain coordinates hardcoded to Madrid; salary parser can misread plain numbers. |
| `scripts/load_spain_2026.py` | `es_manfred_guide`, `es_glassdoor`, `yusufdelikkaya/datascience-salaries-2024` (unregistered), legacy scraped (no ID) | Hardcoded ranges plus `kagglehub.dataset_download('yusufdelikkaya/datascience-salaries-2024')` | Writes `data/espana/spain_salaries_2026_unified.csv` | Partial (`observation_type`, `legal_status`, `publication_status`, `methodology_version`) | Synthetic sampling from published/hardcoded ranges; unregistered Kaggle dataset; no gate; legacy scraped data marked restricted but still persisted. |
| `scripts/load_global_salaries.py` | LinkedIn, Kaggle DS, Spain, `eu_eurostat` | Reads caches; may download Kaggle DS via `kagglehub` | Writes `data/global/kaggle_ds_salaries.csv` and `data/global/global_salaries_unified.csv` | None in the unified schema | Mixes restricted and review-required sources into one unified file with no governance columns; fallback download has no gate. |
| `scripts/load_eurostat.py` | `eu_eurostat` | `requests.get` to Eurostat TSV API | Writes `data/eurostat/*.csv` and `data/eurostat/ppp_rates.csv` | None in the output | Only source with approved aggregated-context status, but still no gate, no run ID, no sanitized error logging; fixed `1.08` EUR/USD demo conversion. |
| `scripts/normalize_titles.py` | LinkedIn (derived) | Reads `data/linkedin_data_roles_procesed.csv` | Writes `data/linkedin_data_normalized.csv` | None | Operates on restricted data without a gate; output remains tracked. |
| `scripts/pipeline/clean_normalize.py` | Unified/global inputs | In-memory DataFrame only | None | None | Drops/outlier-filters salary records without governance awareness; no quarantine. |
| `scripts/pipeline/enrich_countries.py` | Hardcoded country metadata | In-memory | None | None | Labels hardcoded factors as `ppp`; fills missing countries with arbitrary defaults; conflicts with the “proxy, not official PPP” rule. |
| `scripts/build_features_mart.py` | `data/global/global_salaries_unified.csv` | Local read | Writes `data/analytics/06_features_mart.csv` | None | Aggregates all rows without filtering `legal_status`/`publication_status`; output can contain restricted/mixed evidence. |
| `scripts/run_analytics.py` | Global unified or LinkedIn fallback | Local read | Writes `data/analytics/*.csv` and `*.md` | None | Same governance gap; fallback is the restricted LinkedIn file. |
| `scripts/export_tableau.py`, `scripts/export_tableau_v2.py`, `scripts/generate_plotly_viz.py` | Local analytics/global data | Local read | Writes exports/visualizations | None | Can surface restricted/mixed data; no publication guard. |
| `scripts/migrations/migrate_historical_salary_evidence.py` | Local historical CSVs | Local read | Writes to `.local/` (gitignored) only | Partial canonical fields | Conservative migration, but legacy provenance gaps remain; no ingestion run ID. |
| `scripts/quality/*`, `scripts/reporting/build_verified_claims.py` | Local files | Local read | Quality reports / claims hashes | Partial | No network; useful validation, but not a substitute for a permission gate. |

## 5. Findings

### F1 — No permission gate exists (blocker for ingestion)
There is no central check before network access or persistence. `kagglehub.dataset_download`
and `requests.get` are called directly. A source can be downloaded, written to `data/` and
aggregated regardless of its registry status. This violates the P0.3 requirement that every
operation be authorized before any request or persistence.

### F2 — Restricted LinkedIn data is tracked and enters downstream marts (critical)
`data/linkedin_data_roles_procesed.csv` and `data/linkedin_data_normalized.csv` are tracked
in the public repository and are derived from the restricted Kaggle LinkedIn source.
`load_global_salaries.py` includes LinkedIn in the global unified dataset, and
`build_features_mart.py` / `run_analytics.py` aggregate it without filtering governance
fields. This is a redistribution and publication risk, not only an ingestion risk.

### F3 — The unified schema drops governance fields (critical)
`scripts/pipeline/config.py` defines a legacy unified schema with no `source_id`,
`observation_type`, `legal_status`, `publication_status`, `methodology_version` or
`ingestion_run_id`. Downstream code cannot distinguish approved, review-required and
restricted evidence. The P0.2 canonical contract exists in documentation but is not enforced
by the legacy loader output.

### F4 — Source IDs in code do not all exist in the registry (high)
`es_scraped_legacy` and the `yusufdelikkaya/datascience-salaries-2024` Kaggle dataset are
used in code but are not registered. `ofertas_tech_spain.csv` is not explicitly mapped to a
registry source ID. A gate keyed by `source_id` cannot fail closed if the code uses
unregistered identifiers.

### F5 — Unknown provenance is silently converted into a country (high)
`load_linkedin.py` defaults an unrecognized location to `US`. `load_spain.py` assigns
Madrid coordinates to every Spain record. `load_kaggle_ds.py` and `load_linkedin.py` assume
employment type and company size. These assumptions fabricate provenance and location.

### F6 — Synthetic and observed evidence are mixed in a legacy pipeline (high)
`load_spain_2026.py` generates synthetic values from ranges with `np.random` and marks them
`synthetic`/`sampled`, which is correct locally, but the global pipeline can combine them
with observed/unknown records. Without a governance filter, synthetic values can reach
downstream analytics that do not inspect the labels.

### F7 — “PPP” labels conflict with the P0.2 proxy semantics (medium)
`enrich_countries.py` uses hardcoded `ppp` factors and fills missing countries with
`0.5`; `load_eurostat.py` computes a GDP-per-capita proxy but retains a `ppp_rate` alias and
uses a fixed `1.08` EUR/USD conversion. The docs say this is a purchasing-power proxy, not
official PPP. Code and output names must not imply official PPP.

### F8 — No ingestion run lineage or sanitized logging (high)
Legacy loaders do not emit `ingestion_run_id`, source record IDs or a structured audit log.
Errors are printed directly, which can expose URLs, paths or source payload details. There
is no quarantine path for failed contract validation.

### F9 — Persistence is unrestricted and sometimes tracked (high)
Loaders write into `data/` without a gate. Some outputs are tracked (`data/global/*`,
`data/espana/*`, `data/linkedin_*`), so an accidental run can modify the repository. Raw
third-party caches (`data/global/kaggle_ds_salaries.csv`) are also tracked.

### F10 — Scraping dependencies are present but unused in first-party scripts (informational)
`scrapling` remains a core dependency in `pyproject.toml`, but no first-party Python script
under `scripts/` imports it. The optional `scraping` extra (`raspal`) was removed in PR #34
and is no longer declared in `pyproject.toml` or resolved in `uv.lock`. The local
`RASPAL_SCRAPER` project and the `raspal` package still require the separate audits in
issues #17 and #18 before any use; neither is present in this repository.

### F11 — No tests cover ingestion permissions or governance (high)
The test suite covers cleaning, config, country enrichment, migration, normalization,
salary-contract validation, profiling and verified claims. No test asserts that a
restricted source is denied, that an unregistered source fails closed, or that a restricted
row cannot reach an analytics output.

### F12 - Restricted data remains tracked in the public repository (critical)
The Dockerfile no longer copies all of `data/`: PR #35 replaced it with an explicit
allowlist (`data/eurostat/` plus `data/source_registry.csv`) and `.dockerignore` excludes
the restricted/unapproved CSVs. That fixes image inclusion but **not** public repository
exposure. The restricted LinkedIn CSVs, the review-required Kaggle DS cache, the unified
datasets derived from them, and the analytics exports remain tracked in the current tree
and in Git history. A follow-up containment PR must remove them from the current tree,
add regression checks, and document that history rewriting requires owner approval.

## 6. Per-source decision table for P0.3

These are **current audit decisions**, not legal approvals.

| Source ID | Current registry state | Allowed in P0.3 now | Required before any change |
|---|---|---|---|
| `eu_eurostat` | approved for aggregated context | Local read of existing caches; gated refresh may be designed | Permission gate, attribution, run ID, proxy naming fix; raw redistribution not approved |
| `es_ine` | `review_required` | No network, no new persistence | Terms/robots review, official mapping, gate |
| `es_eures` | `review_required` | No connection | ToS/robots review, field minimization, gate |
| `us_bls_oews` | `review_required` | No connection | License/terms review, official mapping, gate |
| `us_greenhouse_boards` | `review_required` / `quarantine` | No connection | ToS review, PII review, gate |
| `uk/de/fr official` | `review_required` | No connection | Source-specific terms review, gate |
| `es_manfred_guide` | `review_required` | Local synthetic demo only, clearly labelled | Attribution/terms review before any redistribution |
| `es_infojobs` | `restricted` | No connection, no new persistence | Legal/ToS review, explicit owner authorization, gate |
| `es_glassdoor` | `restricted` | No connection, no new persistence | Legal/ToS review, explicit owner authorization, gate |
| `global_kaggle_ds_salaries` | `review_required` | Local read of existing cache only | License/terms review, provenance, gate |
| `global_kaggle_linkedin_jobs` | `restricted` | No new processing or publication | Legal/rights review, removal/quarantine plan, gate |
| `global_job_feeds` | `review_required` / `quarantine` | No connection | Per-feed ToS/robots review, PII review, gate |

## 7. Required controls before the first authorized connection

1. **Fail-closed registry lookup.** Every operation must resolve a `source_id` present in
   `data/source_registry.csv`; unknown IDs are denied.
2. **Operation-level permissions.** Distinguish at least `network_read`, `local_read`,
   `persist_raw`, `persist_derived` and `publish_aggregate`. A source approved for
   aggregated context is not approved for raw persistence.
3. **Explicit authorization record.** A run must carry source, operation, scope, reviewer,
   date and expiry. No global “allow all” flag in production.
4. **Gate before network and before write.** The check must run before the HTTP client and
   before any `to_csv`/file write, including caches.
5. **Lineage.** Emit `ingestion_run_id`, `source_id`, `source_record_id` and a content hash
   for every persisted record.
6. **Contract validation and quarantine.** Validate the P0.2 fields; invalid records go to
   quarantine, not into marts.
7. **Minimization and sanitization.** Drop raw PII fields before persistence; sanitize logs
   and error messages; never log payloads or credentials.
8. **Publication gate.** Only approved/candidate-aggregate outputs may reach public
   analytics; restricted and review-required rows are excluded by default.
9. **Tests.** Fail-closed, restricted-denied, unregistered-denied, no-write-on-deny,
   quarantine and publication-filter tests.

## 8. Recommended implementation sequence

| Issue | Work | Depends on |
|---|---|---|
| #14 (this document) | Audit complete; no code change to loaders | — |
| #15 | Implement the fail-closed permission gate and per-operation permissions | #14 |
| #16 | Define the connector interface around the gate | #15 |
| #17 | Audit `RASPAL_SCRAPER` separately | #15 |
| #18 | Audit the optional `raspal` package separately | #15 |
| #19 | Minimization, PII sanitization and aggregate protection | #15 |
| #20 | Lineage, sanitized logging, contract validation and quarantine | #15, #19 |
| #21 | Manual, permission-gated ingestion automation | #15-#20 |

## 9. Explicit non-decisions

- No source is approved for observed salary ingestion by this audit.
- No source is approved for public salary benchmarking.
- No raw scraped or restricted data may be republished.
- No new connection, download, scrape or bulk ingestion is authorized.
- No Docker image or public dataset may be published.
- `RASPAL_SCRAPER` and `raspal` remain unaudited and unused.

## 10. Appendix — registry/entrypoint mismatches

- Code identifiers used but absent from the registry:
  - `es_scraped_legacy` (`scripts/load_spain_2026.py`).
  - `yusufdelikkaya/datascience-salaries-2024` (`scripts/load_spain_2026.py`).
  - `ofertas_tech_spain.csv` has no explicit `source_id` mapping.
- Registry sources not referenced by first-party code:
  - `es_eures`, `us_bls_oews`, `us_greenhouse_boards`, `uk_official_labour_sources`,
    `de_official_labour_sources`, `fr_official_labour_sources`, `global_job_feeds`.
- The source registry has no `ingestion_run_id`, operation-permission or authorization
  expiry columns; those belong in the gate/lineage layer, not in the registry itself.
