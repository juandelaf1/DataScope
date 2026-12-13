import json
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent.parent
RELEASE = BASE / "kaggle_release"

SENSITIVE_COLS = {
    "url", "job_url", "link", "description", "company", "company_name",
    "employer", "email", "phone", "address", "name", "first_name", "last_name",
    "user_id", "profile_url",
}


def test_release_folder_exists():
    assert RELEASE.exists()


def test_metadata_valid():
    meta = json.loads((RELEASE / "dataset-metadata.json").read_text(encoding="utf-8"))
    assert meta["id"] == "juandelaf/datascope-salary-analytics"
    assert "/" in meta["id"]
    assert meta["title"]
    assert isinstance(meta["licenses"], list) and meta["licenses"]
    assert isinstance(meta["licenses"][0], dict)
    assert meta["licenses"][0].get("name")


def test_required_docs_exist():
    assert (RELEASE / "README.md").exists()
    assert (RELEASE / "DATA_DICTIONARY.md").exists()


def test_no_bom_in_text_files():
    for p in [RELEASE / "dataset-metadata.json", RELEASE / "README.md", RELEASE / "DATA_DICTIONARY.md"]:
        assert not p.read_bytes().startswith(b"\xef\xbb\xbf"), f"BOM found in {p.name}"


def test_csvs_are_valid_and_safe():
    csvs = sorted(RELEASE.rglob("*.csv"))
    assert csvs, "no CSV files found"
    for p in csvs:
        df = pd.read_csv(p)
        assert not df.empty, f"empty CSV: {p}"
        assert not df.columns.duplicated().any(), f"duplicate columns: {p}"
        # no fully-null columns
        full_null = [c for c in df.columns if df[c].isna().all()]
        assert not full_null, f"fully-null columns in {p}: {full_null}"
        # no sensitive/raw scraped columns
        found = SENSITIVE_COLS.intersection({c.lower() for c in df.columns})
        assert not found, f"sensitive columns in {p}: {found}"


def test_release_has_no_raw_unified_files():
    names = {p.name for p in RELEASE.rglob("*") if p.is_file()}
    forbidden = {
        "global_salaries_unified.csv",
        "spain_salaries_2026_unified.csv",
        "linkedin_data_normalized.csv",
        "linkedin_data_roles_procesed.csv",
    }
    assert not (names & forbidden), f"raw files present: {names & forbidden}"
