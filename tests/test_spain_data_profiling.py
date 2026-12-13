import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_profile_script_runs_and_outputs_json(tmp_path):
    out = tmp_path / "profile.json"
    r = subprocess.run(
        [sys.executable, "scripts/quality/profile_spain_data.py", "--json-out", str(out)],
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
