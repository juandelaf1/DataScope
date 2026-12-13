# ADR-0002 — DataScope / Skillmatch domain boundary

- **Status:** Proposed
- **Date:** 2026-12-13
- **Decision owner:** DataScope and Skillmatch maintainers

## Context

Skillmatch owns candidate profiles, individual skills and evidence, vacancy workflows, matching, recruitment and personalised career development. It also needs market context such as salary benchmarks, role definitions, skill demand and employer intelligence.

Duplicating those responsibilities across the two applications would create inconsistent taxonomies, duplicated business logic and unclear ownership of personal data.

## Decision

DataScope owns market-level reference data and aggregate intelligence. Skillmatch owns individual and operational talent workflows. They communicate through versioned data contracts/API, not shared internal tables.

DataScope is the master for shared market taxonomies (`role_id`, `skill_id`, `seniority_id`, `industry_id`, `location_id`) and publishes version information. Skillmatch references those IDs but owns candidate/vacancy instances and individual assessments.

## Consequences

- DataScope must not implement an ATS, candidate profile store, matching engine or personal learning plan.
- Skillmatch must not independently redefine market taxonomies or rebuild salary/skills-demand research if DataScope already publishes the signal.
- API responses need provenance, period, observation type, sample size and methodology version.
- Data minimisation: candidate-level personal data should not be sent to DataScope.
