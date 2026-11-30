# Data contract and provenance

Historical global panel is loaded from the Plotly package (Gapminder excerpt). See https://cran.r-project.org/web/packages/gapminder/vignettes/gapminder.html and https://www.gapminder.org/data/. Observations every five years, 1952–2007. Raw values are not separately redistributed here. The duplicate ISO mapping KOR for both Koreas is corrected to PRK for Korea, Dem. Rep. before key checks. All 1,704 rows are retained.

| Field | Meaning |
|---|---|
| iso3 / country | ISO-style code and country name |
| continent | Region used in the source |
| year | Observation year, five-year intervals |
| life_expectancy | Life expectancy at birth, years |
| gdp_per_capita | Historical GDP per capita in source units; income proxy |
| population | Total population |
| log_gdp | Natural log of positive GDP per capita |

Separate case: statsmodels `statecrime` (2009), https://www.statsmodels.org/stable/datasets/generated/statecrime.html. `hs_grad` = % high school graduate or higher; `poverty` = % individuals below poverty line; 51 states/DC. Public domain. Do not join to global data.

Optional WDI: `scripts/download_worldbank.py` fetches country metadata and indicators for 2010–2023, excludes aggregates and leaves missing data missing. The GDP series is constant-price GDP per capita, secondary gross enrollment can exceed 100%, health expenditure is % GDP. Do not mix definitions/vintages with Gapminder. The live retrieval was not tested due to network restrictions. MIT covers code only.
