
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/ercot_weather_merged.csv")

cities = {
    "Houston": "Houston_Temperature_F",
    "Dallas": "Dallas_Temperature_F",
    "Pearland": "Pearland_Temperature_F",
    "San Antonio": "San Antonio_Temperature_F"
}

results = []

for city, temperature_column in cities.items():

    city_data = df[
        [temperature_column, "Demand"]
    ].dropna()

    temperature = city_data[temperature_column].to_numpy()
    demand = city_data["Demand"].to_numpy()

    pearson_correlation = city_data[
        temperature_column
    ].corr(city_data["Demand"])

    spearman_correlation = city_data[
        temperature_column
    ].corr(city_data["Demand"], method="spearman")

    linear_coefficients = np.polyfit(
        temperature, demand, 1
    )

    linear_predictions = np.polyval(
        linear_coefficients, temperature
    )

    quadratic_coefficients = np.polyfit(
        temperature, demand, 2
    )

    quadratic_predictions = np.polyval(
        quadratic_coefficients, temperature
    )

    total_variation = np.sum(
        (demand - np.mean(demand)) ** 2
    )

    linear_r2 = 1 - (
        np.sum((demand - linear_predictions) ** 2)
        / total_variation
    )

    quadratic_r2 = 1 - (
        np.sum((demand - quadratic_predictions) ** 2)
        / total_variation
    )

    results.append({
        "City": city,
        "Pearson_Correlation": pearson_correlation,
        "Spearman_Correlation": spearman_correlation,
        "Linear_R2": linear_r2,
        "Quadratic_R2": quadratic_r2,
        "Records": len(city_data)
    })

results_df = pd.DataFrame(results)

numeric_columns = [
    "Pearson_Correlation",
    "Spearman_Correlation",
    "Linear_R2",
    "Quadratic_R2"
]

results_df[numeric_columns] = results_df[numeric_columns].round(3)

print("\nSTATISTICAL ANALYSIS: TEMPERATURE AND ELECTRICITY DEMAND")
print(results_df.to_string(index=False))

results_df.to_csv(
    "data/processed/statistical_analysis_results.csv",
    index=False
)

x = np.arange(len(results_df))
width = 0.35

plt.figure(figsize=(11, 6))

plt.bar(
    x - width / 2,
    results_df["Linear_R2"],
    width,
    label="Linear Model"
)

plt.bar(
    x + width / 2,
    results_df["Quadratic_R2"],
    width,
    label="Quadratic Model"
)

plt.xticks(x, results_df["City"])
plt.ylabel("R-squared")
plt.xlabel("City")
plt.title("Linear vs. Quadratic Models: Temperature and ERCOT Demand")
plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "images/linear_vs_quadratic_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nSTATISTICAL ANALYSIS COMPLETED.")
print("RESULTS SAVED: data/processed/statistical_analysis_results.csv")
print("CHART SAVED: images/linear_vs_quadratic_analysis.png")
