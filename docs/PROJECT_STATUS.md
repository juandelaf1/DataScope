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
- Verified `origin/main` HEAD at this update: `080d7f54cdd398476f770ee0f1da85df8e6eba50`
  (merge of PR #3: P0.2/P0.2.1 Spain data foundation closure).
- `main` is not updated with any PR #4 commit. PR #4 is open and unmerged.

## 3) Completed phases (merged in `main`)

- **P0.1 / P0.1.3 / P0.1.4** - Verified claims and release integrity:
  reproducible verified-claims generator, CI check and public-claims reconciliation
  (PR #1, merge `74f367d`).
- **P0.2 / P0.2.1** - Spain data foundation closure:
  canonical evidence semantics/contract, source registry and governance, role taxonomy
  correction (Analytics Engineer), Eurostat purchasing-power proxy semantics, salary
  contract validator, reproducible Spain profiling and conservative historical evidence
  migration with local-only outputs (PR #3, merge `080d7f5`).

## 4) Open PR: #4 (P0.3.0 Engineering Operations)

- URL: https://github.com/juandelaf1/DataScope/pull/4
- Base: `main`; head: `p0-3-0-github-engineering-operations`.
- State: **open, not merged, mergeable (clean)**.
- Current head SHA: see PR #4 (it changes on every push). The last settings/backlog
  verification commit was `d93a39f9dfc47e7e8ac843f4802ad0d089a45f3c`.
- Published commits:
  - `32747dde2248018e6b63ec0497e69e7231913002`
  - `3af1d3360c43302b48b6359700e6f471d8c3a691`
  - `0f89f0c` - correct phase sequence, status and agent guide
  - `947b1ad` - fix CI check name and harden Docker build context
  - `704e494` - align README with product identity and local-only Docker
  - `8f30559` - record verified GitHub settings and backlog
  - `d93a39f` - update PR status with final head and checks
- Last verified checks (run `49185748879` / `49185748840`):
  - `test (3.11)` - pass - https://github.com/juandelaf1/DataScope/actions/runs/49185748879/job/151308873876
  - `verify-claims` - pass - https://github.com/juandelaf1/DataScope/actions/runs/49185748840/job/151308873037
  - `docker-build-smoke` - pass - https://github.com/juandelaf1/DataScope/actions/runs/49185748879/job/151308873409

### What exists in PR #4 but not in `main`
- `AGENTS.md` agent operating protocol.
- `docs/PROJECT_STATUS.md` (this document).
- Updated `ROADMAP.md` with the agreed phase sequence.
- `docs/ENGINEERING_OPERATIONS.md`.
- `.github/dependabot.yml`.
- CI workflow updates: permissions, concurrency, timeout, JUnit/coverage artifacts,
  Docker build smoke test and check-name correction.
- Verified-claims workflow hardening (permissions, concurrency, timeout).

Nothing in PR #4 should be treated as merged until the PR is merged into `main`.

## 5) Current implementation status

| Capability | Status | Notes |
|---|---|---|
| Verified-claims generator + CI check | Implemented / Tested / Validated | `scripts/reporting/build_verified_claims.py --check` runs in CI. |
| Spain source registry + evidence semantics/contract | Implemented / Validated in docs and tests | Conservative statuses; `review_required` default. |
| Role taxonomy normalization | Implemented / Tested | Analytics Engineer distinct from Data Analyst (ADR P0.2-001). |
| Eurostat purchasing-power proxy context | Implemented (proxy) | GDP-per-capita ratio; **not** official PPP. |
| Spain profiling + conservative migration scripts | Implemented / Tested | Migration outputs stay local (`.local/`, gitignored). |
| CI: ruff, verified claims, pytest, coverage, JUnit, notebooks | Implemented / Validated | Reports uploaded on success and failure. |
| Docker build smoke test | Implemented / Validated (PR #4) | Builds only; never publishes an image. |
| Agent auditability / project status | Implemented in PR #4 | Not yet merged in `main`. |
| Public salary benchmarks | **Blocked / not approved** | No eligible approved observed evidence; synthetic, unknown and restricted evidence cannot be approved. |
| P0.3 Ingestion, Source Governance & Privacy | **Planned / blocked** | Must start after PR #4 is merged. |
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
- Branch protection, Dependabot alerts and security updates require repository settings
  and must be verified, not assumed.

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

- Workflows on `main`: `CI` and `Verified Claims`.
- Workflows in PR #4: `CI` (test, verified claims, coverage/JUnit artifacts, notebook
  parsing, Docker build smoke) and `Verified Claims`.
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
- Actions: https://github.com/juandelaf1/DataScope/actions

## 10) Upcoming milestones

- **P0.3.0 Engineering Operations** - finish PR #4, verify repository security settings,
  configure branch protection and decide the future hosting/deployment strategy.
- **P0.3 Ingestion, Source Governance & Privacy** - next functional phase after PR #4 is
  merged. Start with the connector/source-registry audit and the permission gate.
- **P0.4 Salary Analytics** - after the ingestion foundation is governed.
- **P0.5 DataScope Platform** - after defensible analytics exist.

## 11) Next recommended task

1. Review and merge PR #4 into `main` (manual owner decision; the agent must not merge it
   automatically).
2. After merge, create a clean worktree from the new `origin/main` and start
   **P0.3 Ingestion, Source Governance & Privacy** with issue `#14` (connector and
   source-registry audit), followed by `#15` (permission gate).
3. Keep `#12` (hosting/deployment decision) open until the data-rights review is complete.
4. Keep P0.4 Salary Analytics (`#22`-`#26`) and P0.5 Platform (`#27`-`#31`) blocked until
   the ingestion foundation is authorized and tested.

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
