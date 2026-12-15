# Data Dictionary — DataScope (containment state)

> The salary analytics exports previously in this package were withdrawn in P0.3
> pending source-rights review. Only the Eurostat-derived context file remains.

## Files

| File | Description |
|---|---|
| `eurostat/ppp_rates.csv` | Eurostat-derived GDP/population context by country-year. |
| `dataset-metadata.json` | Package metadata; not a redistribution approval. |
| `README.md` | Containment notice and release rule. |
| `DATA_DICTIONARY.md` | This file. |

## `eurostat/ppp_rates.csv`

| Column | Type | Description |
|---|---|---|
| country_code | string | Country code used in the Eurostat extract. |
| country_name | string | Country label from the extract. |
| year | integer | Reference year. |
| gdp_meur | number (MEUR) | GDP in million EUR. |
| population | number | Population. |
| gdp_per_capita_eur | number (EUR) | GDP per capita in EUR. |
| gdp_per_capita_usd | number (USD) | Derived GDP per capita in USD. |
| purchasing_power_proxy_rate | number | GDP-per-capita ratio proxy, not official PPP. |
| ppp_rate | number | Backward-compatible alias for the proxy. Do not treat as official PPP. |

## Rules

- Do not publish salary benchmarks or unified/derived salary rows from this package.
- Do not label the proxy as official PPP.
- Do not treat the presence of this file as redistribution permission for any other source.
- Verify Eurostat's current reuse terms and attribution requirements before publication.
