# AGENTS.md - DataScope Operating Guide for Coding Agents

## Purpose

DataScope is **Tech Salary & Labour Market Intelligence** (Spain-first, multi-market by
design). This file defines the mandatory workflow for any coding agent working in this
repository. It exists to protect traceability, data permissions, privacy and the integrity
of the product.

## Mandatory startup protocol (before any task)

1. Read `AGENTS.md` (this file).
2. Read `README.md`.
3. Read `ROADMAP.md`.
4. Read `docs/PROJECT_STATUS.md`.
5. Read `docs/ENGINEERING_OPERATIONS.md` when it exists.
6. Fetch and check the latest `main` commit (`git fetch` and `git rev-parse origin/main`).
7. Inspect open GitHub Issues, if the Issues feature is enabled.
8. Inspect open PRs.
9. Inspect the latest GitHub Actions results for `main` and for the task branch.
10. Inspect the current worktree, branch, `git status --short`, staged/unstaged diffs and
    untracked files.
11. Verify that the current worktree is isolated from unrelated local WIP.
12. Identify the Issue or documented backlog item that authorizes the work.

If GitHub Issues is disabled or unavailable, record the gap and use the documented backlog
in `ROADMAP.md` / `docs/PROJECT_STATUS.md`. Do not invent issue numbers or claim that an
issue exists. Do not block all work solely because a GitHub setting is unavailable.

## Mandatory state classification

Always distinguish:

- **Merged in `main`:** only what exists on the verified `origin/main`.
- **Open PR:** proposed work, not merged.
- **Branch-only:** exists on a branch, not in `main`.
- **Local-only WIP:** uncommitted or untracked; never assume it exists elsewhere.
- **Planned:** backlog or milestone item; not implemented.
- **Blocked:** cannot proceed because of permissions, legal review, missing data or an
  external dependency.
- **Requires owner action:** the agent cannot complete it with its permissions; document
  the exact manual step.

Never present open-PR, branch-only or local WIP as merged. Never mark an Issue complete
before verifying the implementation and the tests.

## Working rules

- Use an isolated worktree and branch based on the latest verified `origin/main` for new
  work. Do not work directly on `main`.
- Never run `git reset --hard`, `git clean -fd`, or revert unrelated WIP.
- Never stage all files indiscriminately. Stage only files that belong to the task.
- Keep changes focused. Prefer small commits and one PR per task.
- Do not merge a PR automatically unless the user explicitly instructs it.
- Do not modify raw salary data, delete datasets or overwrite historical files unless the
  task explicitly requires it and the change is reviewed.
- Do not publish restricted raw data, Docker images or public benchmarks without documented
  rights review.
- Dependabot policy: monthly ordinary updates, minor/patch grouped for uv/GitHub Actions,
  major updates separate, max 3 open PRs per ecosystem, no auto-merge. Security updates are
  independent of the calendar. Reject/recreate any dependency PR whose `uv.lock` diff
  touches packages other than its target.
- Docker data inclusion is an allowlist: only data approved in `data/source_registry.csv`
  (Eurostat) plus the registry itself may enter the image. Restricted/unapproved raw and
  derived CSVs (LinkedIn, Kaggle DS, unified, analytics derivatives) must stay out of the
  image and out of publication.
- All source operations go through `scripts/governance`: unknown sources are denied by
  default, permissions are independent per operation, and legacy dataset paths are guarded.
  Do not bypass the gate in loaders, notebooks, scripts, dashboard code or exports.
- New connectors must use `BaseConnector` (gate checks before fetch, validation,
  minimization, provenance, bounded retries and sanitized errors) and must not persist
  inside `_fetch`. Register no real connector without reviewed source evidence and
  synthetic fixture tests. Access priority is official API > official download >
  authorized provider > documented report > authorized scraping only.
