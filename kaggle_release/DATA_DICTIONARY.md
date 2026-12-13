# Data Dictionary — DataScope (Aggregated Release)

This dictionary describes every file/column in the Kaggle release package.
Release type: **aggregated/derived only** (no raw scraped job postings).
Regenerated from pipeline: **2026-11-13** (currency/midpoint corrections applied).

## Files

| File | Rows | Description |
|---|---:|---|
| `analytics/01_median_salary_by_role.csv` | 50 | Median/mean/P25/P75 salary by dataset and normalized role. |
| `analytics/02_median_salary_by_country.csv` | 9 | Salary by country with PPP-adjusted median/mean (when available). |
| `analytics/03_seniority_premium.csv` | 145 | Median salary by role+seniority and premium vs. baseline. |
| `analytics/04_top_roles_by_country.csv` | 17 | Top role per country (by median salary / sample). |
| `analytics/05_market_sizing.csv` | 137 | Market sizing: counts and salary distribution by role/seniority/country. |
| `eurostat/ppp_rates.csv` | 1268 | Eurostat-derived GDP/population/PPP context by country-year. |

## Column schema

### analytics/01_median_salary_by_role.csv
| Column | Type | Nulls | Description |
|---|---|---:|---|
| dataset | string | 0% | Source dataset group (e.g. Kaggle DS / LinkedIn / Spain). |
| role_normalized | string | 0% | Standardized role (title normalization). |
| n_records | integer | 0% | Number of records in group. |
| median_salary_usd | number (USD/year) | 0% | Median annual salary in USD. |
| mean_salary_usd | number (USD/year) | 0% | Mean annual salary in USD. |
| p25 | number (USD/year) | 0% | 25th percentile annual salary (USD). |
| p75 | number (USD/year) | 0% | 75th percentile annual salary (USD). |

### analytics/02_median_salary_by_country.csv
| Column | Type | Nulls | Description |
|---|---|---:|---|
| country_name | string | 0% | Country name. |
| n_records | integer | 0% | Number of records. |
| median_salary_usd | number (USD/year) | 0% | Median annual salary in USD. |
| mean_salary_usd | number (USD/year) | 0% | Mean annual salary in USD. |
| median_ppp_usd | number (PPP USD/year) | 66.7% | Median salary adjusted by PPP rate; null when PPP mapping unavailable. |
| mean_ppp_usd | number (PPP USD/year) | 66.7% | Mean salary adjusted by PPP rate; null when PPP mapping unavailable. |

### analytics/03_seniority_premium.csv
| Column | Type | Nulls | Description |
|---|---|---:|---|
| role_normalized | string | 0% | Standardized role. |
| seniority | string | 0% | Seniority level (e.g. Entry/Mid/Senior/Lead/Manager). |
| median_salary | number (USD/year) | 0% | Median annual salary for role+seniority. |
| premium_usd | number (USD) | 63.4% | Premium vs. baseline seniority for the same role; null for baseline/missing baseline. |
| premium_pct | number (%) | 63.4% | Premium percentage vs. baseline; null for baseline/missing baseline. |

### analytics/04_top_roles_by_country.csv
| Column | Type | Nulls | Description |
|---|---|---:|---|
| country_name | string | 0% | Country name. |
| role_normalized | string | 0% | Top normalized role for the country. |
| n_records | integer | 0% | Records supporting the row. |
| median_salary | number (USD/year) | 0% | Median annual salary. |

### analytics/05_market_sizing.csv
| Column | Type | Nulls | Description |
|---|---|---:|---|
| role_normalized | string | 0% | Standardized role. |
| seniority | string | 5.1% | Seniority level; null when not available. |
| country_name | string | 0% | Country name. |
| n_records | integer | 0% | Records in group. |
| median_salary | number (USD/year) | 0% | Median annual salary. |
| min_salary | number (USD/year) | 0% | Minimum observed annual salary in group. |
| max_salary | number (USD/year) | 0% | Maximum observed annual salary in group. |
| std_salary | number (USD/year) | 0% | Standard deviation of annual salary in group. |

### eurostat/ppp_rates.csv
| Column | Type | Nulls | Description |
|---|---|---:|---|
| country_code | string | 0% | Eurostat/ISO-like country code used in source table. |
| year | integer | 0% | Year. |
| gdp_meur | number (MEUR) | 0% | GDP in million EUR (source-derived). |
| population | number | 0% | Population. |
| country_name | string | 0% | Country name/code label as provided by source extract. |
| gdp_per_capita_eur | number (EUR) | 0% | GDP per capita in EUR. |
| gdp_per_capita_usd | number (USD) | 0% | GDP per capita in USD (derived). |
| ppp_rate | number | 0% | PPP rate used for adjustment context (derived). |

## Data quality notes
- Nulls in PPP columns mean no PPP mapping/rate was available for that row/group; they are not imputation errors.
- Premium nulls in `03_seniority_premium.csv` indicate baseline rows or groups without a baseline comparison.
- `05_market_sizing.csv` has a small number of rows with missing seniority (source could not be normalized).
- No raw job descriptions, URLs, employer identifiers, or personal data are included.
- This package excludes raw scraped third-party records for legal/ToS safety.
