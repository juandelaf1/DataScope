FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml .
COPY README.md .
RUN pip install --no-cache-dir .

COPY dashboard/ dashboard/
# Governance code is small, data-free and needed by the dashboard guard.
COPY scripts/governance/ scripts/governance/
# Data inclusion is an explicit allowlist. Only data whose source-registry
# status is approved for reuse is copied into the image:
# - data/eurostat/ (eu_eurostat: approved_for_aggregated_context)
# - data/source_registry.csv (governance metadata, no salary observations)
# Restricted or unapproved data is NEVER copied: LinkedIn Kaggle CSVs
# (global_kaggle_linkedin_jobs, restricted), Kaggle DS salaries
# (global_kaggle_ds_salaries, review_required), the unified global/Spain
# datasets derived from them, and the analytics aggregates derived from the
# unified datasets. Dashboard pages that need excluded data report no data
# instead of failing the build. Publication is manual/tag-triggered only via
# .github/workflows/docker-publish.yml (owner-authorized 2026-12-18 after the
# rights review in docs/ingestion/LEGAL_REVIEW.md); the CI smoke build never pushes.
COPY data/eurostat/ data/eurostat/
COPY data/source_registry.csv data/source_registry.csv

EXPOSE 8501

CMD ["streamlit", "run", "dashboard/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
