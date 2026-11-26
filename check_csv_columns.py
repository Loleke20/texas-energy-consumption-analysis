import pandas as pd

df = pd.read_csv("data/processed/ercot_weather_merged.csv", nrows=5)

print(df.dtypes.to_string())