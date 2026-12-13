# Architectural Principle — Multi-Market by Design, Spain First in Delivery

This is a permanent architectural requirement for DataScope.

## Strategic decision

DataScope must be designed as a multi-market Labour Market & Employer Intelligence platform from the beginning.

However, Spain is the first market for implementation, validation and public product delivery.

Do not confuse geographic scalability with simultaneous market coverage.

We want to validate one methodology thoroughly and then replicate it through controlled source onboarding.

## 1. Multi-market data model

Use a canonical data model that supports:

- country_code: ISO 3166-1 alpha-2.
- location_id: normalized geographic location.
- market_segment_id: professional, industry or market segment.
- source_id: canonical source identifier.
- role_id: canonical professional role.
- skill_id: canonical skill identifier.
- seniority_id: standardized seniority.
- currency_code: ISO 4217.
- reference_period: period represented by the data.
- ingestion_run_id: ingestion execution identifier.
- methodology_version: transformation methodology version.

Do not hardcode Spain-specific assumptions in shared transformation logic.

Country-specific rules must be declared in source configurations or explicit market-specific models.

## 2. Source Packs

Design a reusable source onboarding pattern.

Each country or market should have a source pack containing:

- Official statistical sources.
- Authorized labour-demand sources.
- Source metadata and legal status.
- Supported fields and mapping rules.
- Refresh frequency.
- Currency and salary-period rules.
- Geographic mapping.
- Quality expectations.
- Supported output products.

A source must not enter production merely because it has a public endpoint or its robots.txt allows crawling.

Legal terms, licensing and redistribution rights must be reviewed independently.

## 3. Evidence and transformation semantics

Keep separate dimensions:

`observation_type`:
- observed
- published_range
- official_statistic
- synthetic
- unknown

`derivation_type`:
- original
- parsed
- normalized
- sampled
- aggregated
- calculated
- proxy

`data_layer`:
- raw
- staging
- intermediate
- mart

Preserve source values and never overwrite original salary evidence with calculated values.

A published salary range must remain a range. Never generate artificial individual observations from it and present those observations as real.

## 4. Salary comparability

Preserve:
- Original amount and currency.
- Original salary period.
- Gross/net status when known.
- Minimum and maximum values.
- Annualized value and annualization method.
- Geographic coverage.
- Seniority and role.
- Reference period.
- Source and evidence type.

Distinguish nominal currency conversion from purchasing-power adjustment.

Only use officially sourced PPP conversion factors when their methodology and reference year are documented. Do not use GDP per capita as official PPP.

Do not publish comparisons where the relevant dimensions are incompatible without clearly communicating limitations.

## 5. Reusable testing architecture

Implement generic data contracts and tests that can be reused across markets.

Examples:
- Valid ISO country codes.
- Supported currencies.
- Salary range consistency.
- Period and unit validation.
- Source provenance completeness.
- Minimum sample thresholds.
- Freshness.
- Duplicate detection.
- Synthetic data isolation.
- Legal approval before publication.

Market-specific expectations can be configured separately.

## 6. Product marts

Design common models for:

- mart_salary_benchmarks
- mart_role_catalog
- mart_role_skill_demand
- mart_skill_trends
- mart_market_coverage
- mart_employer_intelligence

The grain and dimensions of each model must be explicitly documented.

For market coverage, track country/market, source, information domain, freshness, legal status and quality.

For salary benchmarks, expose sample size, source diversity, evidence composition, methodology version and provenance.

## 7. Expansion gates

A new market may be activated only after:

1. Legal and licensing review.
2. Source registry approval.
3. Canonical schema mapping.
4. Evidence classification.
5. Quality validation.
6. Comparability assessment.
7. dbt and Python tests.
8. Publication approval.

Spain is the first implementation. Other markets remain planned until they pass these gates.

## 8. Implementation discipline

Do not build ten country connectors now.

First prove that the Spanish source pack, canonical model, transformations, marts and contracts work reproducibly.

Then demonstrate that adding a second market requires configuration and source onboarding rather than redesigning the platform.

The architectural objective is global scalability with controlled and honest data coverage.
