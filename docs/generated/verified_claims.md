# Verified Claims (generated)

- Generated (UTC): 2026-12-13T22:26:59+00:00
- Generator: `scripts/reporting/build_verified_claims.py`
- Calculation version: `p0.1.4-v1`

## Public aggregate outputs (publication status: review required)
- Role median aggregate rows: **50**
- Country aggregate rows: **9**
- Market sizing aggregate rows: **137**
- Eurostat purchasing-power proxy context rows (GDP-per-capita ratio; not official PPP): **1268**
- Publication status: **review_required**
- Note: Row counts are aggregate-output rows, not raw observed salary records. Eurostat context is a GDP-per-capita-ratio purchasing-power proxy, not official PPP. Aggregation does not by itself grant redistribution permission; source rights review is required before public release claims.

## Internal working datasets (NOT public benchmark claims)
- Global unified rows: **5370**
- Spain unified rows: **2932**
- Note: Internal working datasets; rights/provenance review required before public benchmark claims. Contains derived/synthetic components. Not approved public salary-benchmark coverage.

## Inputs (with SHA-256)

| Path | Rows/Keys | SHA-256 |
|---|---:|---|
| kaggle_release/analytics/01_median_salary_by_role.csv | 50 | `c8b8f5fc84eb168ae14abfd86a7932db2c233673bc25ab32e86c85709d1422a9` |
| kaggle_release/analytics/02_median_salary_by_country.csv | 9 | `7f8774dda8d363f58d04d00733062537e11f4ee9f5c3696550406bb9ba996d3f` |
| kaggle_release/analytics/03_seniority_premium.csv | 145 | `241291526251e96eafabcdb9b515c050472311a1644ae80f9b0028a4b3f5dcce` |
| kaggle_release/analytics/04_top_roles_by_country.csv | 17 | `bdbd8a95181fc1123eba1dae2bc8501f947172bb665dcc30b563be950f4f16f0` |
| kaggle_release/analytics/05_market_sizing.csv | 137 | `decceabe6c85a8dd9e4cb798f7b3a540b8ad7f8c1b565739b8870306fd444747` |
| kaggle_release/eurostat/ppp_rates.csv | 1268 | `227024ddd4ef8f3a3de8f6cd2f578a3740e5241361bb7201aa2bdecb6bb8355e` |
| kaggle_release/dataset-metadata.json | 6 | `85e6f613fe19bea36c9caf78f18038a19e4b5fc4adc984988042e80418d1e9e0` |
| data/global/global_salaries_unified.csv | 5370 | `bbb3f8189fd364b554310d57dbfd70216fa6173bd7cc9e89b61b14bca87bef3b` |
| data/espana/spain_salaries_2026_unified.csv | 2932 | `38400510817d6d37cedf2a89323d8273cbf0bbf83cf89e5581372b26828993de` |

## Rules
- Do not publish raw third-party scraped records.
- Do not present synthetic/derived rows as observed salaries.
- Do not label GDP-per-capita ratio proxy as official PPP.
- Test/dbt pass counts are CI/run evidence, not static product KPIs.
- Row equality in aggregates does not by itself prove source duplication; investigate by source/nature before deduping.
- Aggregation does not equal redistribution permission; only mark outputs as approved for public release after source-rights review.
