USE nhtsa;

-- A. Top 3 failing components for the biggest makes (window function)
WITH make_comp AS (
    SELECT MAKETXT, COMPONENT, COUNT(*) AS complaints
    FROM complaints
    WHERE MAKETXT IN ('FORD','CHEVROLET','HONDA','HYUNDAI','JEEP','TOYOTA','TESLA')
    GROUP BY MAKETXT, COMPONENT
),
ranked AS (
    SELECT MAKETXT, COMPONENT, complaints,
           RANK() OVER (PARTITION BY MAKETXT ORDER BY complaints DESC) AS rnk
    FROM make_comp
)
SELECT MAKETXT, COMPONENT, complaints, rnk
FROM ranked
WHERE rnk <= 3
ORDER BY MAKETXT, rnk;

-- B. Do failures get more dangerous at different mileages?
SELECT MILEAGE_BAND,
       COUNT(*) AS complaints,
       ROUND(100 * SUM(SERIOUS) / COUNT(*), 1) AS serious_pct
FROM complaints
WHERE MILEAGE_BAND IS NOT NULL AND MILEAGE_BAND <> ''
GROUP BY MILEAGE_BAND
ORDER BY FIELD(MILEAGE_BAND, '0-10K', '10-30K', '30-60K', '60-100K', '100K+');

-- C. Fastest-growing components, 2021 vs 2025 (both full years)
WITH c AS (
    SELECT COMPONENT, RECEIVED_YEAR, COUNT(*) AS n
    FROM complaints
    WHERE RECEIVED_YEAR IN (2021, 2025)
    GROUP BY COMPONENT, RECEIVED_YEAR
),
p AS (
    SELECT COMPONENT,
           SUM(CASE WHEN RECEIVED_YEAR = 2021 THEN n END) AS y2021,
           SUM(CASE WHEN RECEIVED_YEAR = 2025 THEN n END) AS y2025
    FROM c
    GROUP BY COMPONENT
)
SELECT COMPONENT, y2021, y2025,
       ROUND(100 * (y2025 - y2021) / y2021, 1) AS growth_pct
FROM p
WHERE y2021 >= 1000
ORDER BY growth_pct DESC
LIMIT 10;