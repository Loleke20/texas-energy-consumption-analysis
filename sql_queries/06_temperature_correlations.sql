SELECT
    ROUND(CORR("Houston_Temperature_F", "Demand")::numeric, 3) AS houston_correlation,
    ROUND(CORR("Dallas_Temperature_F", "Demand")::numeric, 3) AS dallas_correlation,
    ROUND(CORR("Pearland_Temperature_F", "Demand")::numeric, 3) AS pearland_correlation,
    ROUND(CORR("San Antonio_Temperature_F", "Demand")::numeric, 3) AS san_antonio_correlation
FROM public.ercot_weather
WHERE "Demand" IS NOT NULL;