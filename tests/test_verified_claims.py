from pathlib import Path
import json, subprocess, sys

ROOT = Path(__file__).resolve().parents[1]


def test_verified_claims_generator_check_passes():
    r = subprocess.run([sys.executable, 'scripts/reporting/build_verified_claims.py', '--check'], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_verified_claims_outputs_have_rules_and_inputs():
    data = json.loads((ROOT / 'docs/generated/verified_claims.json').read_text(encoding='utf-8'))
    assert data['calculation_version'] == 'p0.1-v1'
    assert any('synthetic' in r.lower() for r in data['rules'])
    pub = data['facts']['public_aggregate_outputs']
    assert 'eurostat_purchasing_power_proxy_rows' in pub
    assert 'official ppp' in pub['note'].lower()
    paths = [i['path'] for i in data['public_inputs']]
    assert 'kaggle_release/analytics/01_median_salary_by_role.csv' in paths


def test_verified_claims_markdown_uses_proxy_terminology():
    md = (ROOT / 'docs/generated/verified_claims.md').read_text(encoding='utf-8')
    assert 'not official PPP' in md
    assert 'purchasing-power proxy context' in md


def test_generator_fails_on_missing_input(tmp_path):
    # run in temp copy with one missing file by using a wrapper script? simpler: call build after moving file path logic
    # We'll simulate by invoking a small python snippet.
    code = r"""
import sys, pathlib
# import module
sys.path.insert(0, 'scripts/reporting')
import build_verified_claims as b
b.PUBLIC_INPUTS = ['kaggle_release/analytics/DOES_NOT_EXIST.csv']
try:
    b.build()
    print('NO_ERROR')
except FileNotFoundError as e:
    print('MISSING_OK')
"""
    r = subprocess.run([sys.executable, '-c', code], cwd=ROOT, capture_output=True, text=True)
    assert 'MISSING_OK' in r.stdout, r.stdout + r.stderr
