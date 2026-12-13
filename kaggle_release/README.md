# DataScope — Aggregated Salary Analytics (Safe Release)

This folder is a **safe-to-publish** Kaggle package: it contains **aggregated/derived outputs only** (no raw scraped job postings).

## Contents
- nalytics/ — DuckDB analytics outputs (CSV + Markdown): median salary by role, by country, seniority premium, top roles by country, market sizing.
- eurostat/ppp_rates.csv — PPP/GDP-per-capita context derived from Eurostat data (attribution required; see Eurostat reuse policy).
- DATA_DICTIONARY.md — column-level schema, units, and null-coverage notes.
- dataset-metadata.json — Kaggle dataset metadata.
- README.md — this file.

## Methodology (summary)
- Source project: DataScope (multi-source salary analytics). Full code/methodology: https://github.com/juandelaf1/DataScope
- Pipeline regeneration: **2026-11-13** (includes currency/midpoint corrections; see repo CHANGELOG.md).
- Aggregations are produced by DuckDB SQL queries over the project's unified dataset (roles normalized to a standard taxonomy; seniority normalized).
- Salaries are annualized and expressed as USD/year in analytics tables; PPP-adjusted columns use Eurostat-derived PPP rates where mapping is available.
- Nulls in PPP/premium fields indicate unavailable mapping/baseline, not imputation.

## Why this package excludes raw unified rows
The full project combines sources with mixed terms/licensing (e.g. LinkedIn/Glassdoor/InfoJobs scraped data, Kaggle datasets, Manfred published bands, Eurostat). To avoid redistributing third-party scraped/raw records without clear rights, this release publishes **only aggregated results and Eurostat-derived context**.

## Provenance / attribution
- Eurostat: PPP/GDP data derived from Eurostat datasets (reuse with attribution per Eurostat policy; dataset license set to CC-BY-SA-4.0).
- Project & methodology: https://github.com/juandelaf1/DataScope
- Aggregations produced by the DataScope pipeline (DuckDB analytics).

## Official notebook
- Official starter notebook (author): https://www.kaggle.com/code/juandelaf/datascope-official-starter-notebook

## Data quality / trust notes
- No raw job descriptions, URLs, employer identifiers, or personal data.
- No fully-null columns; nulls are documented in DATA_DICTIONARY.md.
- For reproducibility and source-level details, use the GitHub repository and review each source's terms before redistributing raw data.
