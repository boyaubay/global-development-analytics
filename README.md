# Global Development \& Health Inequality

\[!\[Streamlit App](https://static.streamlit.io/badges/streamlit\_badge\_black\_white.svg)](https://global-development-analytics-axatsdetyxsnqqtvaoehfh.streamlit.app/)



\*\*Live Dashboard:\*\* \[Explore global development and health inequality](https://global-development-analytics-axatsdetyxsnqqtvaoehfh.streamlit.app/)



The interactive dashboard uses real historical Gapminder data covering 142 countries from 1952 to 2007.



**Data analyst portfolio | Public policy · geographic analytics · time-series validation · SQL**

## Executive summary (real historical data)

* In 2007, the 71 countries above the sample median GDP per capita had mean life expectancy **16.66 years higher** than the remaining 71 (approximate 95% CI 13.78–19.53; Welch p < 0.001). GDP per capita and life expectancy show Spearman ρ = **0.857**. This is an association, not a causal estimate.
* Five-year-ahead LinearRegression trained on targets through 2002 predicted the 2007 observations with **MAE 0.915 years**, vs **1.485** for the persistence baseline; R² = **0.989**. This is a historical holdout, not a forecast of current countries.
* A separate real snapshot of 51 US state-level observations (2009, including DC) shows an inverse association between high-school attainment and poverty. The two sources have different units and years and are not merged.

!\[Generated analysis overview](assets/overview.png)

## Research question and stakeholders

How are income proxies, education and social outcomes associated across regions? Where are historical differences persistent, and how accurately can prior observations predict the next period? Stakeholders: public-policy analyst, development NGO, research team. Goals: identify geographic inequality, compare distributions, quantify uncertainty and benchmark a forecast.

H1: countries with above-median GDP per capita have different average life expectancy. H2: high-school attainment and poverty are associated in the independent US snapshot. H3: a linear model improves on a last-observation benchmark. Neither H1 nor H2 establishes causality.

## Data sources

* [Gapminder historical excerpt](https://cran.r-project.org/web/packages/gapminder/vignettes/gapminder.html), distributed through `plotly.express.data.gapminder()`: 1,704 records, 142 countries, 12 observation years, 1952–2007. No web download required once Plotly is installed. Income proxy is GDP per capita, not household income. Life expectancy is an outcome, not healthcare access. The source assigns KOR to both Koreas; North Korea is corrected to PRK before uniqueness checks.
* [Statewide Crime Data 2009](https://www.statsmodels.org/stable/datasets/generated/statecrime.html) distributed in statsmodels: 50 states plus DC; use only high-school graduation/higher and poverty indicators. Underlying US Statistical Abstract data are public domain.
* Optional modern [World Bank WDI API](https://datahelpdesk.worldbank.org/knowledgebase/articles/898581): `scripts/download\_worldbank.py` prepares an independent 2010–2023 dataset including secondary enrollment and health expenditure. Network retrieval could not be validated in the build environment; the historical notebook does not depend on it or make claims from it.

## Methods and repository

|Stage|Artifact|
|-|-|
|Policy question and hypotheses|README, [data notes](data/README.md)|
|SQL JOIN, CTE, LAG, DENSE\_RANK|[regional\_indicators.sql](sql/regional_indicators.sql)|
|Cleaning, histogram, boxplot, correlation, KPIs|[executed Jupyter notebook](notebooks/01_global_development.ipynb)|
|Regional trend and historical changes|`src/analysis.py`, [report tables](reports/tables/)|
|Welch, Mann–Whitney, Spearman, CI|notebook|
|Five-year forecast, time split, R², MAE, baseline|notebook|
|Choropleth map, interactive filters|[HTML dashboard](reports/dashboard.html), `dashboard/app.py`|
|Recommendations and reproducibility|[defense notes](docs/DEFENSE_GUIDE_RU.md), `tests/`, CI|

## Quick start

Tested with Python 3.13. From the repository root:

```bash
python -m pip install -r requirements.txt
python -m jupyter lab
python -m pytest -q
```

Open `notebooks/01\_global\_development.ipynb`, then restart kernel and run all cells. `python scripts/run\_pipeline.py` recreates the reports. Open `reports/dashboard.html` for the interactive report with historical map, trend, scatter and education case. Geographic boundaries may require internet access. Optional interactive Streamlit: `python -m pip install -r requirements-dashboard.txt` then `python -m streamlit run dashboard/app.py`. Public URL requires deployment; [Windows/GitHub guide](docs/GITHUB_STEPS_RU.md).

## KPI and model definitions

* Regional median: median life expectancy across observed countries. Population-weighted mean: sum(life expectancy × population)/sum(population), a descriptive average, not an official regional life table.
* Historical change: life expectancy in final year minus first year, same countries. Absolute gap between regional medians in 2007 is 27.79 years (Oceania contains only two observed countries; avoid overgeneralization).
* Forecast target: life expectancy at the next five-year observation. Features from time t only; targets ≤2002 train, 2007 test. Standardization and categorical encoding fitted on training data. Baseline predicts the last observed life expectancy. R² measures explained variance; MAE is in years. Coefficients are predictive, not causal.

## Recommendations

1. Use historical gap maps to prioritize questions, not current funding decisions.
2. Collect current education, healthcare access, expenditure and poverty indicators, with explicit coverage checks.
3. Investigate large forecast residuals using country-specific context; avoid labeling them policy failures from a model alone.
4. Validate on multiple rolling time splits and newer data before operational forecasting.
5. Share coverage, definitions and uncertainty with policy stakeholders; do not infer individual outcomes from country averages.

## Limitations and license

Historical panel is not contemporary, and countries are not randomly sampled. Geographic dependence may affect inference. GDP per capita does not measure income distribution or health access. Education case is a separate cross-section, not a global longitudinal education series. Social KPIs replace inapplicable business CAC/LTV/ROMI. MIT covers project code/documentation, not third-party datasets. Sources retain their own terms; Gapminder data terms are available at https://www.gapminder.org/data/.

