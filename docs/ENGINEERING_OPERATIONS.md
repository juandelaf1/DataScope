# Engineering Operations (P0.3.0)

## CI
- Workflows: `.github/workflows/ci.yml` (lint, verified claims, pytest + JUnit/coverage artifacts, notebook parse, docker build smoke) and `.github/workflows/verified-claims.yml`.
- Triggers: PRs to `main` and pushes to `main` (verified-claims also keeps historical push trigger for `p0-1-verified-claims-ci`).
- Docker smoke build **does not publish** images. Dockerfile copies `data/`; do not publish images until data rights/safety and contents are reviewed.

## Dependency updates (Dependabot)
- Config: `.github/dependabot.yml`
- Ecosystems: `uv` (`/`), `github-actions` (`/`), `docker` (`/`), `docker-compose` (`/`), weekly.
- Policy: no auto-merge. Every Dependabot PR must pass CI + Verified Claims. Review changelog/lockfile (`uv.lock`) and compatibility before merge.

## Security settings (verify in GitHub UI/API)
Expected: Dependency graph enabled, Dependabot alerts enabled, Dependabot security updates enabled.
If not enabled / no permission: repo owner must enable in **Settings → Code security and analysis**. Do not claim enabled unless verified.

## Branch protection (main) — recommended required checks
Require PR before merge, require status checks to pass, prevent force-push/deletion.
Required checks (verify exact names in GitHub): `test (3.11)` and `verify-claims` (and optionally `docker-build-smoke`).
If permissions are insufficient, owner must configure in **Settings → Branches/Rulesets**.

## CD / deployment
Current: CI exists; Streamlit app + Dockerfile exist; GitHub Pages enabled for static demo/docs.
No production deployment configured in this phase.
Before any CD: decide hosting target, review data rights (Docker image includes `data/`), confirm secrets/permissions, and ensure no restricted salary data is published. Create/track deployment decision issue before implementation.