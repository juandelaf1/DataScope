# Data Containment and Source-Rights Matrix (P0.3)

> This document records containment actions and unresolved rights decisions. It does
> not grant permission to download, store, process, aggregate, retain or redistribute
> any source. The source registry is authoritative for machine checks.

## 1. What changed

The following restricted or unapproved datasets and their derived exports were removed
from the current Git tree:

- `data/linkedin_data_roles_procesed.csv` (restricted LinkedIn-derived).
- `data/linkedin_data_normalized.csv` (restricted LinkedIn-derived).
- `data/global/kaggle_ds_salaries.csv` (review required).
- `data/global/global_salaries_unified.csv` (mixed restricted/unapproved).
- `data/global_salaries_unified.csv` (duplicate mixed dataset).
- `data/espana/spain_salaries_2026_unified.csv` (mixed restricted/synthetic).
- `data/spain_salaries_2026_unified.csv` (duplicate mixed dataset).
- `data/analytics/*` (salary aggregates derived from the removed datasets).
- `kaggle_release/analytics/*` (public-release aggregates derived from the removed datasets).
- `data/dataset-metadata.json` (metadata describing the withdrawn unified dataset).

`data/eurostat/`, `data/ppp_rates.csv`, `data/source_registry.csv`, and
`kaggle_release/eurostat/ppp_rates.csv` remain. Eurostat is the only registered source
with an approved aggregated-context status. Raw redistribution is still not granted.

The current-tree check is `scripts/check_data_containment.py`, run in CI. `.gitignore`
also blocks the removed paths from being re-added accidentally.

## 2. Source-rights matrix

| Source ID | Owner/provider | Evidence in repository | Access | Collection | Storage | Processing | Retention | Redistribution | Status / next action |
|---|---|---|---|---|---|---|---|---|---|
| `eu_eurostat` | Eurostat | `license_status=open_reuse_with_attribution`; `terms_review_status=reviewed`; approval evidence recorded | allowed | allowed | allowed | allowed | allowed | **not granted** | Use for aggregated context with attribution; do not label GDP-per-capita ratio as official PPP. Verify current reuse terms before publication. |
| `es_ine` | INE Spain | registry only; no connection | denied | denied | denied | denied | denied | denied | Review required; official methodology mapping not done. |
| `es_eures` | EURES | registry only; PII risk medium | denied | denied | denied | denied | denied | denied | Review required; no connection. |
| `us_bls_oews` | BLS | registry only | denied | denied | denied | denied | denied | denied | Review required; no connection. |
| `us_greenhouse_boards` | Greenhouse | registry only; quarantine | denied | denied | denied | denied | denied | denied | Review required; no raw republication. |
| `uk_official_labour_sources` | ONS | registry only | denied | denied | denied | denied | denied | denied | Review required; no connection. |
| `de_official_labour_sources` | Destatis/Eurostat | registry only | denied | denied | denied | denied | denied | denied | Review required; no connection. |
| `fr_official_labour_sources` | INSEE/France Travail | registry only | denied | denied | denied | denied | denied | denied | Review required; no connection. |
| `es_manfred_guide` | Manfred | registry only; published ranges | denied | denied | denied | denied | denied | denied | Review required; synthetic demo values are not observed salaries. |
| `es_infojobs` | InfoJobs | registry only; restricted, high PII | denied | denied | denied | denied | denied | denied | Restricted; no scraping, storage or republication. |
| `es_glassdoor` | Glassdoor ES | registry only; restricted, high PII | denied | denied | denied | denied | denied | denied | Restricted; no scraping, storage or republication. |
| `global_kaggle_ds_salaries` | Kaggle third party | registry only; review required | denied | denied | denied | denied | denied | denied | Review required; public benchmark claims not allowed. |
| `global_kaggle_linkedin_jobs` | Kaggle/LinkedIn | registry only; restricted, PII medium | denied | denied | denied | denied | denied | denied | Restricted; no raw republication. |
| `global_job_feeds` | RemoteOK/WWR/Jobicy/Himalayas | registry only; quarantine | denied | denied | denied | denied | denied | denied | Review required; quarantine by default. |

“Denied” means the machine gate blocks the operation. It is not a statement that the
source is illegal or that permission can never be obtained; it means no evidence in the
registry currently supports the operation.

## 3. Remaining exposure

- **2026-12-18 update:** the canonical branches were rewritten with
  `git filter-repo` (see section 4). The purged paths are no longer reachable from
  any branch on the remote, and the final tree is byte-identical to the
  pre-rewrite tree.
- Pre-rewrite objects remain reachable via GitHub `refs/pull/*` (server-side, until
  garbage collection or a support purge request) and in existing clones/forks/caches
  and any local backups. Those copies are outside the canonical history.
- Public release packages already distributed outside this repository cannot be recalled
  by deleting files here.
- Removing files does not revoke any third-party rights or cure past distribution.
- The Docker image excludes restricted data by allowlist, but the image must not be
  published until hosting/rights review (#12) is complete.

## 4. History-rewrite decision (owner approval required)

Executed on 2026-12-18 under the owner's explicit repeated instruction, following
the procedure below (mirror backup first; protection temporarily removed via API
and restored identically; all refs rewritten; stale merged branches deleted;
CI re-verified green on the rewritten `main`). Original recommended procedure:

1. Freeze merges and take a verified mirror/backup.
2. Inventory affected paths and commit ranges with `git log --all -- <path>`.
3. Choose a tool and scope (for example `git filter-repo --path ... --invert-paths`).
4. Rewrite all affected refs, tags and open PR branches; coordinate with collaborators.
5. Force-push only after explicit owner approval and a communication plan.
6. Invalidate caches, ask forks to rebase, and document the new canonical history.
7. Re-run CI, verified claims and containment checks on the rewritten history.

Risks: broken clones/forks, lost unreferenced work, PR disruption, cached copies, and
legal/communication obligations. Do not perform this without explicit owner approval.

## 5. Follow-up

- Complete legal/rights review for LinkedIn, Kaggle DS, Manfred, Glassdoor, InfoJobs and
  job feeds; record evidence and per-operation permissions in the registry.
- Keep `global_kaggle_linkedin_jobs`, `es_infojobs`, `es_glassdoor` and other
  review-required sources denied until evidence supports each operation.
- Do not publish salary benchmarks, unified rows, analytics exports or Docker images
  while the relevant permissions remain unproven.
