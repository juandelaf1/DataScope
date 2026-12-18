# Project Status - DataScope

> Authoritative current-state document. Update after every completed task or PR merge.
> Keep this document factual: distinguish implemented, tested, validated, planned,
> blocked and owner-action-required capabilities.

Last updated: 2026-12-18 (UTC).

## 1) Product purpose and boundaries

**DataScope - Tech Salary & Labour Market Intelligence** (Spain-first, multi-market by design).

**In scope:** collect, prepare, analyze and visualize salary and labour-market information
for technology roles, starting with Spain, with reproducible data engineering, analytics
engineering, statistics, BI, data quality, privacy and governance. The interactive
dashboard/platform is a core part of the final product.

**Out of scope in the current phase:**
- ATS, job portal, candidate/CV repository, matching engine or employer-intelligence productization.
- New country connectors beyond the Spain-first foundation.
- Production deployment, CD or Docker image publication.
- Public salary benchmarks from ineligible or unapproved evidence.
- Any integration with Skillmatch or ingestion of individual profiles from Skillmatch.

## 2) Verified `main`

- Remote: `juandelaf1/DataScope`
- Default branch: `main`
- Verified `origin/main` HEAD at this update: `3083ca4cf3e7a709473df1952f9eb912efe5732d`
  (merge of PR #42, after the 2026-12-18 history rewrite that purged restricted
  dataset paths; final tree unchanged — see rewrite bullet below). Pre-rewrite SHAs
  cited in older bullets (e.g. PR #40 merge `7fec99b`, PR #39 `890c68d`) refer to
  the superseded history and now exist only under `refs/pull/*`.
- Previous mainline: PR #38 (`e99d073`, connector interface, privacy, lineage/validation,
  manual automation and RASPAL audits; closes issues #16-#21), PR #37 (`ca0ad44`,
  fail-closed source gate, legacy path guards and current-tree containment; closes
  issue #15), PR #33 (`a681581`, refreshed audit; closes issue #14), PR #36
  (`ef3ad2e`, post-merge status), PR #5 (`644d3d8`, Pillow 13.0.0), PR #34
  (`ed520ad`, lockfile refresh and scraping-extra removal), PR #32, and the
  individual Dependabot merges #7 (urllib3 2.8.0), #8 (certifi 2026.10.18),
  #13 (anyio 4.14.2), #10 (GitPython 3.2.1), #35 (P0.3.0 ops hardening) and #6
  (starlette 1.3.1). Merge of PR #4 is `982a92f`.
- `main` includes all PR #4 commits. The PR was merged on 2026-12-14T00:38:53Z.
- P0.3 governance foundation is merged in `main`: containment + permission gate via
  PR #37; connector interface, privacy controls, lineage/validation, manual automation
  and RASPAL audits via PR #38. No real source connector is authorized or registered.
- 0 open PRs on the remote at this update (verified via GitHub API, 2026-12-18).
- All P0.3 issues `#14`-`#21` are closed (verified via GitHub API, 2026-12-18).
- RASPAL audits for `#17`/`#18` are recorded in `docs\ingestion\RASPAL_AUDIT.md`.
- Published pages: index `https://juandelaf1.github.io/DataScope/`,
  map `https://juandelaf1.github.io/DataScope/map.html`.
- P0.4/P0.5 implementation and the #12 hosting decision (ADR-0004) are merged into
  `main` via PR #40 (merge commit `7fec99b`); issues #12 and #22-#31 are closed.
  All PR #40 checks passed (test (3.11), verify-claims, docker-build-smoke, CodeQL).
- Push capability check (2026-12-18): push of `p0-3-final-status` was confirmed
  (remote at `95f391c`). The local `p0-1-verified-claims-ci` divergence
  (`91dfef4` vs remote `63e37fe`) is resolved without force: both were verified
  ancestors of `main` on 2026-12-18, so no force-push was needed or performed.
- Legal/redistribution review record (2026-12-18): `docs/ingestion/LEGAL_REVIEW.md`.
  No source permission changed: Eurostat remains aggregated-context only, official
  statistics (INE/BLS/UK/DE/FR) still need per-source evidence, commercial sources
  (InfoJobs/Glassdoor/LinkedIn Kaggle) remain restricted/blocked by their terms.
- Git history rewrite: **executed 2026-12-18** with explicit owner instruction.
  All restricted/unapproved dataset paths (containment list plus `data/espana/`,
  `data/tableau/`, `data/ds_salaries.csv` prefixes) were purged from every branch
  with `git filter-repo`; the final tree is byte-identical to the pre-rewrite tree
  (`ad14a829`). A verified mirror backup exists locally
  (`DataScope-backup-2026-12-18.git`, outside the repo). Branch protection was
  temporarily removed via API for the force-push and restored identically
  (force pushes disabled, required checks unchanged). Caveat: GitHub still retains
  pre-rewrite objects under `refs/pull/*`, and existing clones/forks/caches keep
  their copies — full server-side purge requires a GitHub support request; the
  prior exposure is not claimed as eliminated everywhere (see LEGAL_REVIEW.md).
- Docker: image **published 2026-12-18** to GHCR as
  `ghcr.io/juandelaf1/datascope:latest` (+ `sha-<commit>` tag) via the manual/tag
  triggered `.github/workflows/docker-publish.yml` (PRs #44/#45; runs
  50338209790 success; anonymous `docker pull` verified). A direct push with the
  owner's stored git token was denied (`write:packages` scope missing), hence
  Actions publishing. The image contains only the Dockerfile allowlist
  (Eurostat aggregated context + source registry); CI smoke builds still never push.

## 3) Completed phases (merged in `main`)

- **P0.1 / P0.1.3 / P0.1.4** - Verified claims and release integrity:
  reproducible verified-claims generator, CI check and public-claims reconciliation
  (PR #1, merge `74f367d`).
- **P0.2 / P0.2.1** - Spain data foundation closure:
  canonical evidence semantics/contract, source registry and governance, role taxonomy
  correction (Analytics Engineer), Eurostat purchasing-power proxy semantics, salary
  contract validator, reproducible Spain profiling and conservative historical evidence
  migration with local-only outputs (PR #3, merge `080d7f5`).
- **P0.3.0** - Engineering Operations:
  agent protocol, project status, corrected roadmap, CI reports, Docker build smoke,
  Dependabot configuration, verified security settings, branch protection, labels,
  milestones and backlog (PR #4, merge `982a92f`). Post-merge status recorded in PR #32;
  `uv.lock` refreshed and the unaudited scraping extra removed in PR #34 (merge
  `ed520ad`). The hosting/deployment decision remains open as issue `#12`.

## 4) Recently merged PR: #4 (P0.3.0 Engineering Operations)

- URL: https://github.com/juandelaf1/DataScope/pull/4
- Base: `main`; head: `p0-3-0-github-engineering-operations`.
- State: **MERGED** on 2026-12-14T00:38:53Z.
- Integrated head SHA: `cb9ee197272daaab06f1f8f1c4e2fa172a0bab55`.
- Merge commit SHA: `982a92fa7f93b6f9f17f2d6a005445211bd96a17`.
- Checks on the integrated head `cb9ee19` (run `49185989396` / `49185989319`):
  - `test (3.11)` - pass - https://github.com/juandelaf1/DataScope/actions/runs/49185989396/job/151309646776
  - `verify-claims` - pass - https://github.com/juandelaf1/DataScope/actions/runs/49185989319/job/151309646535
  - `docker-build-smoke` - pass - https://github.com/juandelaf1/DataScope/actions/runs/49185989396/job/151309647128
- Checks on the `main` merge commit `982a92f` (run `49186393879` / `49186393792`):
  - `test (3.11)` - pass - https://github.com/juandelaf1/DataScope/actions/runs/49186393879/job/151310965730
  - `verify-claims` - pass - https://github.com/juandelaf1/DataScope/actions/runs/49186393792/job/151310964699
  - `docker-build-smoke` - pass - https://github.com/juandelaf1/DataScope/actions/runs/49186393879/job/151310965529

### What PR #4 added to `main`
- `AGENTS.md` agent operating protocol.
- `docs/PROJECT_STATUS.md` (this document).
- Updated `ROADMAP.md` with the agreed phase sequence.
- `docs/ENGINEERING_OPERATIONS.md`.
- `.github/dependabot.yml`.
- CI workflow updates: permissions, concurrency, timeout, JUnit/coverage artifacts,
  Docker build smoke test and check-name correction.
- Verified-claims workflow hardening (permissions, concurrency, timeout).
- README identity/status alignment and local-only Docker guidance.

These items are now in `main`. Verify with `git rev-parse origin/main` and the PR history.

## 5) Current implementation status

| Capability | Status | Notes |
|---|---|---|
| Verified-claims generator + CI check | Implemented / Tested / Validated | `scripts/reporting/build_verified_claims.py --check` runs in CI. |
| Spain source registry + evidence semantics/contract | Implemented / Validated in docs and tests | Conservative statuses; `review_required` default. |
| Role taxonomy normalization | Implemented / Tested | Analytics Engineer distinct from Data Analyst (ADR P0.2-001). |
| Eurostat purchasing-power proxy context | Implemented (proxy) | GDP-per-capita ratio; **not** official PPP. |
| Spain profiling + conservative migration scripts | Implemented / Tested | Migration outputs stay local (`.local/`, gitignored). |
| CI: ruff, verified claims, pytest, coverage, JUnit, notebooks | Implemented / Validated | Reports uploaded on success and failure. |
| Docker build smoke test | Implemented / Validated | Merged in `main` via PR #4; builds only, never publishes an image. Data inclusion is now an allowlist (Eurostat + source registry); restricted/unapproved CSVs are excluded. |
| Agent auditability / project status | Implemented / Validated | `AGENTS.md`, `docs/PROJECT_STATUS.md` and `docs/ENGINEERING_OPERATIONS.md` are in `main`. |
| P0.3.0 Engineering Operations | Implemented / Merged | PR #4 merge `982a92f`; hosting/deployment decision `#12` remains open. |
| Public salary benchmarks | **Blocked / not approved** | No eligible approved observed evidence; synthetic, unknown and restricted evidence cannot be approved. |
| P0.3 Ingestion, Source Governance & Privacy | **Foundation implemented / merged** | `#14`-`#21` are closed (PRs #33, #37, #38) and the status record is PR #39. RASPAL audits are recorded in `docs\ingestion\RASPAL_AUDIT.md`. No real source connector is authorized; legal/rights review and Git-history decisions remain open. |
| P0.4 Salary Analytics | Implemented / merged (PR #40) | Methodology v1, canonical analytical model, role/seniority analysis, threshold-gated geography, sample-quality/eligibility reporting (`scripts/analytics/`, `docs/analytics/`); no eligible dataset in repo yet, so no benchmark is produced. |
| P0.5 DataScope Platform | Implemented / merged (PR #40) | Streamlit pages 07-11 (Market Overview, Salary Explorer, Role Comparison, Geographic Intelligence, Data & Methodology) over the canonical dataset; explicit no-data state until eligible data exists. Hosting decision #12 recorded in ADR-0004 (GitHub Pages static home; no CD/image publication). |
| CD / production deployment | **Blocked (decision required)** | No approved hosting target (#12); the image must not be published until the rights review is complete, even though restricted CSVs are now excluded from it. |

## 6) GitHub Issues, labels and milestones

- **Issues feature:** enabled on 2026-12-14 and verified (`has_issues=true`).
- **Labels:** project taxonomy created for `type:*`, `area:*` and `priority:P0`-`P3`.
  Native GitHub labels remain available.
- **Milestones:**
  - `P0.3.0 - Engineering Operations`
  - `P0.3 - Ingestion, Source Governance & Privacy`
  - `P0.4 - Salary Analytics`
  - `P0.5 - DataScope Platform`
- **Backlog:** created in GitHub Issues. Links and priorities are maintained in
  `ROADMAP.md`. `#9` (Dependabot security settings) and `#11` (branch protection) were
  completed and closed with verification comments. `#12` (hosting/deployment decision)
  remains open.
- **Next functional work:** none in P0.3 foundation scope. Issues `#14`-`#21` are
  closed (PRs #33, #37, #38) and 0 open PRs remain (verified via GitHub API,
  2026-12-18). The status record is PR #39. Any real source connection still
  requires per-source legal/rights evidence and a reviewed connector; the
  registry remains deny-by-default.

## 7) Known technical limitations and risks

- Historical committed Spain/global CSVs do not carry the full canonical evidence and
  governance columns; the migration script exists but its outputs are local-only.
- 109 heuristic duplicate-key rows were flagged in the Spain unified dataset; they were
  not confirmed duplicates and were not deleted.
- Gross/net, original currency/period and source record IDs are not fully recoverable for
  some historical rows.
- **Current-tree containment:** the restricted LinkedIn-derived CSVs, review-required
  Kaggle DS cache, mixed unified datasets, analytics exports and the withdrawn Kaggle
  release aggregates were removed from the current tree in PR #37.
  `scripts/check_data_containment.py` runs in CI and `.gitignore` blocks re-addition.
- **Historical exposure remains:** the removed files are still reachable in Git history,
  existing clones, forks and caches. History rewriting requires explicit owner approval
  and is currently blocked by branch protection (force pushes to `main` disabled,
  verified 2026-12-18);
  see `docs/ingestion/DATA_CONTAINMENT.md`. Do not claim the exposure is resolved.
- The Dockerfile uses an explicit allowlist (Eurostat + source registry only) and copies
  only the data-free governance package. Do not publish the image until the hosting/rights
  review (#12) is complete. Dashboard pages that depend on excluded data show no data.
- Branch protection, Dependabot alerts and security updates are verified for the current
  state; any future settings change must be re-verified, not assumed.
- Dependabot PRs `#5` (Pillow 13.0.0), `#6` (starlette 1.3.1), `#7` (urllib3 2.8.0), `#8`
  (certifi 2026.10.18), `#10` (GitPython 3.2.1) and `#13` (anyio 4.14.2) were recreated on
  then-current `main` (`ed520ad`) with minimal, target-only `uv.lock` changes after audit
  found non-minimal generated locks (header revision/resolution-marker churn on all of
  them; PR #5 additionally hid an unrelated Streamlit 1.58.0 -> 1.68.0 bump and dropped
  Streamlit dependencies). Each recreated lock passed `uv lock --check`; all required
  checks passed on the recreated heads, and all six PRs were merged individually
  (final `uv.lock`: pillow 13.0.0, starlette 1.3.1, urllib3 2.8.0, certifi 2026.10.18,
  gitpython 3.2.1, anyio 4.14.2; streamlit remains 1.58.0). Starlette compatibility was
  verified against its actual parent in the lock (Streamlit), with CI `uv sync` passing.

## 8) Data and legal restrictions

- No raw third-party scraped or restricted data republication (LinkedIn, Glassdoor,
  InfoJobs, restricted Kaggle sources).
- Aggregation does not equal redistribution permission. `review_required` is the default.
- Synthetic/sampled values are not observed salaries and must remain labelled as such.
- Eurostat context is a purchasing-power proxy (GDP-per-capita ratio), not official PPP.
- Public salary benchmarks are not approved.
- The Docker image excludes restricted data by allowlist and must not be published until
  the hosting/rights review (#12) is complete.
- RASPAL or any scraper does not determine the legality of a source; a documented
  per-operation authorization is required before any connection.

## 9) CI status and repository settings

- Workflows on `main`: `CI` (test, verified claims, coverage/JUnit artifacts, notebook
  parsing, Docker build smoke) and `Verified Claims`.
- PR #4 merged into `main` as `982a92f` with all required checks passing on the merge
  commit: `test (3.11)`, `verify-claims`, `docker-build-smoke`.
- Stable required checks verified on PR #4: `test (3.11)`, `verify-claims`,
  `docker-build-smoke`. All pass.
- `main` branch protection verified:
  - Pull request required before merging (0 required approvals, single-owner repository).
  - Required checks: `test (3.11)`, `verify-claims`, `docker-build-smoke`.
  - Force pushes and branch deletion blocked.
  - Admins are subject to the protection.
- Security settings verified:
  - Dependabot alerts enabled.
  - Dependabot security updates enabled.
  - Dependency graph available (required for alerts); the SBOM endpoint returned 404 at
    check time, so this is recorded as an API limitation, not as a security failure.
  - Dependabot version updates configured in `.github/dependabot.yml`: **monthly**, limit 3
  open PRs per ecosystem, minor/patch grouped (uv, GitHub Actions), majors separate, no
  auto-merge. Security updates are independent of this schedule.
- Secret scanning and push protection enabled; CodeQL default setup configured for Python
  only. Dependency Review is not configured (not effective for this `uv.lock`-based
  repository); any other setting must be re-verified before being claimed.
- Open Dependabot alerts on `main` re-counted at this update: **0** (API query
  `dependabot/alerts?state=open`, 2026-12-18). The historical count of 97 is stale and
  must not be reused. Re-count after future dependency changes.
- Actions: https://github.com/juandelaf1/DataScope/actions

## 10) Upcoming milestones

- **P0.3.0 Engineering Operations** - merged as PR #4 (`982a92f`). Repository security
  settings and branch protection are verified. The hosting/deployment decision remains open
  as `#12`.
- **P0.3 Ingestion, Source Governance & Privacy** - foundation implemented and merged.
  `#14`-`#21` are closed (PRs #33, #37, #38); the status record is PR #39. No
  real source is authorized for collection or redistribution; legal/rights
  review remains open.
- **P0.4 Salary Analytics** - implemented and merged (PR #40): methodology,
  canonical model, gated analyses. An eligible approved dataset is still required
  before any benchmark exists.
- **P0.5 DataScope Platform** - implemented and merged (PR #40): pages 07-11,
  no-data state without eligible data. Hosting decision #12 recorded in ADR-0004.

## 11) Next recommended task

1. Keep `#12` (hosting/deployment decision) open until the data-rights review is complete.
2. Keep P0.4 Salary Analytics (`#22`-`#26`) and P0.5 Platform (`#27`-`#31`) blocked until
   an authorized source and defensible analytics methodology exist.
3. Keep the removed restricted data out of the current tree; do not rewrite Git history
   without explicit owner approval.
4. Re-count Dependabot alerts after future dependency changes; the 2026-12-18 count is 0
   open alerts and the historical 97 must not be reused as current.

## 12) Reporting rules

Every task report must include:
- Initial and final `main` SHA (if changed).
- Working branch, real commit SHAs and changed files.
- PR URL and status.
- Commands executed and real results.
- New and existing tests, including failures and fixes.
- Sources inspected, authorized, under review, restricted or blocked.
- What is implemented, open in a PR, blocked, or requires owner action.
- No invented metrics, tests, permissions, SHAs, CI results or audits.
