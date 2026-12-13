# Sprint 0 — Repository Audit (In-place Product Evolution)

Date: 2026-12-13  
Repo: `C:\Users\JUAN\Desktop\Proyectos\DataScope` (`juandelaf1/DataScope`, branch `main`)  
Scope: audit only + doc alignment. No destructive cleanup. No new product features.

## 1) What was inspected (real)
- Repo structure/file inventory (245 files excluding `.git/.venv/__pycache__`; full inventory: `docs/audits/FILE_INVENTORY.csv`).
- Key docs: `README.md`, `ROADMAP.md`, `CHANGELOG.md`, `DATA_NOTICE.md`, `docs/kickstart/*`, `docs/market-expansion-plan.md`, `data/source_registry.csv`.
- Code: `scripts/`, `scripts/pipeline/`, `dbt/`, `api/`, `dashboard/`, `tests/`, `queries/`, `.github/workflows/ci.yml`, `run_all.ps1`, `pyproject.toml`, `Dockerfile`, `docker-compose.yml`.
- Data artifacts: `data/global/global_salaries_unified.csv`, `data/espana/spain_salaries_2026_unified.csv`, `data/analytics/*`, `data/eurostat/*`, `kaggle_release/*`, quarantine/staged data folders.
- Remote state: `origin`/`anasfady` point to Pearsons_Four (fork origin); `datascope` remote points to `juandelaf1/DataScope`. GitHub repo is public and marked as fork (known).

## 2) Commands executed (real results)
| Command | Result |
|---|---|
| `uv run python -m pytest tests/ -q` | **96 passed** (7.27s) |
| `uv run --with dbt-duckdb dbt build --project-dir dbt --profiles-dir dbt` | **FAIL (1 error, 27 passed)** on first run: `mart_features_salary_intelligence.sql` had window-inside-aggregate. Fixed model; rerun => **PASS=28 WARN=0 ERROR=0** (6 table models, 21 data tests, 1 view). |
| File inventory generation (Python script) | Wrote `docs/audits/FILE_INVENTORY.csv` (18,123 rows incl. data files). |

Not executed: full pipeline rebuild (`run_all.ps1` / scrapers), Docker image build, live Kaggle/Pages checks beyond prior session actions, API runtime integration tests beyond smoke compile in prior session.

## 3) What exists (verified)
- **Pipeline/scripts**: loaders (`load_global_salaries.py`, `load_spain_2026.py`, `load_eurostat.py`), normalization (`normalize_titles.py`), analytics (`run_analytics.py`), ingestion scripts, quarantine guard (`scripts/guard_skillmatch_import.py`), robots check (`scripts/robots_check.py`).
- **dbt**: project present (`dbt/dbt_project.yml`, `profiles.yml`, staging `stg_salaries`, 6 marts, schema tests). Builds successfully after fix.
- **API**: `api/main.py` FastAPI v1 read-only module exists (health/metadata/roles/countries/market-sizing/salary-benchmark) + `api/README.md`, `contracts/salary_benchmark_v1.json`, `docs/module-interface.md`. (Created during this session; not yet CI-integrated.)
- **Dashboard**: Streamlit app + pages; static GitHub Pages demo in `docs/index.html` + `docs/map.html`.
- **Data outputs**: global unified CSV, Spain unified CSV, analytics CSV/MD (01-06), Eurostat PPP rates, Kaggle release package.
- **Governance artifacts**: `DATA_NOTICE.md`, `data/quarantine/job_offers/*`, `data/source_registry.csv`, `docs/market-expansion-plan.md`, `docs/kickstart/*`.

## 4) Contradictions / issues found
1. **Kickstart docs contradictory with decision**: `docs/kickstart/README_START_HERE.md` says package not incorporated; `docs/kickstart/PROMPT_MAESTRO_DATASCOPE.md` / `docs/kickstart/docs/05_REPOSITORY_INDEPENDENCE.md` recommend new repo. Real decision: in-place evolution on `juandelaf1/DataScope`.
2. **Public claims inconsistent**: README/metadata have mixed figures across time (5,370 vs 5,479; 15 vs 28 roles; 79 vs 96 tests). Must be reconciled with reproducible evidence.
3. **Data provenance risk**: Spain loader generates synthetic Manfred samples and random Glassdoor values; README states this partly, but public claims must label synthetic/derived clearly. PPP in `load_eurostat.py` is GDP-per-capita derived proxy (not official PPP factor).
4. **Taxonomy**: `normalize_titles.py` maps Analytics Engineer to Data Analyst (needs product decision; can mislead role intelligence).
5. **Two pipeline systems**: modern loaders (`load_global_salaries.py`/`run_analytics.py`) vs legacy `scripts/pipeline/*` (different schema). `run_all.ps1` uses modern path; legacy is confusing.
6. **dbt**: existed as minimal layer; now builds, but `mart_features_salary_intelligence.sql` had a SQL bug (fixed). dbt not in CI.
7. **API/quarantine guard**: exist but not integrated into CI/pyproject extras; claims in plan must distinguish “exists” vs “production-integrated”.
8. **Data rights**: raw/scraped/third-party files present in repo (LinkedIn/InfoJobs/ATS feeds etc.). Public Kaggle release is aggregated-only (good), but repo data publication needs continued quarantine discipline.
9. **WIP workspace**: many modified/untracked files (dashboard, data, scripts, api, dbt, etc.) from ongoing work; not all committed.

## 5) Classification summary (high level)
- **KEEP**: `tests/`, `kaggle_release/`, `contracts/`, core loaders/normalize/analytics scripts, docs added.
- **FIX**: `README.md`, `pyproject.toml`, `run_all.ps1`, `dashboard/*` (encoding/consistency), `dbt/*` (CI/integration), `api/*` (CI/contract tests), `.github/workflows/ci.yml`, legacy `scripts/pipeline/*`.
- **REFERENCE**: `notebooks/`, `docs/kickstart/` (after alignment note), historical academic traces.
- **QUARANTINE**: `data/quarantine/*`, staged ingests (`data/ats`, `data/remotive`, `data/wwr`, etc.), raw third-party/scraped sources.
- **RETIRE (candidate, later)**: duplicated root data copies / obsolete scripts after confirmation.

See `docs/audits/FILE_INVENTORY.csv` for per-file classification.

## 6) Risks
- **Legal/licensing**: third-party raw data redistribution/ToS.
- **Credibility**: metric claims drifting from evidence.
- **Data semantics**: synthetic/derived treated as observed; PPP proxy naming.
- **Architecture drift**: two pipelines, uncommitted WIP, incomplete CI.
- **Product boundary**: job-ingestion expansion can distract from salary intelligence core.

## 7) Recommended next step (P0)
1. Align contradictory docs (done partially in this sprint): in-place evolution + Spain-first + evidence-based claims.
2. Make a single “verified claims” block in README (only metrics reproducible by command).
3. Add CI jobs: pytest (existing), dbt build, API import/contract smoke, release-package validation.
4. Decide taxonomy for Analytics Engineer and document it (ADR).
5. Label synthetic/derived data explicitly in datasets/docs.
