# AGENTS.md — DataScope Operating Guide (for coding agents)

## Purpose
DataScope is **Tech Salary & Labour Market Intelligence** (Spain-first, multi-market by design). This file defines the mandatory workflow for coding agents.

## Mandatory startup protocol (before any task)
1. Read `AGENTS.md`.
2. Read `README.md`.
3. Read `ROADMAP.md`.
4. Read `docs/PROJECT_STATUS.md`.
5. Check latest `main` commit (`git fetch` + `git rev-parse origin/main`).
6. Inspect open GitHub Issues (if enabled).
7. Inspect open PRs.
8. Check latest GitHub Actions results.
9. Inspect local Git status and uncommitted changes (`git status --short`, diffs).
10. Identify the GitHub Issue that authorizes the work. If Issues are disabled/unavailable, record the gap and use the documented backlog in `docs/PROJECT_STATUS.md` / `ROADMAP.md` until enabled.

## State classification (always distinguish)
- **Merged/committed in main**: only what is on `origin/main`.
- **Open PR work**: proposed, not merged.
- **Branch-only work**: exists on branch, not in main.
- **Local-only WIP**: uncommitted/untracked; never assume it exists elsewhere.
- **Planned**: backlog/milestone item, not implemented.
- **Blocked**: cannot proceed (permissions, legal review, missing data, external dependency).

Never assume local changes exist in main. Never mark an Issue complete before verifying implementation and tests.

## Working rules
- Use an isolated worktree/branch from latest `origin/main` for new work.
- Never `git reset --hard`, `git clean -fd`, or revert unrelated WIP.
- Never stage all files indiscriminately.
- Keep changes focused; prefer small commits and one PR per task.
- Do not publish restricted/raw salary data. Do not claim benchmarks are approved without evidence/legal review.
- Do not add manual test-count or dataset-size KPIs to README.
- Use uv for Python commands (`uv sync`, `uv run ...`).

## Validation (minimum before PR)
- `uv sync`
- `uv run --with ruff ruff check scripts/ dashboard/ tests/`
- `uv run python scripts/reporting/build_verified_claims.py --check`
- `uv run python -m pytest tests/ -q` (or CI-equivalent with reports)
- Notebook parsing check (CI command).
- Docker build smoke test only when safe and not publishing images.

## Task completion protocol (mandatory)
At the end of every task, report:
- Changed files.
- Tests/validation executed and actual results.
- Commit SHAs.
- PR URL/status.

Then:
- Update relevant GitHub Issue (comment/link PR/close only when acceptance criteria met).
- Update `docs/PROJECT_STATUS.md`.
- Update `ROADMAP.md` only when milestones/scope actually changed.

## Security / data boundaries
- No secrets/tokens in repo or logs.
- No raw restricted data republication (LinkedIn/Glassdoor/InfoJobs/Kaggle restricted sources).
- Aggregation does not equal redistribution permission.
- GDP-per-capita ratio is a purchasing-power proxy, **not** official PPP.
- Synthetic/sampled data must never be presented as observed. ملف