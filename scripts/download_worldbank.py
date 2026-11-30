"""Optional modern WDI extension; intentionally separate from historical model."""
from pathlib import Path
import requests,pandas as pd
ROOT=Path(__file__).resolve().parents[1]
BASE='https://api.worldbank.org/v2'
IND={'life_expectancy':'SP.DYN.LE00.IN','gdp_per_capita_constant':'NY.GDP.PCAP.KD','secondary_enrollment_gross':'SE.SEC.ENRR','health_expenditure_pct_gdp':'SH.XPD.CHEX.GD.ZS','population':'SP.POP.TOTL'}
def get(endpoint,**params):
    r=requests.get(BASE+endpoint,params={'format':'json','per_page':20000,**params},timeout=60);r.raise_for_status();j=r.json()
    if not isinstance(j,list) or len(j)<2 or j[1] is None or j[0]['pages']!=1:raise RuntimeError('Unexpected World Bank response or pagination')
    return j[1]
meta=get('/country');regions={x['id']:x['region']['value'] for x in meta if x['region']['value']!='Aggregates'}
rows=[]
for name,code in IND.items():
    for x in get('/country/all/indicator/'+code,date='2010:2023'):
        iso=x['countryiso3code']
        if iso in regions:rows.append({'iso3':iso,'country':x['country']['value'],'region':regions[iso],'year':int(x['date']),'metric':name,'value':x['value']})
d=pd.DataFrame(rows).pivot(index=['iso3','country','region','year'],columns='metric',values='value').reset_index()
p=ROOT/'data/raw/worldbank_2010_2023.csv';p.parent.mkdir(parents=True,exist_ok=True);d.to_csv(p,index=False);print(f'{len(d)} country-years saved to {p}. Missing indicators remain missing.')
