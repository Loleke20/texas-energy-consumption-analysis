
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv(
    "data/processed/ercot_weather_merged.csv"
)

cities = {
    "Houston": "Houston_Temperature_F",
    "Dallas": "Dallas_Temperature_F",
    "Pearland": "Pearland_Temperature_F",
    "San Antonio": "San Antonio_Temperature_F"
}

print("\nCORRELATION BETWEEN TEMPERATURE AND ELECTRICITY DEMAND:")

for city, temperature_column in cities.items():

    correlation = df["Demand"].corr(df[temperature_column])

    print(f"{city}: {correlation:.3f}")

print("\nAVERAGE TEMPERATURE BY CITY:")

for city, temperature_column in cities.items():

    average_temperature = df[temperature_column].mean()

    print(f"{city}: {average_temperature:.2f} °F")

print("\nAVERAGE ELECTRICITY DEMAND:")
print(f"{df['Demand'].mean():.2f} MW")

fig, axes = plt.subplots(2, 2, figsize=(16, 10))

axes = axes.flatten()

for ax, (city, temperature_column) in zip(axes, cities.items()):

    # Get temperature and demand values
    x = df[temperature_column]
    y = df["Demand"]

    # Calculate correlation
    correlation = x.corr(y)

    # Create scatter plot
    ax.scatter(
        x,
        y,
        alpha=0.12,
        s=8
    )

    # Calculate and draw linear trendline
    slope, intercept = np.polyfit(x, y, 1)

    trendline = slope * x + intercept

    ax.plot(
        x,
        trendline,
        linewidth=2
    )

    # Add title and axis labels
    ax.set_title(
        f"{city} (Correlation: {correlation:.3f})",
        fontsize=12,
        pad=10
    )

    ax.set_xlabel("Temperature (°F)", fontsize=10)
    ax.set_ylabel("Electricity Demand (MW)", fontsize=10)

    ax.grid(True, alpha=0.3)

fig.suptitle(
    "Texas Electricity Demand vs. City Temperatures",
    fontsize=17,
    y=0.98
)

fig.supxlabel("Temperature (°F)", fontsize=12)
fig.supylabel("Electricity Demand (MW)", fontsize=12)

plt.tight_layout(
    rect=[0.06, 0.06, 1, 0.92],
    h_pad=3.5,
    w_pad=2.5
)

plt.savefig(
    "images/temperature_vs_demand.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nCHART SAVED: images/temperature_vs_demand.png")
