SELECT
    CASE
        WHEN "San Antonio_Temperature_F" < 30 THEN 'Below 30'
        WHEN "San Antonio_Temperature_F" < 40 THEN '30-40'
        WHEN "San Antonio_Temperature_F" < 50 THEN '40-50'
        WHEN "San Antonio_Temperature_F" < 60 THEN '50-60'
        WHEN "San Antonio_Temperature_F" < 70 THEN '60-70'
        WHEN "San Antonio_Temperature_F" < 80 THEN '70-80'
        WHEN "San Antonio_Temperature_F" < 90 THEN '80-90'
        WHEN "San Antonio_Temperature_F" < 100 THEN '90-100'
        ELSE 'Above 100'
    END AS temperature_range,
    ROUND(AVG("Demand")::numeric, 2) AS average_demand,
    COUNT("Demand") AS records,
    CASE
        WHEN "San Antonio_Temperature_F" < 30 THEN 1
        WHEN "San Antonio_Temperature_F" < 40 THEN 2
        WHEN "San Antonio_Temperature_F" < 50 THEN 3
        WHEN "San Antonio_Temperature_F" < 60 THEN 4
        WHEN "San Antonio_Temperature_F" < 70 THEN 5
        WHEN "San Antonio_Temperature_F" < 80 THEN 6
        WHEN "San Antonio_Temperature_F" < 90 THEN 7
        WHEN "San Antonio_Temperature_F" < 100 THEN 8
        ELSE 9
    END AS sort_order
FROM public.ercot_weather
WHERE "Demand" IS NOT NULL
GROUP BY temperature_range, sort_order
ORDER BY sort_order;