# Verified Claims (generated)

- Generated (UTC): 2026-12-13T20:20:45+00:00
- Generator: `scripts/reporting/build_verified_claims.py`
- Calculation version: `p0.1-v1`

## Public aggregate outputs (safe release)
- Role median aggregate rows: **50**
- Country aggregate rows: **9**
- Market sizing aggregate rows: **137**
- Eurostat purchasing-power proxy context rows (GDP-per-capita ratio; not official PPP): **1268**
- Note: Row counts are aggregate-output rows, not raw observed salary records. Eurostat context is a GDP-per-capita-ratio purchasing-power proxy, not official PPP.

## Internal working datasets (NOT public benchmark claims)
- Global unified rows: **5479**
- Spain unified rows: **3041**
- Note: Internal working datasets; rights/provenance review required before public benchmark claims. Contains derived/synthetic components.

## Inputs (with SHA-256)

| Path | Rows/Keys | SHA-256 |
|---|---:|---|
| kaggle_release/analytics/01_median_salary_by_role.csv | 50 | `0a18a49a3f852d69f0679f03d31b007e95c8bfc22abafaf1f12d46656a596161` |
| kaggle_release/analytics/02_median_salary_by_country.csv | 9 | `557bfba254ca7711585518cbe7681d328d5c02e286c9d047fe946d4ce0fad0c0` |
| kaggle_release/analytics/03_seniority_premium.csv | 145 | `da800af30bceb63d0341236ed1e0585931105499c6888993ea0335c8c6c9377c` |
| kaggle_release/analytics/04_top_roles_by_country.csv | 17 | `82ae3f80d58a3f86c616316ed676a465f4846a81649b536e3d9893022dda3dcc` |
| kaggle_release/analytics/05_market_sizing.csv | 137 | `dd3dc0a13bf1df3e659d8d5fdbf2308711e1f4f45742ce683c1bfdc7c9d8531b` |
| kaggle_release/eurostat/ppp_rates.csv | 1268 | `b7b363363a65e5c86cd5a80883e02466f0e2f21d918ce2443a9fd84fdd2410f5` |
| kaggle_release/dataset-metadata.json | 6 | `84a475121177e9c87e9bbe87b6fc62ff7a92bb21d969aa9d32ea65676165fdac` |
| data/global/global_salaries_unified.csv | 5479 | `de490380bbd1cf2aedd3414ef576ff54b374c09de138d0023bb39d76d3b33ca2` |
| data/espana/spain_salaries_2026_unified.csv | 3041 | `c194fcd9619e4cf20d7e2c466cfc6dad7af097b5aba9c2ade9f13891f87eb695` |

## Rules
- Do not publish raw third-party scraped records.
- Do not present synthetic/derived rows as observed salaries.
- Do not label GDP-per-capita ratio proxy as official PPP.
- Test/dbt pass counts are CI/run evidence, not static product KPIs.
- Row equality in aggregates does not by itself prove source duplication; investigate by source/nature before deduping.
