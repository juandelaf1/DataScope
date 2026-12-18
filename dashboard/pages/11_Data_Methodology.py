"""Data & Methodology interface (P0.5, issue #31): provenance, eligibility, quality."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import streamlit as st

from dashboard.analytics_views import load_canonical

st.set_page_config(page_title="DataScope - Data & Methodology", layout="wide")
st.header("Data & Methodology")

st.markdown(
    "Methodology record: `docs/analytics/SALARY_ANALYTICS_METHODOLOGY.md` (P0.4 v1). "
    "Only observations passing the canonical contract with approved legal and "
    "publication status enter the analytics. Excluded rows are counted below with "
    "their reasons; nothing synthetic or unknown is presented as observed."
)

dataset, excluded, report = load_canonical()
c1, c2, c3 = st.columns(3)
c1.metric("Input rows", report["input_rows"])
c2.metric("Eligible rows", report["eligible_rows"])
c3.metric("Excluded rows", report["excluded_rows"])
st.subheader("Exclusion reasons")
st.dataframe(
    [{"reason": k, "rows": v} for k, v in sorted(report["exclusion_reason_counts"].items())],
    width="stretch",
)
st.subheader("Missing fields (input)")
st.dataframe(
    [{"field": k, "missing": v} for k, v in sorted(report["missing_field_counts"].items())],
    width="stretch",
)
st.write(f"Gross/net unknown share (eligible): {report['gross_net_unknown_share_eligible']:.0%}")
st.write(f"Country groups meeting benchmark threshold: {report['benchmark_groups_meeting_threshold']}")
