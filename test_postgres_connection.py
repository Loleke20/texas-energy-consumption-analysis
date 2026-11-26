
import psycopg2
from getpass import getpass

password = input("Enter PostgreSQL password: ")

connection = psycopg2.connect(
    host="localhost",
    port="5432",
    database="texas_energy_analysis",
    user="postgres",
    password=password
)

cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM public.ercot_weather;")

result = cursor.fetchone()

print("PostgreSQL connection successful!")
print("Total records:", result[0])

cursor.close()
connection.close()
