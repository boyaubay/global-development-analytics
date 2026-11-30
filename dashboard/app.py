from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import streamlit as st
import plotly.express as px
from src.analysis import *
st.set_page_config(page_title='Global development',layout='wide');st.title('Global development & health inequality')
st.caption('Historical Gapminder 1952–2007; descriptive relationships, not causal estimates.')
@st.cache_data
def get():return clean(load())[0]
d=get();year=st.sidebar.select_slider('Year',options=sorted(d.year.unique()),value=int(d.year.max()));regions=st.sidebar.multiselect('Continents',sorted(d.continent.unique()),default=sorted(d.continent.unique()))
if not regions:st.stop()
x=d[(d.year==year)&d.continent.isin(regions)];r=regional(d[d.continent.isin(regions)])
a,b,c=st.columns(3);a.metric('Countries',len(x));b.metric('Median life expectancy',f'{x.life_expectancy.median():.1f} years');c.metric('Median GDP / capita',f'{x.gdp_per_capita.median():,.0f}')
st.plotly_chart(px.choropleth(x,locations='iso3',hover_name='country',color='life_expectancy',range_color=(25,85),color_continuous_scale='Viridis'))
st.plotly_chart(px.line(r,x='year',y='median_life',color='continent'));st.plotly_chart(px.scatter(x,x='gdp_per_capita',y='life_expectancy',log_x=True,color='continent',hover_name='country'));st.dataframe(x)
st.subheader('Separate US education and poverty snapshot (2009)');states,h=education_case();st.plotly_chart(px.scatter(states,x='hs_grad',y='poverty',hover_name='state'));st.write(h)
