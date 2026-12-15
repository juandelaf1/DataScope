# DataScope — Public Salary Release Withdrawn (P0.3 containment)

> Status: **blocked pending source-rights and provenance review**. This folder is no
> longer a safe-to-publish salary analytics package. Do not upload it to Kaggle or any
> other public distribution channel.

## What remains

- `eurostat/ppp_rates.csv` — Eurostat-derived GDP/population context. The
  `ppp_rate` column is a GDP-per-capita ratio proxy, **not official PPP**. Attribution
  and Eurostat reuse terms apply.
- `dataset-metadata.json` — package metadata, updated to reflect the withdrawal.
- `DATA_DICTIONARY.md` — column-level documentation for the remaining context file.
- `README.md` — this notice.

## What was removed

The previous `analytics/` exports were derived from unified salary data whose
sources include restricted, review-required or unapproved datasets. Aggregation
does not grant redistribution permission. The exports were removed from the current
tree in P0.3.

## Historical exposure

Removing files from the current tree does **not** remove them from Git history.
History rewriting is a destructive operation and requires explicit owner approval.
See `docs/ingestion/DATA_CONTAINMENT.md` for the recommended procedure and risks.

## Provenance / attribution

- Eurostat: https://ec.europa.eu/eurostat (reuse with attribution; verify current terms).
- Project: https://github.com/juandelaf1/DataScope

## Release rule

Do not publish salary benchmarks, unified rows, analytics exports or Docker images
until the source-rights review is complete and recorded in the source registry.
