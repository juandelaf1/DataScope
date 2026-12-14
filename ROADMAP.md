# ROADMAP — DataScope

> **Product:** DataScope — Tech Salary & Labour Market Intelligence (Spain-first, multi-market by design)
> **Owner:** Juan de la Fuente ([@juandelaf1](https://github.com/juandelaf1))
> **Status source of truth:** [`docs/PROJECT_STATUS.md`](docs/PROJECT_STATUS.md)

This roadmap shows milestones and planned work. For current verified implementation/CI/blockers, use `docs/PROJECT_STATUS.md`.

## Milestones

### ✅ P0.1 — Verified claims & release integrity (completed, merged to main)
- Reproducible verified-claims artifacts and CI checks.
- Public claims reconciled with evidence/provenance rules (no raw restricted-data republication).

### ✅ P0.2 — Spain data foundation (completed, merged to main)
- Canonical evidence semantics/contract and source governance.
- Role taxonomy correction (Analytics Engineer distinct) + Eurostat proxy semantics (not official PPP).
- Salary contract validator, reproducible Spain profiling, conservative historical evidence migration (local outputs only).

### 🟡 P0.3 — Salary Analytics (next)
Goal: produce defensible, explainable salary analytics from eligible evidence only.
- Define salary metrics and analytical methodology.
- Build canonical analytical salary dataset/model.
- Role and seniority salary analysis.
- Geographic salary comparison (only when data permits).
- Sample quality / benchmark eligibility reporting.

### 🟡 P0.4 — DataScope Platform
Goal: interactive dashboard/platform for exploring validated salary intelligence.
- Market Overview dashboard.
- Salary Explorer.
- Role Comparison.
- Data & Methodology interface.

### 🟡 Engineering Operations
Goal: traceable, auditable delivery workflow.
- GitHub Issues/labels/milestones backlog (blocked until Issues enabled).
- CI test/coverage reporting and Docker smoke validation.
- Dependabot + security settings verification.
- Main branch protection / required checks.
- CD/deployment target decision (no restricted-data publishing).

## Backlog (create as GitHub Issues when enabled)

> GitHub Issues are currently disabled in the repo settings; create these issues after enablement and replace `TBD` with issue IDs.

| ID | Milestone | Title | Priority |
|---|---|---|---|
| TBD | Engineering Operations | GitHub project workflow and agent auditability | P0 |
| TBD | Engineering Operations | CI test and coverage reporting | P1 |
| TBD | Engineering Operations | Docker build validation (safe, no publish) | P1 |
| TBD | Engineering Operations | Dependabot and dependency security settings | P1 |
| TBD | Engineering Operations | Main branch protection and required checks | P1 |
| TBD | Engineering Operations | Define DataScope platform hosting and deployment strategy | P2 |
| TBD | P0.3 Salary Analytics | Define salary metrics and analytical methodology | P0 |
| TBD | P0.3 Salary Analytics | Build canonical analytical salary dataset/model | P0 |
| TBD | P0.3 Salary Analytics | Role and seniority salary analysis | P1 |
| TBD | P0.3 Salary Analytics | Geographic salary comparison (when data permits) | P2 |
| TBD | P0.3 Salary Analytics | Sample quality and benchmark eligibility reporting | P1 |
| TBD | P0.4 DataScope Platform | Market Overview dashboard | P1 |
| TBD | P0.4 DataScope Platform | Salary Explorer | P1 |
| TBD | P0.4 DataScope Platform | Role Comparison | P2 |
| TBD | P0.4 DataScope Platform | Data & Methodology interface | P1 |

## Rules
- No task is complete by documentation alone; verify implementation/tests.
- No manual test-count or dataset-size KPIs.
- No public salary benchmark from ineligible evidence.