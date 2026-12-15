import pandas as pd
import numpy as np
import pathlib
from governance.legacy import require_read, require_write
base=pathlib.Path('.')
require_read('data/global/global_salaries_unified.csv')
df=pd.read_csv('data/global/global_salaries_unified.csv')
# basic cleaning
df['salary_usd']=pd.to_numeric(df['salary_usd'], errors='coerce')
df=df[df['salary_usd'].notna()].copy()
# feature engineering
# 1) log salary
# 2) role-country median index
grp = df.groupby(['role_normalized','country_name'])['salary_usd']
med = grp.transform('median')
count = grp.transform('count')
df['salary_index_vs_role_country'] = (df['salary_usd']/med).round(3)
# 3) PPP uplift %
df['salary_ppp_usd']=pd.to_numeric(df.get('salary_ppp_usd'), errors='coerce')
df['ppp_uplift_pct'] = ((df['salary_ppp_usd']-df['salary_usd'])/df['salary_usd']*100).round(2)
# 4) confidence by sample size
def conf(n):
    n=int(n)
    if n>=100: return 'high'
    if n>=30: return 'medium'
    return 'low'
df['sample_n_role_country']=count.astype(int)
df['confidence_level']=df['sample_n_role_country'].apply(conf)
# 5) outlier flag by IQR within role
q1=df.groupby('role_normalized')['salary_usd'].transform(lambda s:s.quantile(0.25))
q3=df.groupby('role_normalized')['salary_usd'].transform(lambda s:s.quantile(0.75))
iqr=q3-q1
low=q1-1.5*iqr
high=q3+1.5*iqr
df['outlier_iqr'] = ((df['salary_usd']<low)|(df['salary_usd']>high))
# 6) salary band
q= df.groupby('role_normalized')['salary_usd'].transform
# percentile within role
rank = df.groupby('role_normalized')['salary_usd'].rank(pct=True)
df['role_salary_percentile']= (rank*100).round(1)
# export aggregated mart
mart = (df.groupby(['country_name','role_normalized','seniority'], dropna=False)
 .agg(n=('salary_usd','size'),
      median_salary_usd=('salary_usd','median'),
      p25_usd=('salary_usd', lambda s:s.quantile(0.25)),
      p75_usd=('salary_usd', lambda s:s.quantile(0.75)),
      median_ppp_usd=('salary_ppp_usd','median'),
      avg_ppp_uplift_pct=('ppp_uplift_pct','mean'),
      avg_salary_index=('salary_index_vs_role_country','mean'),
      outlier_rate=('outlier_iqr','mean'))
 .reset_index())
mart['confidence_level']=mart['n'].apply(conf)
mart['outlier_rate']=(mart['outlier_rate']*100).round(2)
for c in ['median_salary_usd','p25_usd','p75_usd','median_ppp_usd','avg_ppp_uplift_pct','avg_salary_index']:
    mart[c]=mart[c].round(2)
out=base/'data/analytics/06_features_mart.csv'
require_write(out)
mart.to_csv(out,index=False,encoding='utf-8-sig')
print('rows',len(mart),'cols',len(mart.columns))
print(mart.head().to_string())
