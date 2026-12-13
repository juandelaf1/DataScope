# ADR-0003 — In-place Product Evolution (No New Repo)

- Status: Accepted
- Date: 2026-12-13
- Deciders: Juan de la Fuente

## Context
DataScope was inspected as a public GitHub repo (`juandelaf1/DataScope`) marked as a fork of an earlier academic project (`Pearsons_Four` / Anasfady). The kickstart pack initially recommended creating a new clean repo (`DataScope-Platform`). During this session the project already gained public identity and external links: GitHub Pages demo, Kaggle dataset, Kaggle notebook, and portfolio links.

## Decision
Continue evolving **in place** on `https://github.com/juandelaf1/DataScope`.

- No new repository.
- No Git history rewrite/migration.
- No breaking GitHub Pages/Kaggle/portfolio links without a transition plan.
- No deletion of required attribution or MIT/license notices.
- Clean branding/architecture/documentation progressively; keep academic origin documented briefly and transparently.

## Consequences
### Positive
- Preserves working public links and momentum.
- Avoids duplicate migration effort.
- Keeps commit history/evidence.

### Negative / Risks
- Fork metadata and historical naming remain in git history.
- Requires disciplined cleanup of contradictory docs/claims.

## Follow-up
- Sprint 0 audit (this ADR).
- Update contradictory kickstart docs to reflect in-place evolution.
- Consider `Leave fork network` only later, after backup/review of metadata impacts.
