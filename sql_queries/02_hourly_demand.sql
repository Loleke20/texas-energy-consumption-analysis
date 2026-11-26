SELECT
    "Hour",
    ROUND(AVG("Demand")::numeric, 2) AS average_demand,
    COUNT("Demand") AS records
FROM public.ercot_weather
WHERE "Demand" IS NOT NULL
GROUP BY "Hour"
ORDER BY "Hour";