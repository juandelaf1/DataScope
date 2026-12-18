"""Geographic Intelligence (P0.5, issue #30): country comparison only when evidence permits."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import streamlit as st

from dashboard.analytics_views import geographic_comparison, load_canonical

st.set_page_config(page_title="DataScope - Geographic Intelligence", layout="wide")
st.header("Geographic Intelligence")

dataset, excluded, report = load_canonical()
if not dataset:
    st.info("No eligible observations for geographic comparison yet.")
else:
    published, suppressed = geographic_comparison(dataset)
    if published:
        st.dataframe(published, width="stretch")
    else:
        st.info("No country group meets the minimum evidence threshold yet.")
    if suppressed:
        st.write(
            "Suppressed (insufficient evidence): "
            + ", ".join(r["country_code"] for r in suppressed)
        )
