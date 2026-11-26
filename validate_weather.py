
import pandas as pd
from pathlib import Path

# Load the weather dataset
file_path = Path("data/raw/weather/texas_historical_weather.csv")

weather = pd.read_csv(file_path, parse_dates=["UTC time"])

# Display the first five rows
print("\nFIRST FIVE ROWS:")
print(weather.head())

# Check dataset information
print("\nDATASET INFORMATION:")
print(weather.info())

# Check records and date coverage for each city
print("\nCITY DATA SUMMARY:")
city_summary = weather.groupby("City").agg(
    Records=("Temperature_F", "size"),
    First_Date=("UTC time", "min"),
    Last_Date=("UTC time", "max"),
    Missing_Temperature=("Temperature_F", lambda x: x.isna().sum()),
    Unique_Timestamps=("UTC time", "nunique")
)

print(city_summary)

# Check duplicate records
duplicates = weather.duplicated(
    subset=["UTC time", "City"]
).sum()

print("\nDUPLICATE CITY/TIME RECORDS:")
print(duplicates)

# Check missing values
print("\nMISSING VALUES:")
print(weather.isna().sum())

# Check temperature range
print("\nTEMPERATURE RANGE:")
print(weather["Temperature_F"].min(), "to",
      weather["Temperature_F"].max(), "°F")
