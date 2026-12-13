# Remote/Local Parity (P0.1.1)

Date: 2026-12-13

## Git
- Branch: p0-1-verified-claims-ci
- P0.1 branch HEAD: 4be068e (4be068e P0.1: fix packaging/CI sync, add verified claims generator, and proxy wording)
- Remote base (datascope/main): 66a5ece (66a5ece Sprint 0 audit: in-place evolution ADR, audits, and doc alignment)

## Remotes
`
anasfady	https://github.com/Anasfady/Pearsons_Four.git (fetch)
anasfady	https://github.com/Anasfady/Pearsons_Four.git (push)
datascope	https://github.com/juandelaf1/DataScope.git (fetch)
datascope	https://github.com/juandelaf1/DataScope.git (push)
origin	https://github.com/juandelaf1/Pearsons_Four.git (fetch)
origin	https://github.com/juandelaf1/Pearsons_Four.git (push)
`

## Published remotely vs local-only
- **Published on datascope/main (base):** up to commit 66a5ece (Sprint 0 audit/docs). Does NOT include the full local dbt/api/contracts/quarantine/guard/robots-check set as tracked published features.
- **Published on this PR branch only (not merged):** P0.1 commit(s) on p0-1-verified-claims-ci (verified-claims generator, proxy wording fixes, parity/semantics docs, pyproject CI fix).
- **Local-only / untracked or modified (not published):** many WIP files remain in working tree (dashboard, data, scripts, dbt full project files not committed on this branch, api, etc.). These must not be described as published.

## Requested paths presence (local working tree)
- api/: YES (local; not committed in this PR branch except none)
- contracts/: YES (local)
- dbt/: YES (dbt_project.yml=YES; local, not fully published)
- data/quarantine/: YES (local; must not be pushed as public data)
- scripts/guard_skillmatch_import.py: YES (local)
- scripts/robots_check.py: YES (local)

## CI/parity action
- Fixed pyproject.toml setuptools discovery (packages=[]) so uv sync can succeed.
- No dbt/API CI steps added until those paths are committed/published intentionally.
