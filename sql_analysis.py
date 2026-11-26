import psycopg2
import pandas as pd

password = input("Enter PostgreSQL password: ")

connection = psycopg2.connect(
    host="localhost",
    port="5432",
    database="texas_energy_analysis",
    user="postgres",
    password=password
)

query = """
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
"""

df = pd.read_sql_query(query, connection)

df = df.drop(columns=["sort_order"])

print("\nSAN ANTONIO ELECTRICITY DEMAND BY TEMPERATURE RANGE")
print(df)

connection.close()