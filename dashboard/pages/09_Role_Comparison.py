"""Role Comparison (P0.5, issue #29): role and seniority medians, suppressed small groups."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import streamlit as st

from dashboard.analytics_views import load_canonical, role_seniority_analysis

st.set_page_config(page_title="DataScope - Role Comparison", layout="wide")
st.header("Role Comparison")

dataset, excluded, report = load_canonical()
if not dataset:
    st.info("No eligible observations for role comparison yet.")
else:
    result = role_seniority_analysis(dataset)
    st.subheader("By role")
    st.dataframe(result["by_role"], width="stretch")
    st.subheader("By role and seniority (groups below the minimum size suppressed)")
    st.dataframe(result["by_role_seniority"], width="stretch")
    if result["suppressed"]:
        st.write("Suppressed groups:", ", ".join(f"{r}/{s}" for r, s in result["suppressed"]))
