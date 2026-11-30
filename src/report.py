import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
from .analysis import *
from .html_report import export

def figures(d,r,states):
    f1=px.choropleth(d,locations='iso3',color='life_expectancy',hover_name='country',animation_frame='year',range_color=(25,85),color_continuous_scale='Viridis',title='Life expectancy (years) | historical map')
    f2=px.line(r,x='year',y='median_life',color='continent',markers=True,title='Median country life expectancy by continent')
    f3=px.scatter(d[d.year==d.year.max()],x='gdp_per_capita',y='life_expectancy',log_x=True,color='continent',size='population',hover_name='country',title='Income proxy vs life expectancy | 2007')
    f4=px.scatter(states,x='hs_grad',y='poverty',hover_name='state',title='US states | high-school attainment and poverty (2009)')
    return [f1,f2,f3,f4]

def run():
    d,a=clean(load());r=regional(d);ch=changes(d);h=hypothesis(d);m,c,p=model(d);states,eh=education_case()
    out=ROOT/'outputs';out.mkdir(exist_ok=True)
    for name,frame in [('cleaning_audit',a),('regional_kpis',r),('life_expectancy_change',ch),('model_predictions',p),('coefficients',c),('sql_extract',sql_extract(d)),('education_poverty',states)]:frame.to_csv(out/f'{name}.csv',index=False)
    pd.Series(m).to_json(out/'model_metrics.json',indent=2);pd.Series(h).to_json(out/'hypothesis.json',indent=2)
    export(ROOT/'reports/dashboard.html','Global development & health inequality','Real historical Gapminder observations, 1952–2007; separate US education/poverty snapshot, 2009. Associations are not causal. Map may require internet for geographic boundaries.',figures(d,r,states))
    plt.style.use('seaborn-v0_8-whitegrid');fig,ax=plt.subplots(1,3,figsize=(15,4.5));latest=d[d.year==d.year.max()]
    for reg,g in r.groupby('continent'):ax[0].plot(g.year,g.median_life,label=reg,marker='.',lw=2)
    ax[0].set_title('Regional median life expectancy');ax[0].set_ylabel('Years');ax[0].legend(fontsize=8)
    for reg,g in latest.groupby('continent'):ax[1].scatter(g.gdp_per_capita,g.life_expectancy,label=reg,alpha=.75,s=22)
    ax[1].set_xscale('log');ax[1].set_title('GDP per capita vs life expectancy (2007)');ax[1].set_xlabel('GDP per capita (log scale)');ax[1].set_ylabel('Years')
    ax[2].scatter(states.hs_grad,states.poverty,color='#168a8a');ax[2].set_title('Education vs poverty (US, 2009)');ax[2].set_xlabel('High school or higher (%)');ax[2].set_ylabel('Poverty (%)')
    fig.suptitle('Social development | historical evidence',fontweight='bold');fig.tight_layout();fig.savefig(ROOT/'assets/overview.png',dpi=145,bbox_inches='tight');plt.close(fig)
    return d,r,h,m,eh
