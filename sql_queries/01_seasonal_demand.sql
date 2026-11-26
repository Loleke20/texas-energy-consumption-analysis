SELECT
    "Season",
    ROUND(AVG("Demand")::numeric, 2) AS average_demand,
    COUNT("Demand") AS records
FROM public.ercot_weather
WHERE "Demand" IS NOT NULL
GROUP BY "Season"
ORDER BY
    CASE "Season"
        WHEN 'Winter' THEN 1
        WHEN 'Spring' THEN 2
        WHEN 'Summer' THEN 3
        WHEN 'Fall' THEN 4
    END;