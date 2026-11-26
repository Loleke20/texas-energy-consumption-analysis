SELECT
    "Season",
    ROUND(AVG("Houston_Temperature_F")::numeric, 2) AS houston,
    ROUND(AVG("Dallas_Temperature_F")::numeric, 2) AS dallas,
    ROUND(AVG("Pearland_Temperature_F")::numeric, 2) AS pearland,
    ROUND(AVG("San Antonio_Temperature_F")::numeric, 2) AS san_antonio
FROM public.ercot_weather
GROUP BY "Season"
ORDER BY
    CASE "Season"
        WHEN 'Winter' THEN 1
        WHEN 'Spring' THEN 2
        WHEN 'Summer' THEN 3
        WHEN 'Fall' THEN 4
    END;