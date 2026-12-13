# Remote/Local Parity (P0.1)

Date: 2026-12-13

## Git
- Branch: p0-1-verified-claims-ci
- HEAD: 66a5ece
- Last commit: 66a5ece Sprint 0 audit: in-place evolution ADR, audits, and doc alignment

## Remotes
`
anasfady	https://github.com/Anasfady/Pearsons_Four.git (fetch)
anasfady	https://github.com/Anasfady/Pearsons_Four.git (push)
datascope	https://github.com/juandelaf1/DataScope.git (fetch)
datascope	https://github.com/juandelaf1/DataScope.git (push)
origin	https://github.com/juandelaf1/Pearsons_Four.git (fetch)
origin	https://github.com/juandelaf1/Pearsons_Four.git (push)
`

## Local vs remote notes
- Local working branch created for P0.1: p0-1-verified-claims-ci.
- Remote datascope/main was ahead of old 66a5ece baseline due to prior session pushes.
- This working tree contains many uncommitted WIP changes (dashboard, data, scripts, dbt, api, etc.). They were NOT all included in this P0.1 commit.

## Requested paths presence (local)
- api/: YES
- contracts/: YES
- dbt/: YES (dbt_project.yml=YES)
- data/quarantine/: YES
- scripts/guard_skillmatch_import.py: YES
- scripts/robots_check.py: YES

## CI/parity action
- Fixed pyproject.toml setuptools discovery (packages=[]) so uv sync succeeds.
- Did not add dbt/API CI steps until those paths are committed/published intentionally.
