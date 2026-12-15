"""Fail if restricted or unapproved datasets are present in the current tree.

This is a containment check, not a legal determination. It deliberately lists
the files removed in P0.3 so they cannot silently return through a local copy or
a future commit.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FORBIDDEN_PATHS = (
    "data/linkedin_data_roles_procesed.csv",
    "data/linkedin_data_normalized.csv",
    "data/global/kaggle_ds_salaries.csv",
    "data/global/global_salaries_unified.csv",
    "data/global_salaries_unified.csv",
    "data/espana/spain_salaries_2026_unified.csv",
    "data/spain_salaries_2026_unified.csv",
)

FORBIDDEN_PREFIXES = (
    "data/analytics/",
    "kaggle_release/analytics/",
)


def find_forbidden(root: Path = ROOT) -> list[str]:
    found: list[str] = []
    for relative in FORBIDDEN_PATHS:
        if (root / relative).exists():
            found.append(relative)
    for prefix in FORBIDDEN_PREFIXES:
        base = root / prefix
        if base.exists():
            found.extend(
                path.relative_to(root).as_posix()
                for path in sorted(base.rglob("*"))
                if path.is_file()
            )
    return found


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    found = find_forbidden()
    if args.json:
        print(json.dumps({"forbidden": found, "ok": not found}, indent=2))
    elif found:
        print("Restricted/unapproved data present in the current tree:", file=sys.stderr)
        for path in found:
            print(f"  - {path}", file=sys.stderr)
        print(
            "Remove these files and keep them in .gitignore. Historical exposure "
            "requires a separate, owner-approved history-rewrite decision.",
            file=sys.stderr,
        )
    else:
        print("data containment check passed: no restricted/unapproved datasets present")
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main())
