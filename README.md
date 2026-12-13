# 📡 DataScope — Multi-Source Salary Analytics

<p align="center">
  <img src="data_scope_banner.png" alt="DataScope Banner" width="800">
</p>

<p align="center">
  <a href="https://github.com/juandelaf1/DataScope/actions"><img src="https://img.shields.io/github/actions/workflow/status/juandelaf1/DataScope/ci.yml?branch=main&label=CI&logo=github" alt="CI"></a>
  <a href="https://hub.docker.com/r/juandelaf/datascope"><img src="https://img.shields.io/docker/v/juandelaf/datascope?label=Docker&logo=docker" alt="Docker"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.11-blue?logo=python" alt="Python 3.11"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License"></a>
  <a href="https://www.kaggle.com/datasets/juandelaf/datascope-salary-analytics"><img src="https://img.shields.io/badge/kaggle-dataset-20BEFF?logo=kaggle" alt="Kaggle"></a>
  <a href="https://github.com/juandelaf1/DataScope"><img src="https://img.shields.io/github/stars/juandelaf1/DataScope?style=flat&logo=github" alt="GitHub stars"></a>
</p>

---

## Executive Summary

| KPI | Value |
|-----|-------|
| **Unified records** | **5,479** (LinkedIn + Kaggle DS + Spain multi-source) |
| **Countries** | **50** with purchasing-power proxy-adjusted salary comparisons (GDP-per-capita ratio proxy; not official PPP) |
| **Spain median salary** | **€39,600/yr** — proxy-adjusted **$50,051 USD** (purchasing-power proxy) |
| **Best-paid role (Spain)** | **Data Architect** — median **€61,100** (n=150) |
| **Data Scientist (Spain)** | Senior median **€56,950** (n=114) |
| **Global experience → salary** | **r = 0.49** (moderate-strong, p < 0.00001) |
| **Title normalization** | **1,037 → 16 roles**, 99.8% coverage |
| **Eurostat PPP countries** | **47** (1960-2025 population + GDP) |
| **Test coverage** | **90 tests** (70 title normalization + pipeline + ingestion quality + CI) |
| **Dashboard** | Streamlit + Plotly interactive |

## Verified repository facts

Generated from repository artifacts (no manual KPI edits): see `docs/generated/verified_claims.md` and `docs/generated/verified_claims.json`.

- Public aggregate outputs (safe release): role median rows, country rows, market sizing rows, Eurostat purchasing-power proxy context rows (GDP-per-capita ratio proxy; not official PPP).
- Internal working datasets exist locally but require rights/provenance review before public benchmark claims.
- Test/dbt results are CI/run evidence, not static product KPIs.

---

## Dataset Composition

| Source | Records | Geography | Year |
|--------|---------|-----------|------|
| **LinkedIn Job Postings** (Kaggle) | 1,831 | Global (US/UK centric) | 2023 |
| **Kaggle DS Salaries** | 607 | Global multi-year | 2020–2024 |
| **Manfred 2026 Salary Guide** | 2,700 | Spain (triangular sampling from published bands) | 2026 |
| **Kaggle DS 2024 Spain** | 120 | Spain (EUR-denominated only) | 2024 |
| **Glassdoor ES** | 105 | Spain (benchmark ranges) | 2026 |
| **InfoJobs** (scraped, normalized) | 414 offers / 188 with salary / 116 integrated | Spain (tech roles) | 2026 |
| **Eurostat PPP** | 1,268 rows × 47 countries | EU + neighbours | 1960–2025 |

> The **global unified dataset** (`data/global/global_salaries_unified.csv`) merges LinkedIn + Kaggle DS into a single schema (5,479 records). The **Spain 2026 dataset** (`data/espana/spain_salaries_2026_unified.csv`) combines Manfred, Glassdoor ES, Kaggle ES, and InfoJobs (salary+role records) with title normalization (3,041 records).
>
> **Currency note:** the unified dataset is denominated in EUR. Kaggle rows whose `salary_currency` is not EUR (7 of 127 ES rows, e.g. Research Scientist at $253,750) are dropped explicitly rather than mislabelled as EUR. InfoJobs offers with only a minimum bound get no midpoint, so they are excluded from salary aggregates instead of biasing the median downwards.

---

## Pipeline Architecture

```
LinkedIn ─┐
Kaggle DS ─┤ → load_global_salaries.py → global_salaries_unified.csv
Spain ─────┘                              │
                                          ├──→ DuckDB analytics (5 SQL queries)
                                          │     ├── 01_median_salary_by_role
                                          │     ├── 02_median_salary_by_country
                                          │     ├── 03_seniority_premium
Manfred 2026 ─┐                            │     ├── 04_top_roles_by_country
Kaggle ES ────┤ → load_spain_2026.py       │     └── 05_market_sizing
Glassdoor ES ─┘                             │
                                          └──→ Streamlit dashboard
Eurostat ──────→ load_eurostat.py → ppp_rates.csv → PPP-adjusted analysis
```

### Key scripts

