
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "data/processed/ercot_weather_merged.csv"
)

temperature_bins = [
    float("-inf"),
    30, 40, 50, 60, 70, 80, 90, 100,
    float("inf")
]

temperature_labels = [
    "Below 30°F",
    "30–40°F",
    "40–50°F",
    "50–60°F",
    "60–70°F",
    "70–80°F",
    "80–90°F",
    "90–100°F",
    "Above 100°F"
]

df["Houston_Temperature_Range"] = pd.cut(
    df["Houston_Temperature_F"],
    bins=temperature_bins,
    labels=temperature_labels,
    right=False
)

temperature_analysis = df.groupby(
    "Houston_Temperature_Range",
    observed=False
).agg(
    Average_Demand=("Demand", "mean"),
    Number_of_Records=("Demand", "count")
).reset_index()

temperature_analysis["Average_Demand"] = (
    temperature_analysis["Average_Demand"].round(2)
)

print("\nHOUSTON: AVERAGE ELECTRICITY DEMAND BY TEMPERATURE RANGE")
print(temperature_analysis.to_string(index=False))

plt.figure(figsize=(12, 6))

plt.bar(
    temperature_analysis["Houston_Temperature_Range"].astype(str),
    temperature_analysis["Average_Demand"]
)

plt.title(
    "Average Texas Electricity Demand by Houston Temperature",
    fontsize=14
)

plt.xlabel("Houston Temperature Range", fontsize=11)
plt.ylabel("Average Electricity Demand (MW)", fontsize=11)

plt.xticks(rotation=35)
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "images/demand_by_temperature_range.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nCHART SAVED: images/demand_by_temperature_range.png")

temperature_analysis.to_csv(
    "data/processed/houston_temperature_demand_analysis.csv",
    index=False
)

print("RESULTS SAVED: data/processed/houston_temperature_demand_analysis.csv")
