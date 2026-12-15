import sys
from pathlib import Path

import pandas as pd
import streamlit as st

BASE = Path(__file__).resolve().parent.parent
DATA_DIR = BASE / 'data'
sys.path.insert(0, str(BASE / 'scripts'))

from governance.legacy import require_read  # noqa: E402
from governance.permissions import PermissionDenied  # noqa: E402


def _read_guarded(path: Path) -> pd.DataFrame:
    """Read only data explicitly authorized by the source registry."""
    if not path.exists():
        return pd.DataFrame()
    try:
        require_read(path)
    except PermissionDenied:
        return pd.DataFrame()
    return pd.read_csv(path)


@st.cache_data
def load_global():
    df = _read_guarded(DATA_DIR / 'global' / 'global_salaries_unified.csv')
    if not df.empty:
        df['salary_usd'] = pd.to_numeric(df['salary_usd'], errors='coerce')
    return df


@st.cache_data
def load_spain():
    df = _read_guarded(DATA_DIR / 'espana' / 'spain_salaries_2026_unified.csv')
    if not df.empty:
        df['salary_eur'] = pd.to_numeric(df['salary_eur'], errors='coerce')
    return df


@st.cache_data
def load_linkedin():
    df = _read_guarded(DATA_DIR / 'linkedin_data_normalized.csv')
    if not df.empty:
        df['normalized_salary'] = pd.to_numeric(df['normalized_salary'], errors='coerce')
    return df


@st.cache_data
def load_ppp():
    return _read_guarded(DATA_DIR / 'eurostat' / 'ppp_rates.csv')


@st.cache_data
def load_analytics(name):
    return _read_guarded(DATA_DIR / 'analytics' / name)


def get_global_filters(df):
    roles = sorted(df['role_normalized'].dropna().unique())
    seniorities = sorted(df['seniority'].dropna().unique())
    countries = sorted(df['country_name'].dropna().unique())
    return roles, seniorities, countries


def filter_global_df(df, roles, seniorities, countries, salary_range):
    mask = pd.Series(True, index=df.index)
    if roles:
        mask &= df['role_normalized'].isin(roles)
    if seniorities:
        mask &= df['seniority'].isin(seniorities)
    if countries:
        mask &= df['country_name'].isin(countries)
    if salary_range:
        mask &= df['salary_usd'].between(salary_range[0], salary_range[1])
    return df[mask].copy()
