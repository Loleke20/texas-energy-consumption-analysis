
import pandas as pd

# Load the combined dataset
df = pd.read_csv(
    "data/processed/ercot_weather_merged.csv"
)

# Select electricity demand and city temperature columns
columns = [
    "Demand",
    "Houston_Temperature_F",
    "Dallas_Temperature_F",
    "Pearland_Temperature_F",
    "San Antonio_Temperature_F"
]

analysis_df = df[columns].copy()

# Calculate correlations
correlations = analysis_df.corr()

print("\nCORRELATION BETWEEN TEMPERATURE AND ELECTRICITY DEMAND:")
print(correlations["Demand"].drop("Demand").sort_values(ascending=False).round(3))

# Display basic statistics
print("\nAVERAGE TEMPERATURE BY CITY:")
print(analysis_df[
    columns[1:]
].mean().round(2))

print("\nAVERAGE ELECTRICITY DEMAND:")
print(round(analysis_df["Demand"].mean(), 2))