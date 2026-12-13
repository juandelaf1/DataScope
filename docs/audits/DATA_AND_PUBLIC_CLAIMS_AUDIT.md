# Data & Public Claims Audit

Date: 2026-12-13

## A) Public claims vs evidence

| Claim/location | Observed evidence | Status | Action |
|---|---|---|---|
| Tests “90/96/79” across docs/README/changelog | `uv run python -m pytest tests/ -q` => **96 passed** (2026-12-13) | Partially inconsistent across docs | Standardize to verified command/result; update stale docs |
| dbt “requires audit / isolated model” (kickstart) | dbt project exists with staging+6 marts+tests; `dbt build` => **28 PASS** after fixing one model | Outdated claim | Update docs to reflect current verified state |
| API/FastAPI module | `api/main.py` exists and compiles (prior smoke) | Exists, not fully integrated | Mark as implemented (v1 demo), add CI/contract tests |
| Quarantine guard | `scripts/guard_skillmatch_import.py` exists; quarantine folder exists | Exists | Keep; integrate into workflow |
| “5,370 records / 15 roles” (old README/metadata variants) vs “5,479 / 28 roles” | Current local curated files and Kaggle release metadata show 5,479/3,041/50 countries; role count varies by dataset/view | Inconsistent | Publish one reproducible source-of-truth metric set |
| PPP | `load_eurostat.py` computes GDP-per-capita derived proxy; naming can be misread as official PPP | Risky wording | Rename/label clearly as proxy unless official PPP source used |
| Manfred/Glassdoor Spain values | `load_spain_2026.py` generates synthetic samples / random ranges (per code/comments/history) | Must be labeled synthetic/derived | Never present as observed individual salaries |
| Public Kaggle release safety | `kaggle_release/` contains aggregated analytics + Eurostat-derived ppp_rates; no raw scraped job postings | Good | Keep as public-safe package |

## B) Data inventory (by sensitivity/use)

### Safe to publish (aggregated/derived, with attribution)
- `kaggle_release/analytics/*.csv|.md`
- `kaggle_release/eurostat/ppp_rates.csv` (Eurostat-derived; attribution)
- `kaggle_release/DATA_DICTIONARY.md`, `kaggle_release/README.md`

### Curated internal (verify provenance before external publish)
- `data/global/global_salaries_unified.csv`
- `data/espana/spain_salaries_2026_unified.csv`
- `data/analytics/*.csv|.md` (includes 06 feature mart)
- `data/eurostat/ppp_rates.csv`

### Quarantine / restricted / review required
- `data/quarantine/job_offers/*` (explicitly not approved)
- `data/ats/*`, `data/remoteok/*`, `data/remotive/*`, `data/working_nomads/*`, `data/jobicy/*`, `data/himalayas/*`, `data/wwr/*`, `data/eures/*`, `data/ecyl/*`, `data/andalucia/*`, `data/integrated/*`
- Raw/scraped/third-party: LinkedIn, InfoJobs scraped CSVs, Glassdoor-derived/synthetic components

## C) Source registry vs actual
`data/source_registry.csv` is a starter (created in-session) and does **not** yet cover all sources present in data/scripts. Needs audit per source: license/ToS/robots/retention/PII/allowed outputs.

## D) Required claim rules (going forward)
- Every public metric must have a command or artifact path.
- Label each dataset field as observed / derived / synthetic / proxy.
- Do not call GDP-per-capita proxy “official PPP”.
- Do not publish raw third-party scraped records.
- Separate Spain-first validated metrics from future market-expansion targets.
