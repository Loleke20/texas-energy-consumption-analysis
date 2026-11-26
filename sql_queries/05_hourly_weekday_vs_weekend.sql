SELECT
    "Hour",
    "Day Type",
    ROUND(AVG("Demand")::numeric, 2) AS average_demand,
    COUNT("Demand") AS records
FROM public.ercot_weather
WHERE "Demand" IS NOT NULL
GROUP BY "Hour", "Day Type"
ORDER BY "Hour", "Day Type";