"""Salary Explorer (P0.5, issue #28): filter the eligible canonical dataset."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import streamlit as st

from dashboard.analytics_views import load_canonical

st.set_page_config(page_title="DataScope - Salary Explorer", layout="wide")
st.header("Salary Explorer")

dataset, excluded, report = load_canonical()
if not dataset:
    st.info("No eligible observations to explore yet (see methodology page).")
else:
    roles = sorted({r.get("role_normalized") or "unknown" for r in dataset})
    countries = sorted({r.get("country_code") or "unknown" for r in dataset})
    role = st.selectbox("Role", ["all"] + roles)
    country = st.selectbox("Country", ["all"] + countries)
    rows = [
        r for r in dataset
        if (role == "all" or r.get("role_normalized") == role)
        and (country == "all" or r.get("country_code") == country)
    ]
    st.write(f"{len(rows)} eligible observations")
    st.dataframe(
        [
            {
                "role": r.get("role_normalized"),
                "seniority": r.get("seniority"),
                "country": r.get("country_code"),
                "analytical_value": r.get("analytical_value"),
                "value_basis": r.get("value_basis"),
                "gross_net": r.get("salary_gross_net"),
            }
            for r in rows
        ],
        width="stretch",
    )
