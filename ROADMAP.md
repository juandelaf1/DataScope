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
| P0.3.0 | Engineering Operations | CI, GitHub workflow, Dependabot, auditability and delivery discipline | In review: PR #4 open; repository settings partially verified |
| P0.3 | Ingestion, Source Governance & Privacy | Authorized, traceable, privacy-aware ingestion foundation | Planned; blocked until PR #4 is merged |
| P0.4 | Salary Analytics | Defensible salary metrics, canonical model and eligibility rules | Planned; not started |
| P0.5 | DataScope Platform | Interactive dashboards and analytical experience on validated data | Planned; not started |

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

### P0.3.0 - Engineering Operations (in review / repository settings)
Goal: traceable, auditable and reproducible delivery workflow.
- Agent startup and completion protocol.
- Authoritative project status document.
- CI reports (JUnit XML, coverage XML) and Docker build smoke validation without publishing.
- Dependabot version updates and security settings verification.
- Main branch protection and required checks.
- Hosting and deployment decision recorded before any CD work.

### P0.3 - Ingestion, Source Governance & Privacy (next functional phase)
Goal: authorized, traceable and privacy-aware ingestion. No bulk collection.
- Audit existing connectors, loaders and source registry.
- Per-operation permission gate before any network request or persistence.
- Connector interface for official APIs and authorized downloads.
- Separate audit of the local `RASPAL_SCRAPER` project and the `raspal` Python package.
- Field minimization, PII sanitization and aggregate anonymization controls.
- Ingestion lineage, sanitized logging, contract validation and quarantine rules.
- Manual, permission-gated ingestion automation only.

### P0.4 - Salary Analytics (planned)
Goal: defensible salary analytics from eligible evidence only.
- Salary metrics and analytical methodology.
- Canonical analytical salary dataset/model.
- Role and seniority salary analysis.
- Geographic comparison only when evidence is sufficient.
- Sample quality and benchmark eligibility reporting.

### P0.5 - DataScope Platform (planned)
Goal: interactive platform on validated analytics.
- Market Overview dashboard.
- Salary Explorer.
- Role Comparison.
- Geographic Intelligence when data permits.
- Data & Methodology interface.
- Interactive filters, drill-down and visualization.

## Backlog

Issues are created from this backlog once GitHub Issues is enabled. Issue bodies
contain objective, context, scope, exclusions, acceptance criteria, dependencies and
priority. Replace `TBD` with the real issue number after creation.

| Issue | Milestone | Title | Priority |
|---|---|---|---|
| TBD | P0.3.0 Engineering Operations | Verify Dependabot alerts and security updates | P1 |
| TBD | P0.3.0 Engineering Operations | Configure main branch protection and required checks | P1 |
| TBD | P0.3.0 Engineering Operations | Decide DataScope platform hosting and deployment strategy | P2 |
| TBD | P0.3 Ingestion, Source Governance & Privacy | Audit existing ingestion connectors, scripts and source registry | P0 |
| TBD | P0.3 Ingestion, Source Governance & Privacy | Implement source permission gate and per-operation permissions | P0 |
| TBD | P0.3 Ingestion, Source Governance & Privacy | Define connector interface and authorized access strategy | P0 |
| TBD | P0.3 Ingestion, Source Governance & Privacy | Audit the local RASPAL_SCRAPER project | P0 |
| TBD | P0.3 Ingestion, Source Governance & Privacy | Audit the optional `raspal` Python package | P0 |
| TBD | P0.3 Ingestion, Source Governance & Privacy | Implement minimization, sanitization and aggregate protection controls | P0 |
| TBD | P0.3 Ingestion, Source Governance & Privacy | Add ingestion lineage, sanitized logging, contract validation and quarantine | P0 |
| TBD | P0.3 Ingestion, Source Governance & Privacy | Add manual, permission-gated ingestion automation | P1 |
| TBD | P0.4 Salary Analytics | Define salary metrics and analytical methodology | P0 |
| TBD | P0.4 Salary Analytics | Build canonical analytical salary dataset/model | P0 |
| TBD | P0.4 Salary Analytics | Role and seniority salary analysis | P1 |
| TBD | P0.4 Salary Analytics | Geographic salary comparison when evidence permits | P2 |
| TBD | P0.4 Salary Analytics | Sample quality and benchmark eligibility reporting | P1 |
| TBD | P0.5 DataScope Platform | Market Overview dashboard | P1 |
| TBD | P0.5 DataScope Platform | Salary Explorer | P1 |
| TBD | P0.5 DataScope Platform | Role Comparison | P2 |
| TBD | P0.5 DataScope Platform | Geographic Intelligence when data permits | P2 |
| TBD | P0.5 DataScope Platform | Data & Methodology interface | P1 |

## Rules
- No task is complete by documentation alone; verify implementation and tests.
- Never present open-PR or branch-only work as merged in `main`.
- No manual test-count or dataset-size KPIs.
- No public salary benchmark from ineligible evidence.
- No restricted-data publication or Docker image publication in this phase.
