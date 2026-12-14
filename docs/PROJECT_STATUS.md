# Project Status — DataScope

> Authoritative current-state document. Update after every completed task/PR merge.  
> Last updated: 2026-12-14 (UTC context of last update).

## 1) Product purpose and boundaries
**DataScope — Tech Salary & Labour Market Intelligence** (Spain-first, multi-market by design).

**In scope:** collect/prepare/analyze/visualize salary and labour-market information (tech roles, Spain first), with reproducible ETL/analytics/quality/governance and an interactive dashboard/platform.
**Out of scope (current):** ATS, job portal, candidate/CV repository, matching engine, employer intelligence productization, new country connectors beyond Spain-first foundation, production deployment with restricted data.

## 2) Current verified main
- Remote: `juandelaf1/DataScope`
- Default branch: `main`
- Verified `origin/main` HEAD at this update: `080d7f54cdd398476f770ee0f1da85df8e6eba50` (PR #3 merged: P0.2/P0.2.1 Spain data foundation closure)

## 3) Completed phases (merged in main)
- **P0.1 / P0.1.3 / P0.1.4**: CI/verified-claims reproducibility + public-claims/release-integrity reconciliation (PR #1, merge `74f367d`).
- **P0.2 / P0.2.1**: Spain data foundation closure — canonical evidence semantics/contract, source governance/registry, taxonomy fix (Analytics Engineer), Eurostat proxy semantics, salary contract validator, reproducible Spain profiling, conservative historical evidence migration (local-output only), CI pass (PR #3, merge `080d7f5`).

## 4) Current implementation status
| Capability | Status | Notes |
|---|---|---|
| Verified-claims generator + CI check | Implemented/Tested/Validated | `scripts/reporting/build_verified_claims.py --check` in CI. |
| Spain source registry + evidence semantics/contract | Implemented/Validated (docs+tests) | Conservative; review_required defaults. |
| Role taxonomy normalization | Implemented/Tested | Analytics Engineer distinct from Data Analyst (ADR). |
| Eurostat purchasing-power proxy context | Implemented (proxy) | GDP-per-capita ratio proxy, **not official PPP**. |
| Spain profiling + conservative migration scripts | Implemented/Tested | Migration outputs local-only; no restricted migrated CSV committed. |
| Public salary benchmarks | **Blocked/Not approved** | No eligible approved observed evidence; synthetic/unknown/restricted cannot be approved. |
| P0.3 Salary analytics models/metrics | Planned | Next phase. |
| P0.4 Interactive DataScope platform/dashboards | Planned | After P0.3 foundations. |
| CD/production deployment | Blocked (decision required) | No approved target; Docker image contains `data/` and must not be published until rights/safety reviewed. |

## 5) Open PRs / branches
- No open PR at time of this update (verify with `gh pr list --repo juandelaf1/DataScope`).
- Main worktree may contain unrelated local WIP; do not treat as merged.

## 6) GitHub Issues / backlog
- **Issues feature:** DISABLED on repository (`has_issues=false`) at time of check. Issue/milestone creation blocked until owner enables Settings → General → Features → Issues.
- Backlog to create once enabled (tracked here until then): see `ROADMAP.md` "Backlog (create as GitHub Issues when enabled)".

## 7) Known technical limitations
- Historical committed Spain/global CSVs lack full canonical evidence/governance columns (migration script exists; outputs local-only).
- 109 heuristic duplicate-key rows flagged in Spain unified dataset (not confirmed duplicates; no deletion).
- Gross/net, original currency/period, source record IDs not fully recoverable for some historical rows.
- Workflows/Dependabot require GitHub settings/permissions for full enforcement (branch protection, security alerts).

## 8) Data and legal restrictions
- No raw third-party scraped/restricted data republication (LinkedIn/Glassdoor/InfoJobs/Kaggle restricted sources).
- Aggregation != redistribution permission. `review_required` default.
- Synthetic/sampled values are not observed salaries.
- Eurostat context is purchasing-power proxy (GDP-per-capita ratio), not official PPP.
- Public salary benchmarks: not approved.

## 9) CI status
- Workflows on `main`: `CI` (`.github/workflows/ci.yml`) and `Verified Claims` (`.github/workflows/verified-claims.yml`).
- Latest verified PR checks (PR #3): CI/test pass, verify-claims pass.
- Verify current status: https://github.com/juandelaf1/DataScope/actions

## 10) Upcoming milestones (planned)
- **P0.3 — Salary Analytics**: metrics/methodology, canonical analytical salary model, role/seniority/location analysis, quality/eligibility reporting.
- **P0.4 — DataScope Platform**: Market Overview, Salary Explorer, Role Comparison, Data & Methodology UI.
- **Engineering Operations**: issue backlog/labels, CI reports, Docker smoke validation, Dependabot/security, branch protection, CD decision.

## 11) Next recommended task
1. **Owner action (blocker):** enable GitHub Issues in repo settings.
2. Then create labels/milestones/issues from `ROADMAP.md` backlog and start **P0.3.0 Engineering Operations** / first P0.3 analytics issue (metrics + methodology) once backlog exists.
3. Technical next step after ops: P0.3 salary metrics & analytical methodology (eligible evidence only). ملف