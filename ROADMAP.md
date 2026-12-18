# ROADMAP - DataScope

> **Product:** DataScope - Tech Salary & Labour Market Intelligence (Spain-first, multi-market by design)
> **Owner:** Juan de la Fuente ([@juandelaf1](https://github.com/juandelaf1))
> **Status source of truth:** [`docs/PROJECT_STATUS.md`](docs/PROJECT_STATUS.md)

This roadmap defines the agreed phase sequence and planned work. For the verified
current state, open PRs, CI results and blockers, use `docs/PROJECT_STATUS.md`.

## Agreed phase sequence

| Phase | Name | Objective | Current state |
|---|---|---|---|
| P0.1 | Verified Claims & Release Integrity | Ensure published claims are reproducible and traceable | Completed and merged in `main` |
| P0.2 | Spain Data Foundation | Contracts, evidence semantics, source governance and data quality for Spain | Completed and merged in `main` |
| P0.3.0 | Engineering Operations | CI, GitHub workflow, Dependabot, auditability and delivery discipline | Merged in `main` (PR #4, `982a92f`); hosting decision `#12` recorded in ADR-0004, closed via PR #40 |
| P0.3 | Ingestion, Source Governance & Privacy | Authorized, traceable, privacy-aware ingestion foundation | Foundation implemented/merged (#14-#21); no real source authorized |
| P0.4 | Salary Analytics | Defensible salary metrics, canonical model and eligibility rules | Implemented/merged (PR #40); no eligible dataset in repo yet |
| P0.5 | DataScope Platform | Interactive dashboards and analytical experience on validated data | Implemented/merged (PR #40); pages show no-data state until an eligible dataset exists |

P0.3.0 is a cross-cutting engineering phase, not a functional data or product phase.
It must not be presented as P0.3, P0.4 or P0.5.

## Milestone detail

### P0.1 - Verified Claims & Release Integrity (completed)
- Reproducible verified-claims artifacts and CI check.
- Public claims reconciled with evidence and provenance rules.
- No raw restricted-data republication introduced by the claims process.

### P0.2 - Spain Data Foundation (completed)
- Canonical evidence semantics and salary observation contract.
- Source registry and conservative publication statuses.
- Role taxonomy correction (Analytics Engineer distinct from Data Analyst).
- Eurostat GDP-per-capita ratio documented as a purchasing-power proxy, not official PPP.
- Salary contract validator, reproducible Spain profiling and conservative historical
  evidence migration (local outputs only).

### P0.3.0 - Engineering Operations (merged)
Goal: traceable, auditable and reproducible delivery workflow.
- Agent startup and completion protocol.
- Authoritative project status document.
- CI reports (JUnit XML, coverage XML) and Docker build smoke validation without publishing.
- Dependabot version updates, alerts and security updates verified.
- Main branch protection with required checks verified.
- Merged as PR #4 (merge commit `982a92f`).
- Hosting and deployment decision still open (`#12`).
- Post-merge hardening (PR #32, PR #34): `uv.lock` refreshed with the unaudited scraping
  extra removed; Dependabot switched to monthly (limit 3/ecosystem, minor/patch grouped,
  majors separate, no auto-merge); Docker data inclusion restricted to an approved-data
  allowlist. Open Dependabot PRs are recreated with minimal target-only locks and merged
  individually after required checks pass.

### P0.3 - Ingestion, Source Governance & Privacy (foundation implemented/merged)
Goal: authorized, traceable and privacy-aware ingestion. No bulk collection.
- Existing connectors, scripts and source registry audited (`#14`, merged in PR #33;
  `docs/ingestion/INGESTION_AUDIT.md`).
- Per-operation permission gate before any network request or persistence (`#15`,
  merged in PR #37 with legacy path guards and tests).
- Current-tree containment of restricted/unapproved datasets and derivatives (merged in
  PR #37; history rewrite remains owner-approved work).
- Connector interface for official APIs and authorized downloads (`#16`, merged in
  PR #38; no real connector registered).
- Separate read-only audit of the local `RASPAL_SCRAPER` project and the `raspal` Python
  package (`#17`, `#18`, merged in PR #38).
- Field minimization, PII sanitization and aggregate anonymization controls (`#19`,
  merged in PR #38).
- Ingestion lineage, sanitized logging, contract validation and quarantine rules (`#20`,
  merged in PR #38).
- Manual, permission-gated ingestion automation only (`#21`, merged in PR #38 as a
  dry-run workflow; no schedule, secrets or publication).

### P0.4 - Salary Analytics (implemented/merged PR #40; data-gated)
Goal: defensible salary analytics from eligible evidence only.
Implemented in `scripts/analytics/salary_analytics.py` with tests and
`docs/analytics/SALARY_ANALYTICS_METHODOLOGY.md`:
- Salary metrics and analytical methodology (`#22`).
- Canonical analytical salary dataset/model (`#23`).
- Role and seniority salary analysis (`#24`).
- Geographic comparison only when evidence meets the minimum group threshold (`#25`).
- Sample quality and benchmark eligibility reporting (`#26`).
No eligible approved salary dataset exists in the repo yet, so no public benchmark
is produced; ineligible/synthetic/unknown rows are excluded with recorded reasons.

### P0.5 - DataScope Platform (implemented/merged PR #40; data-gated)
Goal: interactive platform on validated analytics.
Implemented as Streamlit pages `07`-`11` backed by `dashboard/analytics_views.py`:
- Market Overview dashboard (`#27`).
- Salary Explorer (`#28`).
- Role Comparison (`#29`).
- Geographic Intelligence when data permits (`#30`).
- Data & Methodology interface (`#31`).
Pages read `data/analytics/canonical_salaries.csv` (or
`DATASCOPE_ANALYTICAL_DATASET`) and render an explicit no-data state until an
eligible dataset exists. Hosting/deployment decision recorded in
`docs/decisions/ADR-0004-hosting-and-deployment.md` (#12): GitHub Pages static
site as the single public home; no CD or image publication in this phase.

## Backlog

GitHub Issues is enabled. Milestones and the initial backlog were created on
2026-12-14. Each issue contains objective, context, scope, exclusions, acceptance criteria,
dependencies, priority and milestone.

| Issue | Milestone | Title | Priority |
|---|---|---|---|
| [#9](https://github.com/juandelaf1/DataScope/issues/9) (closed) | P0.3.0 Engineering Operations | Verify Dependabot alerts and security updates | P1 |
| [#11](https://github.com/juandelaf1/DataScope/issues/11) (closed) | P0.3.0 Engineering Operations | Configure main branch protection and required checks | P1 |
| [#12](https://github.com/juandelaf1/DataScope/issues/12) (closed) | P0.3.0 Engineering Operations | Decide DataScope platform hosting and deployment strategy | P2 |
| [#14](https://github.com/juandelaf1/DataScope/issues/14) (closed) | P0.3 Ingestion, Source Governance & Privacy | Audit existing ingestion connectors, scripts and source registry | P0 |
| [#15](https://github.com/juandelaf1/DataScope/issues/15) (closed) | P0.3 Ingestion, Source Governance & Privacy | Implement source permission gate and per-operation permissions | P0 |
| [#16](https://github.com/juandelaf1/DataScope/issues/16) (closed) | P0.3 Ingestion, Source Governance & Privacy | Define connector interface and authorized access strategy | P0 |
| [#17](https://github.com/juandelaf1/DataScope/issues/17) (closed) | P0.3 Ingestion, Source Governance & Privacy | Audit the local RASPAL_SCRAPER project | P0 |
| [#18](https://github.com/juandelaf1/DataScope/issues/18) (closed) | P0.3 Ingestion, Source Governance & Privacy | Audit the optional `raspal` Python package | P0 |
| [#19](https://github.com/juandelaf1/DataScope/issues/19) (closed) | P0.3 Ingestion, Source Governance & Privacy | Implement minimization, sanitization and aggregate protection controls | P0 |
| [#20](https://github.com/juandelaf1/DataScope/issues/20) (closed) | P0.3 Ingestion, Source Governance & Privacy | Add ingestion lineage, sanitized logging, contract validation and quarantine | P0 |
| [#21](https://github.com/juandelaf1/DataScope/issues/21) (closed) | P0.3 Ingestion, Source Governance & Privacy | Add manual, permission-gated ingestion automation | P1 |
| [#22](https://github.com/juandelaf1/DataScope/issues/22) (closed) | P0.4 Salary Analytics | Define salary metrics and analytical methodology | P0 |
| [#23](https://github.com/juandelaf1/DataScope/issues/23) (closed) | P0.4 Salary Analytics | Build canonical analytical salary dataset/model | P0 |
| [#24](https://github.com/juandelaf1/DataScope/issues/24) (closed) | P0.4 Salary Analytics | Role and seniority salary analysis | P1 |
| [#25](https://github.com/juandelaf1/DataScope/issues/25) (closed) | P0.4 Salary Analytics | Geographic salary comparison when evidence permits | P2 |
| [#26](https://github.com/juandelaf1/DataScope/issues/26) (closed) | P0.4 Salary Analytics | Sample quality and benchmark eligibility reporting | P1 |
| [#27](https://github.com/juandelaf1/DataScope/issues/27) (closed) | P0.5 DataScope Platform | Market Overview dashboard | P1 |
| [#28](https://github.com/juandelaf1/DataScope/issues/28) (closed) | P0.5 DataScope Platform | Salary Explorer | P1 |
| [#29](https://github.com/juandelaf1/DataScope/issues/29) (closed) | P0.5 DataScope Platform | Role Comparison | P2 |
| [#30](https://github.com/juandelaf1/DataScope/issues/30) (closed) | P0.5 DataScope Platform | Geographic Intelligence when data permits | P2 |
| [#31](https://github.com/juandelaf1/DataScope/issues/31) (closed) | P0.5 DataScope Platform | Data & Methodology interface | P1 |

## Rules
- No task is complete by documentation alone; verify implementation and tests.
- Never present open-PR or branch-only work as merged in `main`.
- No manual test-count or dataset-size KPIs.
- No public salary benchmark from ineligible evidence.
- No restricted-data publication or Docker image publication in this phase.
