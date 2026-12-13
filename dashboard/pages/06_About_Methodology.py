import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import datetime, timezone

st.set_page_config(page_title='DataScope - About', page_icon='📋', layout='wide')
# apply shared style
try:
    from dashboard.style import apply_custom_css
    apply_custom_css()
except Exception:
    pass

BASE = Path(__file__).resolve().parents[2]
DATA = BASE / 'data'

st.markdown('<div class=\"section-header\">📋 About / Methodology / Freshness</div>', unsafe_allow_html=True)
st.markdown('**DataScope** is a portfolio project showing Analytics Engineering + Data Analytics end-to-end: ingestion/ETL, modeling (DuckDB + dbt), data quality, and a public-facing dashboard/module for salary market intelligence.')

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown('### What this demonstrates')
    st.markdown('- ETL & reproducible pipelines\n- SQL analytics (DuckDB) + dbt marts/tests\n- Data contracts & governance gates\n- Dashboard/front for decision-making\n- B2B-ready read-only module (API/export)')
with col2:
    st.markdown('### Pipeline (E2E)')
    st.markdown('1. Ingest sources (APIs/files/scrapers)\n2. Normalize/clean (roles, seniority, currency)\n3. Curate unified datasets\n4. Build marts (SQL/dbt)\n5. Serve via dashboard + API v1')
with col3:
    st.markdown('### Links')
    st.markdown('- Repo: https://github.com/juandelaf1/DataScope\n- Kaggle dataset: https://www.kaggle.com/datasets/juandelaf/datascope-salary-analytics\n- Official notebook: https://www.kaggle.com/code/juandelaf/datascope-official-starter-notebook')

st.markdown('<div class=\"section-header\">🕒 Data freshness (local artifacts)</div>', unsafe_allow_html=True)
files = [
    DATA/'global/global_salaries_unified.csv',
    DATA/'espana/spain_salaries_2026_unified.csv',
    DATA/'analytics/01_median_salary_by_role.csv',
    DATA/'analytics/05_market_sizing.csv',
    DATA/'eurostat/ppp_rates.csv',
    BASE/'kaggle_release/README.md',
]
rows=[]
for p in files:
    if p.exists():
        mtime=datetime.fromtimestamp(p.stat().st_mtime, tz=timezone.utc)
        rows.append({'artifact': str(p.relative_to(BASE)).replace('\\\\','/'), 'last_modified_utc': mtime.strftime('%Y-%m-%d %H:%M:%S UTC'), 'size_kb': round(p.stat().st_size/1024,1)})
    else:
        rows.append({'artifact': str(p.relative_to(BASE)).replace('\\\\','/'), 'last_modified_utc': 'missing', 'size_kb': None})
st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

st.markdown('<div class=\"section-header\">🧱 Serving module (adaptable)</div>', unsafe_allow_html=True)
st.code('uv run --with fastapi --with uvicorn python -m uvicorn api.main:app --reload', language='powershell')
st.markdown('Read-only API v1: /health, /v1/metadata, /v1/salary-benchmark, /v1/roles, /v1/countries, /v1/market-sizing. Contract: contracts/salary_benchmark_v1.json. Governance: DATA_NOTICE.md + scripts/guard_skillmatch_import.py.')

st.markdown('<div class=\"section-header\">✅ Data governance</div>', unsafe_allow_html=True)
st.info('Public demo uses aggregated/curated outputs. Raw scraped third-party job postings are excluded from the public Kaggle release. Quarantined data is not approved for Skillmatch/RAG/LLM use.')
