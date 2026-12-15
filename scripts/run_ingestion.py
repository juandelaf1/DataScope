"""CLI scaffold for manual, permission-gated ingestion.

Default behavior is a dry run. No real source connectors are registered in this
repository; adding one requires a reviewed connector, fixtures and evidence in the
source registry. This script never commits, publishes or schedules itself.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from governance.ingestion import IngestionRunner
from governance.permissions import PermissionGate


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="only plan authorized connectors (default behavior)",
    )
    parser.add_argument(
        "--execute",
        action="store_true",
        help="execute authorized connectors; without it, only plan/dry-run",
    )
    parser.add_argument(
        "--source",
        action="append",
        default=None,
        help="source_id to consider; repeatable",
    )
    parser.add_argument("--json-out", type=Path, default=None)
    args = parser.parse_args()
    if args.execute and args.dry_run:
        parser.error("--execute and --dry-run are mutually exclusive")

    # Deliberately empty until a connector and its source authorization are reviewed.
    connectors: dict = {}
    runner = IngestionRunner(
        connectors,
        gate=PermissionGate(),
        dry_run=args.dry_run or not args.execute,
    )
    report = runner.run(args.source)
    output = json.dumps(report.to_dict(), ensure_ascii=False, indent=2)
    print(output)
    if args.json_out is not None:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(output + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
