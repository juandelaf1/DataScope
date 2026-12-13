import json
import subprocess
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from migrations.migrate_historical_salary_evidence import migrate


def run(*args):
    return subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, check=False)


def test_migrate_preserves_rows_and_original_values():
    df = pd.DataFrame({
        "source": ["Manfred 2026", "Kaggle DS 2024", "Glassdoor ES"],
        "job_title": ["Data Engineer", "Data Scientist", "Data Analyst"],
        "salary_eur": [50000, 60000, 35000],
        "year": [2026, 2024, 2026],
    })
    out, report = migrate(df, input_name="sample.csv")
    assert len(out) == len(df)
    assert out["salary_eur"].tolist() == df["salary_eur"].tolist()
    assert out["source"].tolist() == df["source"].tolist()
    assert report["output_rows"] == 3
    assert set(["source_id", "observation_type", "derivation_type", "legal_status", "publication_status"]).issubset(out.columns)


def test_migration_is_idempotent_for_added_columns():
    df = pd.DataFrame({"source": ["Manfred 2026"], "job_title": ["X"], "salary_eur": [1], "year": [2026]})
    out1, _ = migrate(df, input_name="s.csv")
    out2, _ = migrate(out1, input_name="s.csv")
    assert out1.equals(out2)
    assert list(out1.columns).count("observation_type") == 1


def test_unknown_provenance_fails_closed():
    df = pd.DataFrame({"source": ["Unknown Source"], "job_title": ["X"], "salary_eur": [1]})
    try:
        migrate(df, input_name="s.csv")
        assert False, "expected failure"
    except ValueError as e:
        assert "Unknown source mapping" in str(e)


def test_synthetic_and_restricted_cannot_be_approved():
    df = pd.DataFrame({
        "source": ["Manfred 2026", "Glassdoor ES"],
        "job_title": ["A", "B"],
        "salary_eur": [100, 200],
    })
    out, _ = migrate(df, input_name="s.csv")
    assert (out["observation_type"] == "synthetic").all()
    assert (out["publication_status"] != "approved").all()
    assert (out["legal_status"] != "approved").all()


def test_dry_run_cli_does_not_write_output(tmp_path):
    inp = tmp_path / "in.csv"
    pd.DataFrame({"source": ["Manfred 2026"], "job_title": ["A"], "salary_eur": [100]}).to_csv(inp, index=False)
    out = ROOT / ".local" / "test_migrated.csv"
    if out.exists():
        out.unlink()
    r = run("scripts/migrations/migrate_historical_salary_evidence.py", "--input", str(inp), "--output", str(out), "--dry-run")
    assert r.returncode == 0, r.stdout + r.stderr
    payload = json.loads(r.stdout)
    assert payload["dry_run"] is True
    assert not out.exists()


def test_migration_refuses_output_under_data(tmp_path):
    inp = tmp_path / "in.csv"
    pd.DataFrame({"source": ["Manfred 2026"], "job_title": ["A"], "salary_eur": [100]}).to_csv(inp, index=False)
    r = run("scripts/migrations/migrate_historical_salary_evidence.py", "--input", str(inp), "--output", "data/espana/migrated.csv")
    assert r.returncode != 0
    assert "Refusing to write migrated output under data/" in (r.stdout + r.stderr)
