with base as (
  select
    country_name,
    role_normalized,
    seniority,
    salary_usd,
    salary_ppp_usd,
    median(salary_usd) over (partition by role_normalized, country_name) as role_country_median
  from {{ ref('stg_salaries') }}
  where salary_usd is not null
)
select
  country_name,
  role_normalized,
  seniority,
  count(*) as n,
  median(salary_usd) as median_salary_usd,
  quantile_cont(salary_usd, 0.25) as p25_usd,
  quantile_cont(salary_usd, 0.75) as p75_usd,
  median(salary_ppp_usd) as median_ppp_usd,
  avg(case when salary_usd > 0 and salary_ppp_usd is not null then ((salary_ppp_usd - salary_usd) / salary_usd) * 100 end) as avg_ppp_uplift_pct,
  avg(case when role_country_median > 0 then salary_usd / role_country_median end) as avg_salary_index,
  case when count(*) >= 100 then 'high' when count(*) >= 30 then 'medium' else 'low' end as confidence_level
from base
group by 1,2,3
order by 1,2,3
