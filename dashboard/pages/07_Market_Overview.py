"""Market Overview (P0.5, issue #27): eligible-evidence summary only."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import streamlit as st

from dashboard.analytics_views import group_metrics, load_canonical

st.set_page_config(page_title="DataScope - Market Overview", layout="wide")
st.header("Market Overview")

dataset, excluded, report = load_canonical()
if not dataset:
    st.info(
        "No eligible analytical dataset is available. Analytics appear only when "
        "approved observations pass the P0.4 eligibility rules "
        "(docs/analytics/SALARY_ANALYTICS_METHODOLOGY.md)."
    )
else:
    c1, c2, c3 = st.columns(3)
    c1.metric("Eligible observations", report["eligible_rows"])
    c2.metric("Excluded observations", report["excluded_rows"])
    c3.metric("Eligibility rate", f"{report['eligibility_rate']:.0%}")
    st.subheader("Median annualized salary by role")
    st.dataframe(group_metrics(dataset, ("role_normalized", "country_code")), width="stretch")
