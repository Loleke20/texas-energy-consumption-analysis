
import requests
import pandas as pd


cities = {
    "Houston": {"latitude": 29.7604, "longitude": -95.3698},
    "Dallas": {"latitude": 32.7767, "longitude": -96.7970},
    "Pearland": {"latitude": 29.5636, "longitude": -95.2860},
    "San Antonio": {"latitude": 29.4241, "longitude": -98.4936}
}

all_weather = []

for city, coordinates in cities.items():

    print(f"\nDownloading weather data for {city}...")

    url = "https://archive-api.open-meteo.com/v1/archive"

    parameters = {
        "latitude": coordinates["latitude"],
        "longitude": coordinates["longitude"],
        "start_date": "2015-07-01",
        "end_date": "2026-11-14",
        "hourly": "temperature_2m",
        "temperature_unit": "fahrenheit",
        "timezone": "GMT",
        "models": "era5"
    }

    response = requests.get(url, params=parameters, timeout=120)

    response.raise_for_status()

    weather_data = response.json()

    city_df = pd.DataFrame({
        "UTC time": weather_data["hourly"]["time"],
        "Temperature_F": weather_data["hourly"]["temperature_2m"]
    })

    city_df["UTC time"] = pd.to_datetime(city_df["UTC time"])

    city_df["City"] = city

    all_weather.append(city_df)

    print(f"{city}: {len(city_df)} hourly records downloaded.")

# Combine all four cities
weather_df = pd.concat(all_weather, ignore_index=True)

# Export weather data
weather_df.to_csv(
    "data/raw/weather/texas_historical_weather.csv",
    index=False
)

print("\nWEATHER DOWNLOAD COMPLETED!")
print("Total records:", len(weather_df))
print(weather_df.head())
