SELECT
    LEFT("Local date", 4) AS year,
    ROUND(AVG("Demand")::numeric, 2) AS average_demand,
    COUNT("Demand") AS records
FROM public.ercot_weather
WHERE "Demand" IS NOT NULL
GROUP BY LEFT("Local date", 4)
ORDER BY year;