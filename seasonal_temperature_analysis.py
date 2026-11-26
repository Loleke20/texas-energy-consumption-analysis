
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "data/processed/ercot_weather_merged.csv"
)

seasons = ["Winter", "Spring", "Summer", "Fall"]

seasonal_demand = df.groupby(
    "Season"
).agg(
    Average_Demand=("Demand", "mean"),
    Number_of_Records=("Demand", "count")
).reindex(seasons).reset_index()

seasonal_demand["Average_Demand"] = (
    seasonal_demand["Average_Demand"].round(2)
)

print("\nAVERAGE ELECTRICITY DEMAND BY SEASON")
print(seasonal_demand.to_string(index=False))

city_columns = [
    "Houston_Temperature_F",
    "Dallas_Temperature_F",
    "Pearland_Temperature_F",
    "San Antonio_Temperature_F"
]

seasonal_temperature = df.groupby(
    "Season"
)[city_columns].mean().reindex(seasons).round(2)

print("\nAVERAGE TEMPERATURE BY SEASON")
print(seasonal_temperature)

fig, axes = plt.subplots(1, 2, figsize=(15, 6))

axes[0].bar(
    seasonal_demand["Season"],
    seasonal_demand["Average_Demand"]
)

axes[0].set_title("Average ERCOT Electricity Demand by Season")
axes[0].set_xlabel("Season")
axes[0].set_ylabel("Average Demand (MW)")
axes[0].grid(axis="y", alpha=0.3)

seasonal_temperature.plot(
    kind="bar",
    ax=axes[1]
)

axes[1].set_title("Average Temperature by Season")
axes[1].set_xlabel("Season")
axes[1].set_ylabel("Temperature (°F)")
axes[1].legend(
    ["Houston", "Dallas", "Pearland", "San Antonio"]
)
axes[1].tick_params(axis="x", rotation=0)
axes[1].grid(axis="y", alpha=0.3)

fig.suptitle(
    "Texas Seasonal Electricity Demand and Temperature Analysis",
    fontsize=15
)

plt.tight_layout()

plt.savefig(
    "images/seasonal_temperature_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

seasonal_demand.to_csv(
    "data/processed/seasonal_demand_analysis.csv",
    index=False
)

seasonal_temperature.to_csv(
    "data/processed/seasonal_temperature_analysis.csv"
)

print("\nSEASONAL ANALYSIS COMPLETED.")