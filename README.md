# DataScope - Tech Salary & Labour Market Intelligence (Spain-first)

<p align="center">
  <img src="data_scope_banner.png" alt="DataScope Banner" width="800">
</p>

<p align="center">
  <a href="https://github.com/juandelaf1/DataScope/actions"><img src="https://img.shields.io/github/actions/workflow/status/juandelaf1/DataScope/ci.yml?branch=main&label=CI&logo=github" alt="CI"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.11-blue?logo=python" alt="Python 3.11"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License"></a>
  <a href="https://www.kaggle.com/datasets/juandelaf/datascope-salary-analytics"><img src="https://img.shields.io/badge/kaggle-dataset-20BEFF?logo=kaggle" alt="Kaggle"></a>
  <a href="https://github.com/juandelaf1/DataScope"><img src="https://img.shields.io/github/stars/juandelaf1/DataScope?style=flat&logo=github" alt="GitHub stars"></a>
</p>

---

## What this project is

DataScope is a **Tech Salary & Labour Market Intelligence** project (multi-market by design, **Spain first** in delivery). It demonstrates an end-to-end analytics workflow: ingestion/normalization, feature engineering, SQL marts (DuckDB/dbt local), and dashboard/API-ready outputs, with evidence and provenance rules.

**Current implementation (validated in this repo):** Spain-focused salary and labour-market exploration, title normalization, DuckDB analytics, Streamlit dashboard, reproducible verified-claims artifacts, and CI checks.
**Planned (not yet implemented as product capabilities):** authorized multi-market connectors, governed ingestion, defensible salary analytics, production API/serving, and fully rights-reviewed public benchmark releases.

**Current status and agent guide:** see [`docs/PROJECT_STATUS.md`](docs/PROJECT_STATUS.md) and [`AGENTS.md`](AGENTS.md). Employer intelligence, ATS, job-portal and candidate/CV features are not current product scope.

## Verified repository facts

<!-- generated:p0.1.4-v1 -->
- Public aggregate outputs (publication status: review required): role=50, country=9, market-sizing=137, Eurostat purchasing-power proxy rows=1268 (GDP-per-capita ratio proxy; not official PPP).
- Internal working datasets (not public benchmark claims): global=5370 rows, Spain=2932 rows. Rights/provenance review required.
- Test/dbt pass counts are CI/run evidence, not static product KPIs.
- Source: `docs/generated/verified_claims.md` (SHA-256 hashes included).

> The internal working dataset row counts above are **not** public observed-salary samples or approved benchmark coverage. They include derived/synthetic components and require rights/provenance review before public benchmark claims.

---

## Current data scope (internal working assets; review required)

| Source | Type / evidence note | Geography | Period |
|--------|----------------------|-----------|--------|
| **LinkedIn Job Postings** (Kaggle) | Third-party dataset; raw redistribution restricted; use only under source terms | Global (US/UK centric) | 2023 |
| **Kaggle DS Salaries** | Third-party dataset; rights/terms review required | Global multi-year | 2020–2024 |
| **Manfred Salary Guide** | Published ranges; Spain loader uses sampled/synthetic values derived from ranges (not observed individual salaries) | Spain | 2026 guide |
| **Glassdoor ES** | Third-party/scraped context; rights/provenance review required; treated conservatively | Spain | 2026 |
| **InfoJobs** (scraped, normalized) | Third-party scraped source; raw redistribution restricted; aggregated/internal use only pending review | Spain (tech roles) | 2026 |
| **Eurostat context** | Official-source derived context used as **GDP-per-capita ratio purchasing-power proxy** (not official PPP) | EU + neighbours | 1960–2025 |

> The global unified dataset (`data/global/global_salaries_unified.csv`) and Spain working dataset (`data/espana/spain_salaries_2026_unified.csv`) are **internal working datasets**. They contain mixed evidence types (observed third-party, published-range-derived, synthetic, proxy/derived). Do not treat row counts as approved public benchmark coverage.
>
> **Currency note:** the unified dataset is denominated in EUR. Kaggle rows whose `salary_currency` is not EUR are dropped explicitly rather than mislabeled as EUR. Offers with only a minimum bound get no midpoint and are excluded from salary aggregates.

---

## Pipeline Architecture

```
LinkedIn ─┐
Kaggle DS ─┼─> load_global_salaries.py ─> global_salaries_unified.csv (internal working dataset)
Spain ─────┘                               │
                                           ├─> DuckDB analytics (5 SQL queries)
                                           │   ├─ 01_median_salary_by_role
                                           │   ├─ 02_median_salary_by_country
                                           │   ├─ 03_seniority_premium
Manfred 2026 ─┐                            │   ├─ 04_top_roles_by_country
Kaggle ES ────┼─> load_spain_2026.py       │   └─ 05_market_sizing
Glassdoor ES ─┘                            │
                                           └─> Streamlit dashboard / static demo

Eurostat ─────> load_eurostat.py ─> purchasing-power proxy context (GDP-per-capita ratio; not official PPP)
```

### Key scripts

