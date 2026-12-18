# Salary Analytics Methodology (P0.4, methodology v1)

Implements issues #22-#26. Code: `scripts/analytics/salary_analytics.py`.
This document is the methodology record for the P0.4 analytics; it describes only
implemented and tested behaviour.

## Eligibility (#22, #26)

An observation enters the canonical analytical dataset only when **all** hold:

1. It passes the canonical salary contract (`scripts/quality/salary_contract.py`).
2. `legal_status=approved`.
3. `publication_status` is `approved` or `candidate_aggregate`.
4. `observation_type` is `observed`, `published_range` or `official_statistic`
   (never `synthetic` or `unknown`).
5. At least one annualized bound is present, with `annualization_method`; converted
   values additionally require `currency_conversion_method`.

Every excluded row is recorded with its reasons (`build_canonical_dataset`), and the
sample-quality report counts exclusions by reason, missing fields, and the
gross/net-unknown share.

## Analytical value

Derived only from present bounds: midpoint of min/max annualized when both exist
(`midpoint_of_range`), otherwise the single present bound (`single_bound`). No bound
is fabricated; a midpoint is an analytic summary of a published range, labelled as
such via `value_basis`.

## Metrics

Per group: n, min, p25, median, p75, max, mean, IQR (p75-p25), and the
gross/net-unknown share. Percentiles use linear interpolation. The mean is reported
for transparency alongside the median; the median/IQR are the headline robust
statistics for salary distributions.

## Analyses

- **Role and seniority (#24):** metrics by normalized role, and by role x seniority
  using the canonical seniority order (Intern...VP, unknown last). Groups below the
  minimum size are suppressed and listed, never published.
- **Geography (#25):** country metrics published only when the group meets the
  minimum-size threshold (default n >= 30, `MIN_GROUP_N`); smaller groups are
  reported as suppressed. No geographic claim is made from insufficient evidence.
- **Sample quality / benchmark eligibility (#26):** eligibility rate, exclusion
  reasons, missing-field counts, gross/net-unknown share, and the number of country
  groups meeting the threshold. A group is benchmark-eligible only above threshold;
  public benchmarks remain unapproved while no approved observed evidence exists.

`MIN_GROUP_N=30` and `METHODOLOGY_VERSION="p0.4-v1"` are internal, owner-tunable
rules of this project, not external standards; changing either requires a new
methodology version and updated tests.

## Canonical model (#23)

`build_canonical_dataset` emits contract rows enriched with `analytical_value`,
`value_basis` and the P0.4 methodology version. The dashboard (P0.5) reads this
dataset from `data/analytics/canonical_salaries.csv` (or
`DATASCOPE_ANALYTICAL_DATASET`) and shows an explicit no-data state when no eligible
dataset exists.
