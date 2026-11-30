import numpy as np,pandas as pd
from src.analysis import *
def test_real_data():
 d,a=clean(load());assert len(d)==1704 and d.iso3.nunique()==142 and d.year.nunique()==12

def test_duplicate_and_invalid():
 raw=load();bad=raw.iloc[[0]].copy();bad['life_expectancy']=-1;d,a=clean(pd.concat([raw,raw.iloc[[0]],bad]));assert len(d)==1704

def test_sql():
 d,_=clean(load());q=sql_extract(d);assert len(q)==len(d) and q.life_change.isna().sum()==142

def test_temporal_model():
 d,_=clean(load());m,c,p=model(d);assert m['train_target_through']<m['test_target_year'] and len(p)==142 and np.isfinite(m['mae'])

def test_education():
 d,h=education_case();assert len(d)==51 and h['spearman_rho']<0
