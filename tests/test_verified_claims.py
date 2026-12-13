from pathlib import Path
import json, subprocess, sys

ROOT = Path(__file__).resolve().parents[1]


def test_verified_claims_generator_check_passes():
    # generator was run and outputs committed; --check should pass
    r = subprocess.run([sys.executable, 'scripts/reporting/build_verified_claims.py', '--check'], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_verified_claims_outputs_have_rules_and_inputs():
    data = json.loads((ROOT / 'docs/generated/verified_claims.json').read_text(encoding='utf-8'))
    assert data['calculation_version'] == 'p0.1-v1'
    assert any('synthetic' in r.lower() for r in data['rules'])
    paths = [i['path'] for i in data['public_inputs']]
    assert 'kaggle_release/analytics/01_median_salary_by_role.csv' in paths
