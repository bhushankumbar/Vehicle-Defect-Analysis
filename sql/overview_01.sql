USE nhtsa;

-- 1. Overall summary (counted per unique complaint, so deaths aren't double counted)
WITH per_complaint AS (
    SELECT ODINO,
           MAX(COALESCE(DEATHS, 0))  AS deaths,
           MAX(COALESCE(INJURED, 0)) AS injured,
           MAX(SERIOUS)              AS serious
    FROM complaints
    GROUP BY ODINO
)
SELECT COUNT(*)     AS unique_complaints,
       SUM(serious) AS serious_complaints,
       SUM(deaths)  AS deaths,
       SUM(injured) AS injured
FROM per_complaint;

-- 2. Components with the most complaints and how dangerous they are
SELECT COMPONENT,
       COUNT(*) AS complaints,
       SUM(SERIOUS) AS serious,
       ROUND(100 * SUM(SERIOUS) / COUNT(*), 1) AS serious_pct
FROM complaints
GROUP BY COMPONENT
ORDER BY complaints DESC
LIMIT 15;

-- 3. Makes (with at least 5,000 records) ranked by share of serious complaints
SELECT MAKETXT,
       COUNT(*) AS complaints,
       ROUND(100 * SUM(SERIOUS) / COUNT(*), 1) AS serious_pct
FROM complaints
GROUP BY MAKETXT
HAVING COUNT(*) >= 5000
ORDER BY serious_pct DESC;

-- 4. Year-over-year trend using a window function
WITH yearly AS (
    SELECT RECEIVED_YEAR, COUNT(DISTINCT ODINO) AS complaints
    FROM complaints
    GROUP BY RECEIVED_YEAR
)
SELECT RECEIVED_YEAR,
       complaints,
       LAG(complaints) OVER (ORDER BY RECEIVED_YEAR) AS prev_year,
       ROUND(100 * (complaints - LAG(complaints) OVER (ORDER BY RECEIVED_YEAR))
             / LAG(complaints) OVER (ORDER BY RECEIVED_YEAR), 1) AS yoy_pct
FROM yearly
ORDER BY RECEIVED_YEAR;