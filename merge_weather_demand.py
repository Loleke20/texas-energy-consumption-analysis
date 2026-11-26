
import pandas as pd
from pathlib import Path

# Load the cleaned ERCOT electricity dataset
demand_file = Path("data/processed/ercot_demand_cleaned.csv")
demand = pd.read_csv(demand_file, parse_dates=["UTC time"])

# Load the historical weather dataset
weather_file = Path("data/raw/weather/texas_historical_weather.csv")
weather = pd.read_csv(weather_file, parse_dates=["UTC time"])

# Reshape weather data: one row per timestamp, one column per city
weather_wide = weather.pivot(
    index="UTC time",
    columns="City",
    values="Temperature_F"
)

# Rename the temperature columns
weather_wide.columns = [
    f"{city}_Temperature_F" for city in weather_wide.columns
]

weather_wide = weather_wide.reset_index()

# Combine ERCOT demand with the weather data
merged = demand.merge(
    weather_wide,
    on="UTC time",
    how="left",
    indicator=True
)

# Check how many ERCOT records matched weather data
print("\nWEATHER MATCHING RESULTS:")
print(merged["_merge"].value_counts())
# Inspect ERCOT records without matching weather data
unmatched = merged[merged["_merge"] == "left_only"]

print("\nUNMATCHED ERCOT TIMESTAMPS:")
print(unmatched[["UTC time", "Local date", "Local time"]])

print("\nNUMBER OF UNMATCHED RECORDS:")
print(len(unmatched))

# Remove the merge indicator
merged = merged.drop(columns=["_merge"])

# Display the combined dataset
print("\nFIRST FIVE ROWS:")
print(merged.head())

print("\nCOMBINED DATASET INFORMATION:")
print(merged.info())

print("\nMISSING VALUES:")
print(merged.isna().sum())

# Save the combined dataset
output_file = Path("data/processed/ercot_weather_merged.csv")
merged.to_csv(output_file, index=False)

print("\nCOMBINED DATASET SAVED TO:")
print(output_file)