
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "data/processed/ercot_weather_merged.csv"
)

cities = {
    "Dallas": "Dallas_Temperature_F",
    "Pearland": "Pearland_Temperature_F",
    "San Antonio": "San Antonio_Temperature_F"
}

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

all_results = []

fig, axes = plt.subplots(1, 3, figsize=(19, 6), sharey=True)

for ax, (city, temperature_column) in zip(axes, cities.items()):

    city_data = df.copy()

    city_data["Temperature_Range"] = pd.cut(
        city_data[temperature_column],
        bins=temperature_bins,
        labels=temperature_labels,
        right=False
    )

    temperature_analysis = city_data.groupby(
        "Temperature_Range",
        observed=False
    ).agg(
        Average_Demand=("Demand", "mean"),
        Number_of_Records=("Demand", "count")
    ).reset_index()

    temperature_analysis.insert(0, "City", city)

    temperature_analysis["Average_Demand"] = (
        temperature_analysis["Average_Demand"].round(2)
    )

    all_results.append(temperature_analysis)

    ax.bar(
        temperature_analysis["Temperature_Range"].astype(str),
        temperature_analysis["Average_Demand"]
    )

    ax.set_title(city, fontsize=13)
    ax.set_xlabel("Temperature Range (°F)")
    ax.tick_params(axis="x", rotation=45)
    ax.grid(axis="y", alpha=0.3)

    print(f"\n{city.upper()}: AVERAGE ELECTRICITY DEMAND BY TEMPERATURE RANGE")
    print(temperature_analysis.drop(columns="City").to_string(index=False))

axes[0].set_ylabel("Average Electricity Demand (MW)")

fig.suptitle(
    "Average ERCOT Electricity Demand by Temperature Range",
    fontsize=16
)

plt.tight_layout(rect=[0, 0, 1, 0.93])

plt.savefig(
    "images/demand_by_temperature_range_other_cities.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

final_results = pd.concat(all_results, ignore_index=True)

final_results.to_csv(
    "data/processed/other_cities_temperature_demand_analysis.csv",
    index=False
)

print("\nALL THREE CITY ANALYSES COMPLETED.")
print("CHART SAVED: images/demand_by_temperature_range_other_cities.png")
print("RESULTS SAVED: data/processed/other_cities_temperature_demand_analysis.csv")