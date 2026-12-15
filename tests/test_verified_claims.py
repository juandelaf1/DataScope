import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(*args):
    return subprocess.run([sys.executable, *args], check=False, cwd=ROOT, capture_output=True, text=True)


def test_verified_claims_generator_check_passes():
    r = run('scripts/reporting/build_verified_claims.py', '--check')
    assert r.returncode == 0, r.stdout + r.stderr


def test_verified_claims_outputs_have_rules_and_inputs():
    data = json.loads((ROOT / 'docs/generated/verified_claims.json').read_text(encoding='utf-8'))
    assert data['calculation_version'] == 'p0.1.4-v1'
    assert any('synthetic' in r.lower() for r in data['rules'])
    assert any('redistribution permission' in r.lower() for r in data['rules'])
    pub = data['facts']['public_aggregate_outputs']
    assert 'eurostat_purchasing_power_proxy_rows' in pub
    assert pub.get('publication_status') == 'review_required'
    assert 'official ppp' in pub['note'].lower()
    assert 'redistribution permission' in pub['note'].lower()
    paths = [i['path'] for i in data['public_inputs']]
    assert 'kaggle_release/eurostat/ppp_rates.csv' in paths
    assert not any('kaggle_release/analytics/' in path for path in paths)
    assert data['internal_inputs'] == []


def test_verified_claims_markdown_uses_proxy_terminology():
    md = (ROOT / 'docs/generated/verified_claims.md').read_text(encoding='utf-8')
    assert 'not official PPP' in md
    assert 'purchasing-power proxy context' in md
    assert 'review required' in md.lower()
    assert 'safe release' not in md.lower()


def test_generator_fails_on_missing_input():
    code = r"""
import sys
sys.path.insert(0, 'scripts/reporting')
import build_verified_claims as b
b.PUBLIC_INPUTS = ['kaggle_release/analytics/DOES_NOT_EXIST.csv']
try:
    b.build()
    print('NO_ERROR')
except FileNotFoundError as e:
    print('MISSING_OK')
"""
    r = run('-c', code)
    assert 'MISSING_OK' in r.stdout, r.stdout + r.stderr


def test_sha256_stable_across_crlf_lf(tmp_path):
    sys.path.insert(0, str(ROOT / 'scripts/reporting'))
    import build_verified_claims as b
    p = tmp_path / 'sample.csv'
    p.write_bytes(b'a,b\r\n1,2\r\n')
    h_crlf = b.sha256(p)
    p.write_bytes(b'a,b\n1,2\n')
    h_lf = b.sha256(p)
    assert h_crlf == h_lf


def test_sha256_stable_with_bom(tmp_path):
    sys.path.insert(0, str(ROOT / 'scripts/reporting'))
    import build_verified_claims as b
    p = tmp_path / 'sample.json'
    p.write_bytes(b'\xef\xbb\xbf{"a":1}\r\n')
    h_bom = b.sha256(p)
    p.write_bytes(b'{"a":1}\n')
    h_plain = b.sha256(p)
    assert h_bom == h_plain