- Apply `privacy.py` before processing/export: drop direct identifiers and free text,
  never log raw bodies/headers/credentials, and suppress aggregate groups below the
  policy threshold (default 10) with complementary suppression and coarse generalization.
- Record every ingestion run with `lineage.py`: immutable JSON, consistent counts
  (accepted + rejected + quarantined == received), registry fingerprint, artifact
  SHA-256 hashes and sanitized errors. Quarantine requires `allow_storage` and stores
  minimized records only; prohibited content is never written to quarantine.
- Automation is manual and dry-run by default (`scripts/run_ingestion.py`,
  `.github/workflows/ingestion.yml`). No schedules, commits, publications or secrets.
- Restricted/unapproved datasets and their derivatives are removed from the current tree
  and listed in `scripts/check_data_containment.py`; keep them out and keep the CI check
  green. Removing current files does not remove Git history; history rewriting requires
  explicit owner approval.
- Do not add manual test-count or dataset-size KPIs to `README.md`.
- Use `uv` for Python commands (`uv sync`, `uv run ...`).
- If GitHub repository settings cannot be changed, document the limitation and the exact
  owner action. Do not claim a setting is enabled unless it was verified.

## Validation before opening or updating a PR

Run, at minimum:

- `uv sync`
- `uv run --with ruff ruff check scripts/ dashboard/ tests/`
- `uv run python scripts/check_data_containment.py`
- `uv run python scripts/reporting/build_verified_claims.py --check`
- `uv run python -m pytest tests/ -q`
- Notebook parsing check (same command as CI).
- Docker build smoke test only when the build context is safe and no image is published.
- YAML validation for workflows and `.github/dependabot.yml` when they change.

Keep existing tests. Do not reduce coverage by deleting or excluding committed tests without
a documented justification.

## Task-completion protocol (mandatory)

At the end of every task, report:

- Initial and final `main` SHA (if it changed).
- Working branch, real commit SHAs and changed files.
- Tests and validation commands executed, with actual results.
- PR URL, state and remote check results.
- What is implemented, what is open in a PR, what is blocked and what requires owner action.
- Sources inspected or connected, with their exact permission status.
- Any limitation that requires legal or privacy review.

Then:

- Update the relevant GitHub Issue (comment, link the PR and commits, close only after the
  acceptance criteria are satisfied).
- Update `docs/PROJECT_STATUS.md`.
- Update `ROADMAP.md` only when milestones or scope actually change.
- Never invent metrics, SHAs, CI results, permissions, sources or audits.

## Product and phase boundaries

Agreed phase sequence:

| Phase | Name |
|---|---|
| P0.1 | Verified Claims & Release Integrity |
| P0.2 | Spain Data Foundation |
| P0.3.0 | Engineering Operations |
| P0.3 | Ingestion, Source Governance & Privacy |
| P0.4 | Salary Analytics |
| P0.5 | DataScope Platform |

P0.3.0 is engineering infrastructure, not a data or product phase. Do not label P0.3, P0.4
or P0.5 as completed before their acceptance criteria are met.

## Security, privacy and data boundaries

- No secrets, tokens, cookies or credentials in the repository or logs.
- No raw restricted data republication (LinkedIn, Glassdoor, InfoJobs, restricted Kaggle
  sources or any source without documented reuse rights).
- Aggregation does not equal redistribution permission.
- Prefer official APIs and official dataset downloads. Scraping requires documented
  per-operation authorization.
- No CAPTCHA bypass, authentication evasion, proxy/identity rotation, stealth techniques,
  rate-limit evasion, restricted-content access or unauthorized bulk collection.
- Do not treat `robots.txt` as legal authorization.
- Do not use quarantine as a way to store prohibited content.
- Synthetic/sampled data must never be presented as observed.
- The Eurostat GDP-per-capita ratio is a purchasing-power proxy, **not** official PPP.
- DataScope does not ingest individual profiles or CVs from Skillmatch, and does not share
  internal databases with it.
