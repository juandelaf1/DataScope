# ADR P0.2-001 - Analytics Engineer role taxonomy correction

## Status
Accepted (P0.2)

## Context
`normalize_titles.py` previously mapped `Analytics Engineer` to `Data Analyst`. This conflates distinct roles (analytics engineering/dbt/semantic-layer work vs analyst reporting/insight work) and distorts role-level salary/market metrics.

## Decision
- Map `Analytics Engineer` / `Analytic Engineer` to `Analytics Engineer` as a distinct role.
- Keep `Data Analyst` mappings for data analyst/analytics titles (excluding analytics engineer).
- Add explicit compound seniority mappings for Analytics Engineer.
- Add tests for exact titles, aliases, seniority suffixes, ambiguous and unknown titles.

## Consequences
- Historical outputs that grouped Analytics Engineer under Data Analyst may change counts/medians.
- Existing metrics should not be compared across versions without methodology/version note.
- No historical data is deleted; downstream marts should use methodology/versioning.
