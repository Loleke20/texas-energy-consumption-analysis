SELECT
    "Local date",
    "Local time",
    "Demand"
FROM public.ercot_weather
WHERE "Demand" IS NOT NULL
ORDER BY "Demand" DESC
LIMIT 10;