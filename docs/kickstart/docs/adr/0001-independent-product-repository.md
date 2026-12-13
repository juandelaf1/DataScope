# ADR-0001 — Independent DataScope repository

- **Status:** Proposed
- **Date:** 2026-12-13
- **Decision owner:** DataScope maintainer

## Context

The current public repository is marked by GitHub as a fork and contains inherited references in badges, clone commands and package metadata. DataScope is now intended to become an independently developed Labour Market & Employer Intelligence product, not a continuation of the class exercise's branding or scope.

Changing README links does not change GitHub's fork metadata or inherited Git history. Rewriting history in place would also obscure the origin of collaborative work.

## Decision

Create a new repository from scratch for the professional DataScope product. Migrate only files that are useful, whose authorship and reuse rights are understood, and that do not contain restricted third-party records. Keep the current repository as an archive until the new product is validated.

The new repository must have its own README, package metadata, CI, Docker configuration, documentation, issue templates, project board and commit history.

## Attribution and licensing constraints

- Preserve copyright and licence notices required for reused code.
- Keep a concise, factual acknowledgement of any collaborative code or material that remains in use.
- Describe the personal extension accurately; do not claim others' work as individual work.
- Review third-party data rights separately from code licensing.
- Do not copy raw or derived records whose redistribution status is restricted or unknown.

## Consequences

**Positive:** clean project identity, understandable history, no fork badge, a professional architecture narrative and a clear boundary between academic prototype and independent product.

**Costs:** repository migration work, link changes, repeat CI setup, and an asset-by-asset reuse/licensing audit.

## Alternatives considered

1. Clean all names inside the existing fork. Rejected because GitHub still exposes the fork relationship and history.
2. Rewrite the existing Git history. Rejected because it destroys provenance and does not resolve rights or authorship questions.
3. Keep the fork as the product indefinitely. Rejected because it leaves a misleading project identity and inherited metadata.
