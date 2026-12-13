"""Build verified, reproducible claims from approved repository artifacts.

Usage:
  uv run python scripts/reporting/build_verified_claims.py
  uv run python scripts/reporting/build_verified_claims.py --check
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "docs/generated/verified_claims.json"
OUT_MD = ROOT / "docs/generated/verified_claims.md"
OUT_SNIPPET = ROOT / "docs/generated/verified_facts_snippet.md"

PUBLIC_INPUTS = [
    "kaggle_release/analytics/01_median_salary_by_role.csv",
    "kaggle_release/analytics/02_median_salary_by_country.csv",
    "kaggle_release/analytics/03_seniority_premium.csv",
    "kaggle_release/analytics/04_top_roles_by_country.csv",
    "kaggle_release/analytics/05_market_sizing.csv",
    "kaggle_release/eurostat/ppp_rates.csv",
    "kaggle_release/dataset-metadata.json",
]
INTERNAL_INPUTS = [
    "data/global/global_salaries_unified.csv",
    "data/espana/spain_salaries_2026_unified.csv",
]


TEXT_EXTS = {'.csv', '.json', '.md', '.txt', '.yml', '.yaml'}


def sha256(path: Path) -> str:
    """Hash file content reproducibly across OS.

    For text files: read as UTF-8 with BOM support, normalize CRLF/CR to LF,
    encode as UTF-8, then hash canonical bytes.
    """
    data = path.read_bytes()
    if path.suffix.lower() in TEXT_EXTS:
        text = data.decode('utf-8-sig')
        text = text.replace('\r\n', '\n').replace('\r', '\n')
        data = text.encode('utf-8')
    return hashlib.sha256(data).hexdigest()


def read_csv_info(path: Path) -> dict:
    with path.open('r', encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        fields = list(reader.fieldnames or [])
        rows = list(reader)
    # duplicate detection on full row
    dupes = len(rows) - len({tuple(r.get(k,'') for k in fields) for r in rows})
    return {
        'path': str(path.relative_to(ROOT)).replace('\\','/'),
        'sha256': sha256(path),
        'row_count': len(rows),
        'columns': fields,
        'duplicate_rows': dupes,
    }


def read_json_info(path: Path) -> dict:
    data = json.loads(path.read_text(encoding='utf-8'))
    return {
        'path': str(path.relative_to(ROOT)).replace('\\','/'),
        'sha256': sha256(path),
        'keys': sorted(data.keys()) if isinstance(data, dict) else [],
    }


def collect(paths):
    items = []
    missing = []
    for rel in paths:
        p = ROOT / rel
        if not p.exists():
            items.append({'path': rel.replace('\\','/'), 'missing': True})
            missing.append(rel.replace('\\','/'))
            continue
        if p.suffix.lower() == '.csv':
            items.append(read_csv_info(p))
        else:
            items.append(read_json_info(p))
    if missing:
        raise FileNotFoundError('Missing required input files: ' + ', '.join(missing))
    return items


def build() -> dict:
    public = collect(PUBLIC_INPUTS)
    internal = collect(INTERNAL_INPUTS)
    # compute safe aggregate facts from public files
    by_role = next((x for x in public if x.get('path','').endswith('01_median_salary_by_role.csv')), {})
    by_country = next((x for x in public if x.get('path','').endswith('02_median_salary_by_country.csv')), {})
    market = next((x for x in public if x.get('path','').endswith('05_market_sizing.csv')), {})
    ppp = next((x for x in public if x.get('path','').endswith('ppp_rates.csv')), {})
    facts = {
        'public_aggregate_outputs': {
            'role_median_rows': by_role.get('row_count'),
            'country_rows': by_country.get('row_count'),
            'market_sizing_rows': market.get('row_count'),
            'eurostat_purchasing_power_proxy_rows': ppp.get('row_count'),
            # backward-compatible alias (do not treat as official PPP)
            'eurostat_ppp_rows': ppp.get('row_count'),
            'publication_status': 'review_required',
            'note': 'Row counts are aggregate-output rows, not raw observed salary records. Eurostat context is a GDP-per-capita-ratio purchasing-power proxy, not official PPP. Aggregation does not by itself grant redistribution permission; source rights review is required before public release claims.'
        },
        'internal_working_datasets': {
            'global_unified_rows': next((x.get('row_count') for x in internal if x.get('path','').endswith('global_salaries_unified.csv')), None),
            'spain_unified_rows': next((x.get('row_count') for x in internal if x.get('path','').endswith('spain_salaries_2026_unified.csv')), None),
            'note': 'Internal working datasets; rights/provenance review required before public benchmark claims. Contains derived/synthetic components. Not approved public salary-benchmark coverage.'
        }
    }
    return {
        'generated_at_utc': datetime.now(UTC).replace(microsecond=0).isoformat(),
        'generator': 'scripts/reporting/build_verified_claims.py',
        'calculation_version': 'p0.1.4-v1',
        'public_inputs': public,
        'internal_inputs': internal,
        'facts': facts,
        'rules': [
            'Do not publish raw third-party scraped records.',
            'Do not present synthetic/derived rows as observed salaries.',
            'Do not label GDP-per-capita ratio proxy as official PPP.',
            'Test/dbt pass counts are CI/run evidence, not static product KPIs.',
            'Row equality in aggregates does not by itself prove source duplication; investigate by source/nature before deduping.',
            'Aggregation does not equal redistribution permission; only mark outputs as approved for public release after source-rights review.'
        ]
    }


def render_md(data: dict) -> str:
    lines = []
    lines.append('# Verified Claims (generated)')
    lines.append('')
    lines.append(f"- Generated (UTC): {data['generated_at_utc']}")
    lines.append(f"- Generator: `{data['generator']}`")
    lines.append(f"- Calculation version: `{data['calculation_version']}`")
    lines.append('')
    lines.append('## Public aggregate outputs (publication status: review required)')
    pub = data['facts']['public_aggregate_outputs']
    lines.append(f"- Role median aggregate rows: **{pub['role_median_rows']}**")
    lines.append(f"- Country aggregate rows: **{pub['country_rows']}**")
    lines.append(f"- Market sizing aggregate rows: **{pub['market_sizing_rows']}**")
    lines.append(f"- Eurostat purchasing-power proxy context rows (GDP-per-capita ratio; not official PPP): **{pub.get('eurostat_purchasing_power_proxy_rows', pub.get('eurostat_ppp_rows'))}**")
    lines.append(f"- Publication status: **{pub.get('publication_status', 'review_required')}**")
    lines.append(f"- Note: {pub['note']}")
    lines.append('')
    lines.append('## Internal working datasets (NOT public benchmark claims)')
    intr = data['facts']['internal_working_datasets']
    lines.append(f"- Global unified rows: **{intr['global_unified_rows']}**")
    lines.append(f"- Spain unified rows: **{intr['spain_unified_rows']}**")
    lines.append(f"- Note: {intr['note']}")
    lines.append('')
    lines.append('## Inputs (with SHA-256)')
    lines.append('')
    lines.append('| Path | Rows/Keys | SHA-256 |')
    lines.append('|---|---:|---|')
    for item in data['public_inputs'] + data['internal_inputs']:
        if item.get('missing'):
            lines.append(f"| {item['path']} | MISSING | MISSING |")
        else:
            n = item.get('row_count', len(item.get('keys',[])))
            lines.append(f"| {item['path']} | {n} | `{item['sha256']}` |")
    lines.append('')
    lines.append('## Rules')
    for r in data['rules']:
        lines.append(f'- {r}')
    lines.append('')
    return '\n'.join(lines)


def render_snippet(data: dict) -> str:
    pub = data['facts']['public_aggregate_outputs']
    intr = data['facts']['internal_working_datasets']
    return "\n".join([
        "## Verified repository facts",
        "",
        f"<!-- generated:{data['calculation_version']} -->",
        f"- Public aggregate outputs (publication status: review required): role={pub['role_median_rows']}, country={pub['country_rows']}, market-sizing={pub['market_sizing_rows']}, Eurostat purchasing-power proxy rows={pub.get('eurostat_purchasing_power_proxy_rows', pub.get('eurostat_ppp_rows'))} (GDP-per-capita ratio proxy; not official PPP).",
        f"- Internal working datasets (not public benchmark claims): global={intr['global_unified_rows']} rows, Spain={intr['spain_unified_rows']} rows. Rights/provenance review required.",
        "- Test/dbt pass counts are CI/run evidence, not static product KPIs.",
        "- Source: `docs/generated/verified_claims.md` (SHA-256 hashes included).",
        "",
    ])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='Fail if generated outputs are stale')
    args = ap.parse_args()
    data = build()
    # stable for check? generated_at_utc changes; for --check compare facts+inputs+rules
    json_text = json.dumps(data, indent=2, ensure_ascii=False) + '\n'
    md_text = render_md(data)
    snippet_text = render_snippet(data)
    if args.check:
        if not OUT_JSON.exists() or not OUT_MD.exists() or not OUT_SNIPPET.exists():
            raise SystemExit('Generated files missing. Run generator.')
        old = json.loads(OUT_JSON.read_text(encoding='utf-8'))

        def stable(d):
            return {k: v for k, v in d.items() if k != 'generated_at_utc'}

        if stable(old) != stable(data):
            raise SystemExit('Verified claims are stale. Regenerate.')

        def norm(s):
            return '\n'.join([l for l in s.splitlines() if not l.startswith('- Generated (UTC):')])
        if norm(OUT_MD.read_text(encoding='utf-8')) != norm(md_text):
            raise SystemExit('Verified claims markdown is stale. Regenerate.')
        if norm(OUT_SNIPPET.read_text(encoding='utf-8')) != norm(snippet_text):
            raise SystemExit('Verified facts snippet is stale. Regenerate.')
        print('verified claims up to date')
        return
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json_text, encoding='utf-8')
    OUT_MD.write_text(md_text, encoding='utf-8')
    OUT_SNIPPET.write_text(snippet_text, encoding='utf-8')
    print('wrote', OUT_JSON)
    print('wrote', OUT_MD)
    print('wrote', OUT_SNIPPET)

if __name__ == '__main__':
    main()
