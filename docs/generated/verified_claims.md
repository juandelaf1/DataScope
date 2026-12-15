# Verified Claims (generated)

- Generated (UTC): 2026-12-15T21:51:07+00:00
- Generator: `scripts/reporting/build_verified_claims.py`
- Calculation version: `p0.1.4-v1`

## Public aggregate outputs (publication status: review required)
- Role median aggregate rows: **None**
- Country aggregate rows: **None**
- Market sizing aggregate rows: **None**
- Eurostat purchasing-power proxy context rows (GDP-per-capita ratio; not official PPP): **1268**
- Publication status: **review_required**
- Note: Salary aggregate exports were removed from the public tree in P0.3 pending source-rights review. Only Eurostat purchasing-power proxy context remains. Eurostat context is a GDP-per-capita-ratio purchasing-power proxy, not official PPP. Aggregation does not by itself grant redistribution permission; source rights review is required before public release claims.

## Internal working datasets (NOT public benchmark claims)
- Global unified rows: **None**
- Spain unified rows: **None**
- Note: Unified working datasets were removed from the current tree in P0.3 pending rights/provenance review. They are not approved public salary-benchmark coverage.

## Inputs (with SHA-256)

| Path | Rows/Keys | SHA-256 |
|---|---:|---|
| kaggle_release/eurostat/ppp_rates.csv | 1268 | `227024ddd4ef8f3a3de8f6cd2f578a3740e5241361bb7201aa2bdecb6bb8355e` |
| kaggle_release/dataset-metadata.json | 6 | `8c0fd86a1281ad931464ff71c959026262b5e50815f60d90ece5d8390523172e` |

## Rules
- Do not publish raw third-party scraped records.
- Do not present synthetic/derived rows as observed salaries.
- Do not label GDP-per-capita ratio proxy as official PPP.
- Test/dbt pass counts are CI/run evidence, not static product KPIs.
- Row equality in aggregates does not by itself prove source duplication; investigate by source/nature before deduping.
- Aggregation does not equal redistribution permission; only mark outputs as approved for public release after source-rights review.