| Script | Purpose |
|--------|---------|
| `scripts/load_global_salaries.py` | Unified global dataset builder (LinkedIn + Kaggle + Spain) |
| `scripts/scrape_infojobs.py` | InfoJobs scraper (RASPAL) — 414 offers, 188 with salary; needs `uv sync --extra scraping` |
| `scripts/salary_utils.py` | Pure salary helpers (period annualisation, range midpoint) |
| `scripts/load_eurostat.py` | Eurostat TSV downloader + PPP rate computation |
| `scripts/normalize_titles.py` | Title normalization (1,037 → 16 roles, seniority extraction, threshold grouping) |
| `scripts/integrate_infojobs.py` | InfoJobs data normalization + PPP adjustment |
| `dashboard/app.py` | Streamlit interactive dashboard |

---

## Key Findings

### Spain Market (2026)
- **Best-paid role:** Data Architect — median **€61,100** (n=150); NLP Engineer tops the list but has only n=2
- **Data Scientist:** Senior median **€56,950** (n=114)
- **Spain median salary:** €39,600/yr raw → **$50,051 USD PPP-adjusted** (Eurostat Spain 2025 PPP rate 0.7912)
- **Manfred 2026** dominates the Spain dataset (88.8%) but is also the most current and Spain-specific

### Global Patterns
- **Experience → Salary:** r = **0.49** — dominant factor across all roles
- **Remote premium:** −1.2% (p = 0.46) — no significant effect for data roles
- **Views → Applies:** r = **0.91** — visibility drives applications
- **Salary MNAR:** 70.87% missing; juniors disproportionately affected (47.33% hide vs 23.86% seniors)

### Methodological Correction
Initial analysis used all LinkedIn professions (~75K salaries). **Corrected metrics** isolate **Data Roles only** (1,831 records):

| Metric | All Professions | Data Roles Only |
|--------|----------------|-----------------|
| Remote premium | +45.1% | **−1.2%** (p=0.46) |
| Views → Applies | r = 0.62 | **r = 0.91** |
| Experience → Salary | r = 0.43 | **r = 0.49** |

---

## Interactive Dashboard

```bash
uv run streamlit run dashboard/app.py
```

Or with Docker:

```bash
docker compose up
```

Pages: Global → Spain → Analytics → Bias → **InfoJobs** (plus a main overview).

---

## Local Setup

```bash
# Clone
git clone https://github.com/juandelaf1/DataScope.git
cd DataScope

# Install with uv
uv sync

# Optional: only needed to (re)run the InfoJobs scraper (pulls Playwright/patchright)
uv sync --extra scraping

# Run the full pipeline (optional — data is pre-computed)
uv run python scripts/load_global_salaries.py
uv run python scripts/run_analytics.py

# Launch dashboard
uv run streamlit run dashboard/app.py

# Run tests
uv run pytest tests/ -v
```

---

## Docker Deployment

```bash
# Build and run
docker compose up

# Or pull from DockerHub
docker pull juandelaf1/datascope
docker run -p 8501:8501 juandelaf1/datascope
```

Then open [http://localhost:8501](http://localhost:8501).

---

## Tech Stack

| Category | Tools |
|----------|-------|
| **Language** | Python 3.11 |
| **Data** | pandas, numpy, DuckDB |
| **Analytics** | DuckDB SQL, scipy |
| **Visualization** | Plotly, Streamlit |
| **Scraping** | scrapling (Chrome TLS impersonation) |
| **Eurostat** | Custom TSV downloader (`load_eurostat.py`) |
| **Pipeline** | uv, modular Python scripts |
| **CI/CD** | GitHub Actions (90 tests) |
| **Deployment** | Docker, docker-compose |
| **Dataset** | Kaggle (global + Spain) |

---

## Project Structure

```
DataScope/
├── .github/workflows/ci.yml           # CI pipeline (90 tests)
├── dashboard/app.py                    # Streamlit interactive dashboard
├── Dockerfile + docker-compose.yml     # Containerized deployment
├── notebooks/
│   ├── datascope_eda_linkedin.ipynb
│   ├── datascope_eda_enhanced.ipynb
│   ├── datascope_bias_analysis.ipynb
│   └── datascope_audit.ipynb
├── scripts/
│   ├── load_global_salaries.py         # Global dataset builder
│   ├── load_spain_2026.py              # Spain multi-source loader
│   ├── load_eurostat.py                # Eurostat + PPP rates
│   ├── normalize_titles.py             # Title normalization engine
│   ├── run_analytics.py                # DuckDB analytics
│   ├── pipeline/                       # Modular pipeline modules
│   └── generate_*.py                   # Visualization generators
├── queries/                            # 5 DuckDB SQL queries
├── tests/                              # 90 unit tests
├── data/
│   ├── global/global_salaries_unified.csv    # 5,479 records, 50 countries
│   ├── espana/spain_salaries_2026_unified.csv # 3,041 Spain records
│   └── eurostat/ppp_rates.csv                # 1,268 rows, 47 countries
├── slides/datascope_presentacion.pptx
├── ROADMAP.md
├── CHANGELOG.md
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

### Personal Extension (Phase 2–3 — June 2026)

Extended fork by Juan de la Fuente:
- Spain multi-source salary integration (Manfred 2026, Glassdoor ES, Kaggle ES)
- DuckDB analytics engine (5 SQL queries)
- Title normalization (1,037 → 15 roles, 99.8% coverage)
- Eurostat PPP loader (47 countries)
- Unit tests + CI/CD (90 tests)
- Docker deployment
- Full repo cleanup + rebranding

---

## License

MIT License — see [LICENSE](LICENSE).
