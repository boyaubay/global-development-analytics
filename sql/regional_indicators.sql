WITH base AS (
 SELECT c.country,c.continent,i.*,
        LAG(i.life_expectancy) OVER(PARTITION BY i.iso3 ORDER BY i.year) AS previous_life
 FROM indicators i JOIN countries c ON i.iso3=c.iso3
), ranked AS (
 SELECT *, life_expectancy-previous_life AS life_change,
        DENSE_RANK() OVER(PARTITION BY year,continent ORDER BY life_expectancy DESC) AS regional_rank
 FROM base
)
SELECT * FROM ranked ORDER BY year,continent,regional_rank;
