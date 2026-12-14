# Project Status - DataScope

> Authoritative current-state document. Update after every completed task or PR merge.
> Keep this document factual: distinguish implemented, tested, validated, planned,
> blocked and owner-action-required capabilities.

Last updated: 2026-12-14 (UTC).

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
- Verified `origin/main` HEAD at this update: `982a92fa7f93b6f9f17f2d6a005445211bd96a17`
  (merge of PR #4: P0.3.0 Engineering Operations).
- `main` includes all PR #4 commits. The PR was merged on 2026-12-14T00:38:53Z.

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
  milestones and backlog (PR #4, merge `982a92f`). The hosting/deployment decision remains
  open as issue `#12`.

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
| Docker build smoke test | Implemented / Validated | Merged in `main` via PR #4; builds only, never publishes an image. |
| Agent auditability / project status | Implemented / Validated | `AGENTS.md`, `docs/PROJECT_STATUS.md` and `docs/ENGINEERING_OPERATIONS.md` are in `main`. |
| P0.3.0 Engineering Operations | Implemented / Merged | PR #4 merge `982a92f`; hosting/deployment decision `#12` remains open. |
| Public salary benchmarks | **Blocked / not approved** | No eligible approved observed evidence; synthetic, unknown and restricted evidence cannot be approved. |
| P0.3 Ingestion, Source Governance & Privacy | **Planned / unblocked** | Next functional phase; start with `#14` and `#15`. |
| P0.4 Salary Analytics | Planned | Not started. |
| P0.5 DataScope Platform | Planned | Not started. |
| CD / production deployment | **Blocked (decision required)** | No approved hosting target; the Docker image contains `data/` and must not be published. |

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
- **Next functional work:** `#14` (connector and source-registry audit), followed by
  `#15` (permission gate).

## 7) Known technical limitations and risks

- Historical committed Spain/global CSVs do not carry the full canonical evidence and
  governance columns; the migration script exists but its outputs are local-only.
- 109 heuristic duplicate-key rows were flagged in the Spain unified dataset; they were
  not confirmed duplicates and were not deleted.
- Gross/net, original currency/period and source record IDs are not fully recoverable for
  some historical rows.
- **Restricted-data risk:** the public repository tracks raw/derived LinkedIn CSV files
  under `data/` and the Dockerfile copies `data/` into the image. Do not publish the image.
  Legal/rights review is required before any further redistribution or image publication.
- The Docker build context includes data needed by the dashboard; it is not a public
  artifact and no image is published.
- Branch protection, Dependabot alerts and security updates are verified for the current
  state; any future settings change must be re-verified, not assumed.
- Dependabot PRs `#5`, `#6`, `#7`, `#8`, `#10` and `#13` were opened before PR #4 merged.
  They currently show only `test (3.11)` and `verify-claims` because they target the old
  `main` workflow; they need a rebase/update to receive `docker-build-smoke`. They are open
  and must not be merged until they satisfy the current required checks.

## 8) Data and legal restrictions

- No raw third-party scraped or restricted data republication (LinkedIn, Glassdoor,
  InfoJobs, restricted Kaggle sources).
- Aggregation does not equal redistribution permission. `review_required` is the default.
- Synthetic/sampled values are not observed salaries and must remain labelled as such.
- Eurostat context is a purchasing-power proxy (GDP-per-capita ratio), not official PPP.
- Public salary benchmarks are not approved.
- The Docker image contains restricted data and must not be published.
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
  - Dependabot version updates configured in `.github/dependabot.yml`; no auto-merge.
- Open Dependabot alerts on `main` at this update: **97** (8 critical, 61 high, 27 moderate,
  1 low). Most are `uv.lock` alerts for Pillow (56) and GitPython (33), with urllib3 (3),
  anyio (2), starlette (2) and certifi (1). The open Dependabot PRs target these packages;
  triage, rebase and validation are pending. This is pre-existing security debt, not
  introduced by PR #4.
- Actions: https://github.com/juandelaf1/DataScope/actions

## 10) Upcoming milestones

- **P0.3.0 Engineering Operations** - merged as PR #4 (`982a92f`). Repository security
  settings and branch protection are verified. The hosting/deployment decision remains open
  as `#12`.
- **P0.3 Ingestion, Source Governance & Privacy** - unblocked. Start with the
  connector/source-registry audit (`#14`) and the permission gate (`#15`).
- **P0.4 Salary Analytics** - after the ingestion foundation is governed.
- **P0.5 DataScope Platform** - after defensible analytics exist.

## 11) Next recommended task

1. Create a clean worktree from the new `origin/main` (`982a92f`) and start
   **P0.3 Ingestion, Source Governance & Privacy** with issue `#14` (connector and
   source-registry audit), followed by `#15` (permission gate).
2. Keep `#12` (hosting/deployment decision) open until the data-rights review is complete.
3. Keep P0.4 Salary Analytics (`#22`-`#26`) and P0.5 Platform (`#27`-`#31`) blocked until
   the ingestion foundation is authorized and tested.
4. Update Dependabot PRs `#5`-`#13` (rebase) so they run the current required checks before
   any of them is merged.
5. Triage the 97 open Dependabot alerts on `main` (8 critical, 61 high). Prioritize the
   Pillow and GitPython upgrade PRs after rebasing and validating them.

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
