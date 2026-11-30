from pathlib import Path
import sqlite3
import numpy as np
import pandas as pd
import plotly.express as px
from scipy import stats
from sklearn.linear_model import LinearRegression
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_absolute_error,r2_score
ROOT=Path(__file__).resolve().parents[1]

def load():
    return px.data.gapminder().rename(columns={'iso_alpha':'iso3','lifeExp':'life_expectancy','gdpPercap':'gdp_per_capita','pop':'population'}).drop(columns='iso_num')

def clean(raw):
    d=raw.copy();n=len(d);d=d.drop_duplicates();duplicates=n-len(d)
    for c in ['year','life_expectancy','gdp_per_capita','population']:d[c]=pd.to_numeric(d[c],errors='coerce')
    d['continent']=d.continent.astype('string').fillna('Unknown')
    # Plotly's historical excerpt gives both Koreas KOR; correct the known DPRK code.
    d.loc[d.country.eq('Korea, Dem. Rep.'),'iso3']='PRK'
    valid=d.life_expectancy.between(0,120)&d.gdp_per_capita.gt(0)&d.population.gt(0)&d.year.between(1900,2100)&d.iso3.notna()&d.country.notna()
    d=d.loc[valid].copy();invalid=n-duplicates-len(d)
    if d.duplicated(['iso3','year']).any():raise ValueError('Conflicting country-year keys; investigate source')
    d['year']=d.year.astype(int);d['log_gdp']=np.log(d.gdp_per_capita)
    return d.sort_values(['iso3','year']).reset_index(drop=True),pd.DataFrame({'check':['raw','exact duplicates removed','invalid or missing removed','clean'],'rows':[n,duplicates,invalid,len(d)]})

def sql_extract(d):
    with sqlite3.connect(':memory:') as con:
        d[['iso3','country','continent']].drop_duplicates().to_sql('countries',con,index=False)
        d[['iso3','year','life_expectancy','gdp_per_capita','population']].to_sql('indicators',con,index=False)
        return pd.read_sql_query((ROOT/'sql/regional_indicators.sql').read_text(),con)

def regional(d):
    x=d.assign(weighted_life=d.life_expectancy*d.population)
    r=x.groupby(['year','continent']).agg(countries=('iso3','nunique'),median_life=('life_expectancy','median'),median_gdp=('gdp_per_capita','median'),population=('population','sum'),weighted_sum=('weighted_life','sum')).reset_index()
    r['population_weighted_life']=r.weighted_sum/r.population
    return r.drop(columns='weighted_sum')

def changes(d):
    a=d[d.year==d.year.min()][['iso3','life_expectancy']].rename(columns={'life_expectancy':'first_life'})
    b=d[d.year==d.year.max()].merge(a,on='iso3');b['life_gain']=b.life_expectancy-b.first_life
    return b.sort_values('life_gain',ascending=False)

def hypothesis(d):
    latest=d[d.year==d.year.max()].copy();m=latest.gdp_per_capita.median();hi=latest[latest.gdp_per_capita>m].life_expectancy;lo=latest[latest.gdp_per_capita<=m].life_expectancy
    welch=stats.ttest_ind(hi,lo,equal_var=False);u=stats.mannwhitneyu(hi,lo,alternative='two-sided');rho,p=stats.spearmanr(latest.gdp_per_capita,latest.life_expectancy)
    diff=hi.mean()-lo.mean();se=np.sqrt(hi.var()/len(hi)+lo.var()/len(lo))
    return {'year':int(latest.year.iloc[0]),'n_high':len(hi),'n_low':len(lo),'mean_difference_years':diff,'ci_low':diff-1.96*se,'ci_high':diff+1.96*se,'welch_p':welch.pvalue,'mannwhitney_p':u.pvalue,'spearman_rho':rho,'spearman_p':p}

def model(d):
    # Forecast the next observation (five years), using only features at time t.
    x=d.sort_values(['iso3','year']).copy();g=x.groupby('iso3');x['target']=g.life_expectancy.shift(-1);x['target_year']=g.year.shift(-1)
    x=x[x.target_year-x.year==5].copy();x['target_year']=x.target_year.astype(int)
    split=x.target_year.max();train=x[x.target_year<split];test=x[x.target_year==split].copy()
    num=['life_expectancy','log_gdp','year'];cat=['continent'];cols=num+cat
    prep=ColumnTransformer([('numeric',StandardScaler(),num),('region',OneHotEncoder(drop='first',handle_unknown='ignore'),cat)])
    pipe=make_pipeline(prep,LinearRegression());pipe.fit(train[cols],train.target);test['prediction']=pipe.predict(test[cols]);test['baseline']=test.life_expectancy
    metrics={'train_target_through':int(train.target_year.max()),'test_target_year':int(split),'n_train':len(train),'n_test':len(test),'r2':r2_score(test.target,test.prediction),'mae':mean_absolute_error(test.target,test.prediction),'baseline_mae':mean_absolute_error(test.target,test.baseline)}
    co=pd.DataFrame({'feature':pipe[0].get_feature_names_out(),'coefficient':pipe[1].coef_})
    test['absolute_error']=abs(test.target-test.prediction)
    return metrics,co,test


def education_case():
    from statsmodels.datasets import statecrime
    d=statecrime.load_pandas().data.reset_index()[['state','hs_grad','poverty']]
    rho,p=stats.spearmanr(d.hs_grad,d.poverty)
    return d,{'spearman_rho':rho,'p_value':p,'n':len(d)}
