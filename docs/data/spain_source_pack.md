# Spain Source Pack (P0.2)

## Purpose
Declarative Spain-first source map for Labour Market & Employer Intelligence. No new connectors activated in this task.

## Source groups

### Official statistical sources (context / benchmarks)
| source_id | Source | Domain | Access | Legal/redistribution | Observation types | Refresh | Notes |
|---|---|---|---|---|---|---|---|
| eu_eurostat | Eurostat (demo_pjan, nama_10_gdp) | official statistics / macro context | API/TSV bulk | review documented for reuse; attribution required | official_statistic, derived/proxy | annual/periodic | Used as purchasing-power proxy context (GDP-per-capita ratio), NOT official PPP |
| es_ine | INE (Spain) | official labour/wage statistics | web/API (future) | review_required | official_statistic | periodic | Candidate for official wage context; not connected |

### Salary information sources
| source_id | Source | Domain | Access | Legal/redistribution | Observation types | Refresh | Notes |
|---|---|---|---|---|---|---|---|
| es_manfred_guide | Manfred salary guide | published salary ranges | manual/report | review_required | published_range (source), synthetic/sampled (derived demo only) | annual | Never treat sampled values as observed salaries |
| es_glassdoor | Glassdoor ES | salary ranges/reviews | restricted/scraped | restricted/review_required | unknown/published_range | ad-hoc | No raw republication; provenance review required |
| es_infojobs | InfoJobs | job offers / salary text | restricted/scraped | restricted/review_required | observed/unknown (if permitted) | ad-hoc | No scraping activation in P0.2; no raw republication |
| global_kaggle_ds_salaries | Kaggle DS salaries dataset | third-party salary dataset | Kaggle dataset | review_required | observed/unknown (third-party reported) | ad-hoc | Terms review required before public benchmark claims |
| global_kaggle_linkedin_jobs | LinkedIn job postings (Kaggle) | third-party job postings | Kaggle dataset | restricted/review_required | observed/unknown | ad-hoc | No raw republication |

### Labour-demand sources (future, not activated)
| source_id | Source | Domain | Access | Legal/redistribution | Observation types | Refresh | Notes |
|---|---|---|---|---|---|---|---|
| eu_eures | EURES | job offers / demand | API/feed | review_required | observed/job posting | periodic | Demand signal; salary often missing |
| es_tecnologia_empleo_feeds | Public job feeds (RemoteOK/WWR/Jobicy/Himalayas etc.) | demand signals | feed/API | quarantine/review_required | observed posting metadata | periodic | No raw republication; ToS review before use |

## Refresh expectations (initial)
- Official statistics: annual/quarterly depending on source.
- Salary guides: annual.
- Job demand feeds: weekly (only after legal/robots/ToS review and quarantine rules).

## Supported data products (current state)
- Internal-only: Spain working salary dataset (mixed evidence; review required).
- Candidate aggregate (review required): role/country/market-sizing aggregates only after source-rights review.
- Not approved: public salary benchmarks from mixed synthetic/third-party restricted inputs.

## Onboarding a second market (design-level)
Add a new source-pack entry with `country_code` + source mappings + legal review status; reuse canonical contract/validators/marts. Do not fork transformation logic by country except configured thresholds/mappings.
