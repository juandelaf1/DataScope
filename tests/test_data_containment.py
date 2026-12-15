import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from check_data_containment import find_forbidden  # noqa: E402


def test_no_restricted_or_unapproved_datasets_in_tree():
    assert find_forbidden() == []


def test_containment_script_passes():
    result = subprocess.run(
        [sys.executable, "scripts/check_data_containment.py"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "containment check passed" in result.stdout


def test_containment_script_detects_a_reintroduced_file(tmp_path):
    (tmp_path / "data" / "analytics").mkdir(parents=True)
    (tmp_path / "data" / "analytics" / "01_median_salary_by_role.csv").write_text(
        "role,median\n", encoding="utf-8"
    )
    assert "data/analytics/01_median_salary_by_role.csv" in find_forbidden(tmp_path)
