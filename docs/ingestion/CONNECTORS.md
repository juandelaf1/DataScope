# Connector Interface and Authorized Access Strategy

The connector interface is a small template in `scripts/governance/connectors.py`.
It exists so a source can be added without bypassing the permission gate.

## Access priority

1. Official API.
2. Official dataset download.
3. Authorized provider/feed.
4. Report with documented reuse permission.
5. Scraping **only** with documented authorization.

`AccessStrategy` records the chosen method. The enum order is documentation and
review guidance; it is not itself an authorization. The registry decides whether an
operation is allowed.

## Contract

A connector declares:

- `source_id` (must match the registry).
- `connector_version`, `schema_version`, `methodology_version`.
- `access_strategy`.
- `required_fields`.
- `min_interval_seconds` for rate-limit awareness.

`BaseConnector.run()` performs, in order:

1. `allow_access` check.
2. `allow_collection` check.
3. `_fetch()` with bounded retries and sanitized errors.
4. `allow_processing` check.
5. Required-field validation.
6. Field minimization (`allow_storage` is checked separately before persistence).

A connector cannot return records without the gate checks. It must not persist data
inside `_fetch`; storage and quarantine go through the lineage helpers, which also
check `allow_storage`.

## Offline testing

Use `FixtureConnector` or a local fake transport. Tests must not perform network I/O.
Fixtures must be synthetic; do not add restricted records to tests or documentation.

```python
connector = FixtureConnector("synthetic_source", [{"role_normalized": "Data Engineer",
                                                   "salary_eur": 42000}], gate)
result = connector.run()
```

## Current state

No real connector is registered in `scripts/run_ingestion.py`. The legacy loaders are
denied by the registry and path guards. Adding a real connector requires:

- documented source terms and the specific registry permissions;
- a reviewed implementation with retries, rate limits, safe errors and provenance;
- synthetic fixture tests (including denial and contract-failure paths);
- privacy/lineage review before any storage or export.
