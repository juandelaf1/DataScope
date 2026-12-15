# Manual Authorized Ingestion Automation

`.github/workflows/ingestion.yml` is a **manual** `workflow_dispatch` job. It has no
schedule, no push/PR trigger, no secrets and no write permission (`contents: read`).

## Behavior

- Runs `scripts/run_ingestion.py --dry-run` only.
- Checks data containment first.
- Registers no real connectors; the runner reports `no_connectors` and performs no
  network access.
- Does not commit, publish, upload artifacts or open PRs.

## Adding a connector

Do not add a connector directly to the workflow without a separate reviewed change.
A real connector requires:

1. Source-rights evidence and explicit registry permissions.
2. A reviewed connector with fixture tests.
3. A privacy/lineage review.
4. A manual, dry-run-first rollout; no background or bulk collection.
5. Owner approval for any storage, publication or hosting change.

The default remains **deny**. `--execute` is available in the CLI for future authorized
connectors, but the repository currently registers none.
