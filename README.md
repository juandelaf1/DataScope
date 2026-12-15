# DataScope - Tech Salary & Labour Market Intelligence (Spain-first)

<p align="center">
  <img src="data_scope_banner.png" alt="DataScope Banner" width="800">
</p>

<p align="center">
  <a href="https://github.com/juandelaf1/DataScope/actions"><img src="https://img.shields.io/github/actions/workflow/status/juandelaf1/DataScope/ci.yml?branch=main&label=CI&logo=github" alt="CI"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.11-blue?logo=python" alt="Python 3.11"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License"></a>
  <a href="https://github.com/juandelaf1/DataScope"><img src="https://img.shields.io/github/stars/juandelaf1/DataScope?style=flat&logo=github" alt="GitHub stars"></a>
</p>

---

## What this project is

DataScope is a **Tech Salary & Labour Market Intelligence** project (multi-market by design, **Spain first** in delivery). It demonstrates an end-to-end analytics workflow: ingestion/normalization, feature engineering, SQL marts (DuckDB/dbt local), and dashboard/API-ready outputs, with evidence and provenance rules.

**Current implementation (validated in this repo):** Spain-focused salary and labour-market exploration, title normalization, DuckDB analytics, Streamlit dashboard, reproducible verified-claims artifacts, and CI checks.
**Planned (not yet implemented as product capabilities):** any real authorized source connector, defensible salary analytics, production API/serving, and fully rights-reviewed public benchmark releases. Implemented (no real source connected): the per-operation permission gate, a connector template that cannot bypass the gate, privacy/aggregate controls, lineage/contract/quarantine helpers, a manual dry-run ingestion scaffold, and read-only RASPAL audits.

**Current status and agent guide:** see [`docs/PROJECT_STATUS.md`](docs/PROJECT_STATUS.md) and [`AGENTS.md`](AGENTS.md). Employer intelligence, ATS, job-portal and candidate/CV features are not current product scope.

## Verified repository facts

<!-- generated:p0.1.4-v1 -->
- Public aggregate outputs (publication status: review required): role=None, country=None, market-sizing=None, Eurostat purchasing-power proxy rows=1268 (GDP-per-capita ratio proxy; not official PPP).
- Internal working datasets (not public benchmark claims): global=None rows, Spain=None rows. Rights/provenance review required.
- Test/dbt pass counts are CI/run evidence, not static product KPIs.
- Source: `docs/generated/verified_claims.md` (SHA-256 hashes included).

> Salary aggregate exports and unified working datasets were removed from the current tree
> in P0.3 pending source-rights review. The absence of a row count means the artifact is not
> present; it is not zero records. See `docs/ingestion/DATA_CONTAINMENT.md`.

---

## Current data scope (governance state)

| Source | Registry status | Current-tree data |
|--------|-----------------|-------------------|
| **Eurostat context** | `approved_for_aggregated_context`; access/collection/storage/processing/retention allowed; redistribution not granted | `data/eurostat/`, `data/ppp_rates.csv` remain. GDP-per-capita ratio proxy, **not** official PPP. |
| **LinkedIn Job Postings** (Kaggle) | Restricted | Raw and normalized CSVs removed from the current tree; denied by the permission gate. |
| **Kaggle DS Salaries** | Review required | Cache and derived unified rows removed; denied by the gate. |
| **Manfred Salary Guide** | Review required | Spain unified dataset removed; loader denied. |
| **Glassdoor ES / InfoJobs / job feeds** | Restricted or review required | No approved data; loaders denied. |
| **Public salary aggregates** | Not approved | Analytics exports and Kaggle release aggregates removed pending rights review. |

> Removing files from the current tree does **not** remove them from Git history. Do not
> claim the exposure is resolved; see `docs/ingestion/DATA_CONTAINMENT.md`.
>
> The source permission gate denies unknown and non-approved sources by default. Legacy
> loaders and exports call it before network access, processing or persistence. Historical
> currency notes apply only to artifacts that may be recreated after authorization.

---

## Pipeline Architecture (governed)

```
Registered source ─> permission gate ─> connector/loader ─> validated artifact
                         │
                         └─ denied by default for unknown, restricted or
                            review-required sources

Eurostat (approved context) ─> load_eurostat.py ─> purchasing-power proxy context
                                                  (GDP-per-capita ratio; not official PPP)
```

The previous unified-salary and analytics pipeline is intentionally disabled while the
sources remain restricted or review-required. No new source is connected by this change.

### Key scripts

| Script | Purpose |
|--------|---------|
| `scripts/load_global_salaries.py` | Builds the global unified working dataset (mixed evidence; review required) |
| `scripts/load_spain_2026.py` | Builds the Spain working dataset (multi-source; mixed evidence types) |
| `scripts/load_eurostat.py` | Eurostat context and purchasing-power proxy computation (not official PPP) |
| `scripts/normalize_titles.py` | Title normalization / role and seniority extraction |
| `scripts/pipeline/` | Modular loading, cleaning, normalization and enrichment steps |
| `scripts/quality/` | Salary contract validation, Spain profiling and publication gates |
| `scripts/governance/` | Permission gate, connector template, privacy controls, lineage/quarantine, manual ingestion runner |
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

# RASPAL/raspal were audited read-only (#17/#18, docs/ingestion/RASPAL_AUDIT.md).
# Neither is a DataScope dependency; do not add a scraping extra without a
# reviewed dependency update and documented per-source authorization.

# Check that restricted/unapproved data is absent
uv run python scripts/check_data_containment.py

# Manual ingestion dry run (registers no real connector; performs no network access)
uv run python scripts/run_ingestion.py --dry-run

# Source loaders and exports are permission-gated. They fail closed for
# restricted/review-required sources; do not bypass the gate.
# uv run python scripts/load_global_salaries.py
# uv run python scripts/run_analytics.py

# Generate verified claims
uv run python scripts/reporting/build_verified_claims.py --check

# Launch dashboard
uv run streamlit run dashboard/app.py

# Run tests
uv run python -m pytest tests/ -q
```

---

## Docker (local build only)

The Docker image uses an explicit data allowlist: only `data/eurostat/` and
`data/source_registry.csv` are copied. Restricted/unapproved CSVs and analytics derivatives
are excluded. The image also copies the data-free `scripts/governance/` package so the
dashboard guard is available. **Do not publish or redistribute the image** until data rights,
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
| **Scraping** | `raspal` is not a dependency and no scraping connection is bundled. RASPAL was audited read-only; any future scraping requires documented authorization. |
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
