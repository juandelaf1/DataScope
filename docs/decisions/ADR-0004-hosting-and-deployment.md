# ADR-0004 - Hosting and Deployment Strategy

- Status: Accepted (owner decision, 2026-12-18)
- Date: 2026-12-18
- Deciders: Juan de la Fuente
- Issue: #12 (P0.3.0 Engineering Operations)

## Context

CI exists. A Streamlit application, a Dockerfile and a docker-compose file exist.
GitHub Pages is enabled for the static site. No CD workflow or production deployment
exists. Historically the Docker context included restricted/derived datasets; it now
copies only an explicit allowlist (Eurostat context data and the source registry)
and must not be published until the data-rights review is complete.

The owner also wants a single home for all of his projects. At account level this is
achievable: one GitHub account can host every repository, and a single GitHub Pages
index can link to each project (this repository's Pages site is that entry point for
DataScope). Extending that index to the other projects is future work in those
repositories, not something this decision claims as done.

## Decision

1. **Single public home: GitHub.** All projects live under the owner's GitHub
   account. Public, data-free artefacts (the static portfolio site) are served from
   GitHub Pages (`https://juandelaf1.github.io/DataScope/` and its map page).
2. **Streamlit dashboard: local/internal for now.** It runs locally or in an
   ephemeral CI smoke context. No production Streamlit deployment until the
   data-rights review approves exactly which data the deployed artefact may contain.
3. **Docker image: never published in this phase.** Build-only smoke validation.
   Publication requires, as prerequisites: completed rights review of every copied
   file, an approved hosting target, least-privilege registry credentials, and
   explicit owner approval.
4. **No CD workflow is added by this decision.** A follow-up implementation issue is
   created only after the owner approves a concrete deployment, per issue #12 scope.

## Data-rights constraints for any future deployed artefact

- Only allowlisted, approved data (Eurostat aggregated context, source registry)
  may enter a public artefact. `review_required`, `restricted`, synthetic-as-observed
  and unknown-source data are excluded by construction (permission gate #15,
  containment checks, Docker allowlist).
- Aggregation does not equal redistribution permission.
- Public salary benchmarks remain unapproved until eligible approved evidence exists
  (P0.4 eligibility rules).

## Secrets, permissions, rollback, monitoring (for any future CD)

- Secrets: none today. Future CD would use repository/environment secrets with
  least-privilege scope (registry push token only, no write access to `main`).
- Permissions: workflows run with `contents: read` unless a job proves it needs
  more; branch protection on `main` stays as verified (required checks, no force
  push, no deletion).
- Rollback: Pages deploys from branch content, so rollback is a revert commit;
  Docker rollback would be redeploying the previous tagged digest (no digest exists
  today because no image is published).
- Monitoring: GitHub Actions run status, Dependabot alerts (re-counted after
  dependency changes), and CodeQL. No uptime monitoring exists today; adding one is
  part of any future deployment issue.

## Consequences

- Public showcase stays available at zero hosting cost with no restricted data.
- Interactive deployment is deferred, not abandoned: the path (Pages now, approved
  deployment later) is documented and gated by the rights review.
- A single-place project index is possible on GitHub Pages and should be built once,
  linking each project repository, rather than by merging projects into one repo.

## Follow-up

- Owner approval recorded here closes the decision part of #12.
- A deployment implementation issue is created only when the owner approves
  deploying beyond the static Pages site.
