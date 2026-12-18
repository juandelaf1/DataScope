# Per-Source Legal and Redistribution Review (owner decision record)

Date: 2026-12-18. Source of truth for statuses: `data/source_registry.csv`.
Gate: `scripts/governance/permissions.py` (deny by default, fail closed).

This document records the review state per source. It is **not** legal advice and it
does **not** grant any authorization. No registry permission was changed by writing
it: every source keeps `allow_*` false except Eurostat's already-approved aggregated
context. A source may only move when the owner records, per operation
(access/collection/storage/processing/retention/redaction), the documented evidence
listed below. `robots.txt` presence is never evidence of authorization.

## A. Approved for aggregated context only

| Source | Status | Evidence on file | Remaining limit |
|---|---|---|---|
| `eu_eurostat` | open reuse with attribution; terms reviewed | Eurostat reuse policy referenced in registry; internal review expiry 2027-12-31 | Aggregated context only; raw redistribution **not** granted (`allow_redistribution=false`) |

## B. Official statistics — review pending (candidate for owner approval)

These are public-sector statistical sources. Before any connection the owner must
record: (1) the reuse terms/licence citation actually read, (2) the official
methodology mapping to the salary contract, (3) per-operation permissions. Until
then all `allow_*` remain false.

| Source | Registry status | Evidence still required |
|---|---|---|
| `es_ine` | review_required / pending | INE reuse conditions citation + occupation/wage methodology mapping |
| `us_bls_oews` | review_required / pending | BLS OEWS reuse citation + occupation mapping (registry classifies it `official_wage_stats`) |
| `uk_official_labour_sources` | review_required / pending | ONS (or equivalent) reuse citation + mapping |
| `de_official_labour_sources` | review_required / pending | Destatis/BA reuse citation + mapping |
| `fr_official_labour_sources` | review_required / pending | INSEE/DARES reuse citation + mapping |

## C. Restricted commercial sources — no connection (blocked)

Third-party terms for these sources do not permit the collection/redistribution this
project would need. Aggregation does not cure that. They stay `restricted` with all
permissions false, and no connector, scraper run or bulk download is authorized for
them — including at owner enthusiasm level; the blocker is the sources' terms, not
the owner's intent.

| Source | Registry status | Blocker |
|---|---|---|
| `es_infojobs` | restricted | commercial job-board terms; redistribution restricted |
| `es_glassdoor` | restricted | commercial platform terms; redistribution restricted |
| `global_kaggle_linkedin_jobs` | restricted | LinkedIn-derived; redistribution restricted |

## D. Review-required / quarantine — evidence required before any decision

| Source | Registry status | Evidence still required |
|---|---|---|
| `es_manfred_guide` | review_required / quarantine-adjacent (review_required) | publisher authorization for the specific use; currently only documented as audited candidate |
| `global_kaggle_ds_salaries` | review_required | dataset licence/terms per file, provenance of underlying records |
| `us_greenhouse_boards` | review_required / quarantine | per-board terms; currently quarantine |
| `global_job_feeds` | review_required / quarantine | per-feed terms; currently quarantine |
| `es_eures` | review_required | EURES feed terms + salary-field availability; robots signal is runtime-checked only |

## Decisions recorded 2026-12-18

- Owner instructed to proceed with all pending items. Executed consequences:
  this review was written; local Docker image was built (not published, no registry
  credentials exist); branch-protection and branch-ancestry blockers below were
  verified and recorded.
- **Not** executed, with reason:
  - No source was marked approved: categories B/D still lack the per-source evidence
    above; category C is blocked by third-party terms.
  - Git history was **not** rewritten: force pushes to `main` are disabled by
    verified branch protection (`allow_force_pushes.enabled=false`). A rewrite
    additionally requires the owner to (1) explicitly confirm itemized history
    rewriting, and (2) disable that protection in GitHub settings. Until then the
    historical exposure remains unresolved and must not be claimed otherwise
    (see `docs/ingestion/DATA_CONTAINMENT.md`).
  - The `p0-1-verified-claims-ci` push divergence is **resolved without force**:
    both local `91dfef4` and remote `63e37fe` are verified ancestors of `main`
    (2026-12-18). No force-push was needed or performed.
  - No Docker image was published: no registry credentials/hosting approval exists;
    ADR-0004 prerequisites remain unmet.