| Script | Purpose |
|--------|---------|
| `scripts/load_global_salaries.py` | Builds the global unified working dataset (mixed evidence; review required) |
| `scripts/load_spain_2026.py` | Builds the Spain working dataset (multi-source; mixed evidence types) |
| `scripts/load_eurostat.py` | Eurostat context and purchasing-power proxy computation (not official PPP) |
| `scripts/normalize_titles.py` | Title normalization / role and seniority extraction |
| `scripts/pipeline/` | Modular loading, cleaning, normalization and enrichment steps |
| `scripts/quality/` | Salary contract validation, Spain profiling and publication gates |
| `scripts/migrations/` | Conservative historical evidence migration (local outputs only) |
| `scripts/reporting/build_verified_claims.py` | Generates verified-claims artifacts from committed repository inputs |

---

## Exploratory findings (internal; not public benchmark claims)

The repository contains exploratory analyses (salary distributions, role/seniority comparisons, proxy-context adjustments, missingness/bias diagnostics). These are useful for engineering and analysis demonstration, but they are **not** presented here as approved public benchmark claims because the underlying working datasets include mixed evidence types (observed third-party, published-range-derived/synthetic, and proxy/derived context) and source rights/provenance review is still required.

For defensible, reproducible facts currently supported by committed artifacts, use `docs/generated/verified_claims.md`.

---

## Interactive Dashboard

```bash
uv run streamlit run dashboard/app.py
```

Or with Docker:

```bash
docker compose up
```

Pages include global/Spain/analytics/bias views and an InfoJobs view (where data is available locally). Static portfolio demo: `docs/index.html` (no backend).

---

## Local Setup

```bash
# Clone
git clone https://github.com/juandelaf1/DataScope.git
cd DataScope

# Install with uv
uv sync

# Scraping dependencies are intentionally not declared while the RASPAL/raspal
# audit (#18) and the source permission gate (#15) are pending. Do not add an
# optional scraping extra without a reviewed dependency update.

# Run pipeline / analytics (optional — data artifacts may be pre-computed)
uv run python scripts/load_global_salaries.py
uv run python scripts/run_analytics.py

# Generate verified claims
uv run python scripts/reporting/build_verified_claims.py --check

# Launch dashboard
uv run streamlit run dashboard/app.py

# Run tests
uv run python -m pytest tests/ -q
```

---

## Docker (local build only)

The Docker image contains internal working data under `data/`, including restricted or
derived third-party records. **Do not publish or redistribute the image** until data rights,
image contents and a hosting target are reviewed and approved.

```bash
# Build and run locally
docker compose up

# Or build the image directly (no registry push)
docker build -t datascope:local .
docker run -p 8501:8501 datascope:local
```

Then open [http://localhost:8501](http://localhost:8501).

This is local packaging, not continuous delivery. No image is published by CI.

---

## Tech Stack

| Category | Tools |
|----------|-------|
| **Language** | Python 3.11 |
| **Data** | pandas, numpy, DuckDB |
| **Analytics** | DuckDB SQL, scipy |
| **Visualization** | Plotly, Streamlit, Folium (static demo) |
| **Scraping** | No scraping dependency or active restricted-source connection is bundled. Requires documented per-source authorization and the P0.3 permission gate. |
| **Context data** | Eurostat downloader (`load_eurostat.py`) for purchasing-power proxy context (not official PPP) |
| **Pipeline** | uv, modular Python scripts |
| **Quality / CI** | pytest + GitHub Actions (see CI for current status) |
| **Deployment** | Local Docker/docker-compose packaging only; no CD or image publication |
| **Dataset packaging** | Kaggle (aggregated artifacts; publication review required) |

---

## Project Structure

```
DataScope/
├── .github/workflows/                 # CI / verified-claims workflows
├── dashboard/                         # Streamlit app
├── docs/
│   ├── generated/                     # Verified claims artifacts (generated)
│   ├── methodology/                   # Data semantics / evidence rules
│   └── index.html                     # Static portfolio demo (no backend)
├── scripts/
│   ├── load_global_salaries.py        # Global working dataset builder
│   ├── load_spain_2026.py             # Spain working dataset builder
│   ├── load_eurostat.py               # Eurostat + purchasing-power proxy context
│   ├── normalize_titles.py            # Title normalization engine
│   ├── run_analytics.py               # DuckDB analytics
│   └── reporting/build_verified_claims.py
├── queries/                           # DuckDB SQL queries
├── tests/                             # pytest suite
├── data/                              # Local working data / analytics outputs
└── pyproject.toml
```

---

## Credits

### Original Team Project (Phase 1 — May 2026)

| Role | Name | GitHub |
|------|------|--------|
| Data Wrangler & Product Owner | **Juan de la Fuente** | [@juandelaf1](https://github.com/juandelaf1) |
| Statistical Analysis | **Isabela Téllez** | [@Isabela-Tellez](https://github.com/Isabela-Tellez) |
| Data Visualization & Scrum Master | **Anas Fady** | [@Anasfady](https://github.com/Anasfady) |
| Ethics & Strategy | **Vanessa García** | [@garciaguadalupevanessa-bit](https://github.com/garciaguadalupevanessa-bit) |

### Personal Extension (Phase 2–3 — 2026)

Extended by Juan de la Fuente:
- Spain multi-source salary integration (mixed evidence types; review required)
- DuckDB analytics + feature/normalization pipeline
- Eurostat purchasing-power proxy context (not official PPP)
- Reproducible verified-claims artifacts + CI
- Dockerized dashboard/demo packaging
- Repo cleanup and rebranding toward Tech Salary & Labour Market Intelligence

---

## License

MIT License — see [LICENSE](LICENSE).
