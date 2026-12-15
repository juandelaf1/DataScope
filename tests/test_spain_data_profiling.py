import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_profile_script_runs_and_outputs_json(tmp_path):
    source = tmp_path / "synthetic_spain.csv"
    source.write_text(
        "source_id,observation_type,derivation_type,data_layer,legal_status,"
        "publication_status,methodology_version,role_normalized,seniority,"
        "country,year,salary_eur,currency_code,salary_period,salary_gross_net\n"
        "synthetic_fixture,synthetic,calculated,staging,review_required,"
        "review_required,p0.2-v1,Data Engineer,Mid,ES,2026,42000,EUR,annual,gross\n"
        "synthetic_fixture,synthetic,calculated,staging,review_required,"
        "review_required,p0.2-v1,Data Analyst,Junior,ES,2026,30000,EUR,annual,gross\n",
        encoding="utf-8",
    )
    out = tmp_path / "profile.json"
    r = subprocess.run(
        [
            sys.executable,
            "scripts/quality/profile_spain_data.py",
            "--input",
            str(source),
            "--json-out",
            str(out),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert r.returncode == 0, r.stdout + r.stderr
    data = json.loads(out.read_text(encoding="utf-8"))
    assert data["rows"] > 0
    assert "missingness" in data
    assert "salary_quality" in data
    assert "evidence_quality" in data
    assert data["assessment"]["publication_eligibility"] == "not_eligible"
