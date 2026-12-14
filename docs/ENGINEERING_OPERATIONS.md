# Engineering Operations - P0.3.0

This document records the engineering workflow, CI, dependency automation and repository
settings for DataScope. It must describe verified state, not aspirations.

## CI workflows

- `.github/workflows/ci.yml`:
  - Triggers: pull requests targeting `main` and pushes to `main`.
  - Permissions: `contents: read`.
  - Concurrency: one run per workflow/ref, with cancellation of superseded runs.
  - Test job: Python 3.11, `uv sync`, Ruff, verified-claims check, full pytest suite,
    JUnit XML and coverage XML reports, notebook parsing.
  - Test reports are uploaded as GitHub Actions artifacts on success and failure.
  - Docker job: build-only smoke test. It never pushes or publishes an image.
- `.github/workflows/verified-claims.yml`:
  - Triggers: pull requests targeting `main` and pushes to `main` (plus the historical
    `p0-1-verified-claims-ci` push trigger kept for compatibility).
  - Permissions, concurrency and timeout are aligned with the main CI workflow.

### Stable check names

After the check-name correction, the expected check contexts are:

- `test (3.11)`
- `verify-claims`
- `docker-build-smoke`

The previous `test (3.11) (3.11)` duplication was caused by an explicit job name that
already contained the matrix value. The matrix was removed because the project supports
one Python version (3.11). Verify the names on a real PR run before using them in branch
protection.

## Docker build smoke audit

- `Dockerfile` copies `dashboard/`, `data/` and `README.md` into the image and starts the
  Streamlit app.
- `data/` includes restricted/derived LinkedIn CSVs and internal working datasets needed by
  the dashboard. The image therefore contains restricted data and **must not be published**.
- The smoke test runs on an ephemeral GitHub runner and does not upload or publish the image.
  It is a build validation, not a distribution mechanism.
- `.dockerignore` excludes local environments, caches, local-only migration outputs,
  reports, notebooks, tests, scripts and secrets. `data/` is intentionally kept because the
  application needs it; publishing the resulting image is prohibited until rights review.
- No Docker Hub push, registry login or CD workflow exists in this phase.

## Dependency updates (Dependabot version updates)

- Config: `.github/dependabot.yml`.
- Ecosystems verified as supported by GitHub:
  - `uv` at `/` (Python dependencies and `uv.lock`).
  - `github-actions` at `/`.
  - `docker` at `/` (Dockerfile base image).
  - `docker-compose` at `/` (`docker-compose.yml` exists).
- Schedule: weekly. PR limits: 5 for uv/actions, 3 for Docker/Compose.
- Minor and patch updates are grouped for uv and GitHub Actions.
- Auto-merge is **not** enabled. Every dependency PR must pass CI and Verified Claims.
- Review the changelog, compatibility and `uv.lock` diff before merging.

Dependabot version updates are different from Dependabot security alerts and security
updates. The latter are repository security settings and must be verified separately.

## Security settings

Verified on 2026-12-14 through the GitHub API:

- Dependabot alerts: enabled (`GET /repos/.../vulnerability-alerts` returns HTTP 204).
- Dependabot security updates: enabled (`GET /repos/.../automated-security-fixes` returns
  `{"enabled": true, "paused": false}`).
- Dependency graph: available and required for alerts. The SBOM REST endpoint returned 404
  at check time; this is recorded as an API limitation, not as a security failure.
- Dependabot version updates: configured in `.github/dependabot.yml`; no auto-merge.

Do not claim a setting is enabled unless it was verified through the API or the GitHub UI.
If the agent lacks permissions, the owner must enable the setting manually.

## Branch protection for `main`

Configured and verified on 2026-12-14 through the GitHub API:

- Pull request required before merging.
- Required checks: `test (3.11)`, `verify-claims`, `docker-build-smoke` (exact names
  verified on PR #4).
- Force pushes blocked.
- Branch deletion blocked.
- Required approving reviews: 0 (single-owner repository; no second-person approval).
- Admins are subject to the protection.

Verify the exact check names on a real PR before changing protection. Do not configure a
required check whose name does not exist, or merges will be blocked. If a workflow job name
changes, update branch protection in the same change.

## CD and deployment

Current state: CI exists; a Streamlit app and Dockerfile exist; GitHub Pages is enabled for
the static site. No production deployment or CD workflow exists.

Before any CD or image publication:

1. Decide the hosting target (recorded as a GitHub Issue).
2. Review the Docker build context and the rights status of every file copied into the image.
3. Confirm that no restricted salary data is published.
4. Confirm required secrets and least-privilege permissions.
5. Obtain explicit approval for the publication and hosting target.

Until then, do not publish images or deploy restricted data.
