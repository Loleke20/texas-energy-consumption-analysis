
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("Texas Energy Demand Analysis")
print("Project environment is ready!")

# Load the Excel workbook
file_path = "data/raw/ercot_historical.xlsx"

# Check which sheets are inside the workbook
excel_file = pd.ExcelFile(file_path)

print("Available sheets:")
print(excel_file.sheet_names)

# Load the hourly electricity data
df = pd.read_excel(file_path, sheet_name="Published Hourly Data")

# Display the first five rows
print("\nFIRST FIVE ROWS OF THE DATASET:")
print(df.head())

# Display all column names
print("\nALL COLUMN NAMES:")
for column in df.columns:
    print(column)

# Display dataset dimensions
print("\nDATASET DIMENSIONS:")
print(df.shape)

# Display data types
print("\nDATA TYPES:")
df.info()

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum().sort_values(ascending=False))

print("\nEARLIEST DATE:")
print(df["Local date"].min())

print("\nLATEST DATE:")
print(df["Local date"].max())

print("\nDEMAND STATISTICS:")

print("Average demand:", df["Demand"].mean())
print("Maximum demand:", df["Demand"].max())
print("Minimum demand:", df["Demand"].min())

print("\nDEMAND COMPARISON:")

print("Reported demand average:", df["Demand"].mean())

print("Adjusted demand average:", df["Adjusted demand"].mean())

print("Forecast average:", df["Demand forecast"].mean())



# Calculate average electricity demand for each day
daily_demand = df.groupby("Local date")["Demand"].mean()

# Create the chart
plt.figure(figsize=(14, 6))

plt.plot(
    daily_demand.index,
    daily_demand.values,
    linewidth=0.8
)

# Add chart title and labels
plt.title("ERCOT Daily Average Electricity Demand (2015-2026)")
plt.xlabel("Date")
plt.ylabel("Average Electricity Demand (MW)")

# Improve chart appearance
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Display the chart
plt.show()


# Extract the month from each date
df["Month"] = df["Local date"].dt.month

# Calculate average demand for each month
monthly_demand = df.groupby("Month")["Demand"].mean()

# Display results
print("\nAVERAGE ELECTRICITY DEMAND BY MONTH:")
print(monthly_demand)

plt.figure(figsize=(12, 6))

plt.bar(monthly_demand.index, monthly_demand.values)

plt.title("Average ERCOT Electricity Demand by Month")
plt.xlabel("Month")
plt.ylabel("Average Electricity Demand (MW)")

plt.xticks(
    range(1, 13),
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
)

plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()


print("\nHOUR VALUES:")
print(sorted(df["Hour"].dropna().unique()))

print("\nHOUR DATA TYPE:")
print(df["Hour"].dtype)


print("\nRECORDS WHERE HOUR = 25:")

hour_25 = df[df["Hour"] == 25]

print(
    hour_25[
        ["UTC time", "Local date", "Local time", "Time zone", "Hour", "Demand"]
    ].head(10)
)

print("\nNUMBER OF HOUR 25 RECORDS:")
print(len(hour_25))

regular_hours = df[df["Hour"].between(1, 24)].copy()

hourly_demand = regular_hours.groupby("Hour")["Demand"].mean()

# Display the results
print("\nAVERAGE ELECTRICITY DEMAND BY HOUR:")
print(hourly_demand)

# Display the number of observations for each hour
print("\nNUMBER OF OBSERVATIONS BY HOUR:")
print(regular_hours.groupby("Hour")["Demand"].count())

plt.figure(figsize=(12, 6))

plt.plot(
    hourly_demand.index,
    hourly_demand.values,
    marker="o"
)

plt.title("Average ERCOT Electricity Demand by Hour")
plt.xlabel("Reported Hour (1–24)")
plt.ylabel("Average Electricity Demand (MW)")

plt.xticks(range(1, 25))
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()


# Convert Local date into datetime format if necessary
df["Local date"] = pd.to_datetime(df["Local date"])

# Identify the day of the week
df["Day of Week"] = df["Local date"].dt.dayofweek

# Create a weekday/weekend category
df["Day Type"] = df["Day of Week"].apply(
    lambda day: "Weekend" if day >= 5 else "Weekday"
)

# Calculate average electricity demand
day_demand = df.groupby("Day Type")["Demand"].mean()

# Display the results
print("\nAVERAGE DEMAND: WEEKDAY VS WEEKEND")
print(day_demand)

# Create the bar chart
plt.figure(figsize=(8, 6))

plt.bar(day_demand.index, day_demand.values)

plt.title("Average ERCOT Electricity Demand: Weekday vs Weekend")
plt.xlabel("Day Type")
plt.ylabel("Average Electricity Demand (MW)")

plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()


# Create a function to identify the season
def get_season(month):
    if month in [12, 1, 2]:
        return "Winter"
    elif month in [3, 4, 5]:
        return "Spring"
    elif month in [6, 7, 8]:
        return "Summer"
    else:
        return "Fall"


# Apply the function to each date
df["Season"] = df["Local date"].dt.month.apply(get_season)

# Calculate average demand by season
seasonal_demand = df.groupby("Season")["Demand"].mean()

# Put seasons in calendar order
seasonal_demand = seasonal_demand.reindex(
    ["Winter", "Spring", "Summer", "Fall"]
)

# Display the results
print("\nAVERAGE ELECTRICITY DEMAND BY SEASON:")
print(seasonal_demand)

# Create the chart
plt.figure(figsize=(9, 6))

plt.bar(seasonal_demand.index, seasonal_demand.values)

plt.title("Average ERCOT Electricity Demand by Season")
plt.xlabel("Season")
plt.ylabel("Average Electricity Demand (MW)")

plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()


# Count missing values in every column
missing_values = df.isnull().sum()

# Calculate the percentage of missing values
missing_percentage = (df.isnull().mean() * 100).round(2)

# Create a summary table
missing_summary = pd.DataFrame({
    "Missing Values": missing_values,
    "Missing Percentage": missing_percentage
})

# Keep only columns with missing values
missing_summary = missing_summary[
    missing_summary["Missing Values"] > 0
]

# Sort from most missing to least missing
missing_summary = missing_summary.sort_values(
    by="Missing Percentage",
    ascending=False
)

# Display results
print("\nMISSING VALUES SUMMARY:")
print(missing_summary)

# Check for completely identical rows
duplicate_rows = df.duplicated().sum()

print("\nCOMPLETELY DUPLICATE ROWS:")
print(duplicate_rows)

# Check for repeated UTC timestamps
duplicate_timestamps = df.duplicated(
    subset=["UTC time"]
).sum()

print("\nDUPLICATE UTC TIMESTAMPS:")
print(duplicate_timestamps)


print("\nDATE AND TIME DATA TYPES:")

print("UTC time:", df["UTC time"].dtype)
print("Local date:", df["Local date"].dtype)
print("Local time:", df["Local time"].dtype)

print("\nFIRST FIVE TIMESTAMPS:")
print(df[["UTC time", "Local date", "Local time"]].head())


important_columns = [
    "UTC time",
    "Local date",
    "Local time",
    "Hour",
    "Demand",
    "Demand forecast",
    "Net generation",
    "Adjusted demand",
    "Adjusted net generation"
]

print("\nIMPORTANT COLUMN DATA QUALITY:")

for column in important_columns:
    print("\nColumn:", column)
    print("Missing values:", df[column].isnull().sum())
    print("Missing percentage:",
          round(df[column].isnull().mean() * 100, 2), "%")

# Display all columns with missing values

print("\nFULL MISSING VALUES REPORT:")

print(missing_summary.to_string())


# Create a separate working copy of the dataset
df_clean = df.copy()

# Record the number of columns before cleaning
columns_before = df_clean.shape[1]

# Remove columns that contain no values at all
df_clean = df_clean.dropna(axis=1, how="all")

# Record the number of columns after cleaning
columns_after = df_clean.shape[1]

# Calculate how many columns were removed
columns_removed = columns_before - columns_after

# Display the results
print("\nEMPTY COLUMN CLEANING RESULTS:")
print("Columns before cleaning:", columns_before)
print("Columns after cleaning:", columns_after)
print("Completely empty columns removed:", columns_removed)

# Check the new dataset size
print("\nNEW DATASET SIZE:")
print(df_clean.shape)


print("\nIMPORTANT COLUMNS AFTER CLEANING:")

columns_to_check = [
    "UTC time",
    "Local date",
    "Local time",
    "Hour",
    "Demand",
    "Demand forecast",
    "Net generation",
    "Adjusted demand",
    "Adjusted net generation"
]

print(df_clean[columns_to_check].isnull().sum())


# Find rows where Demand is missing
missing_demand = df_clean[df_clean["Demand"].isna()].copy()

# Display how many records are affected
print("\nMISSING DEMAND INVESTIGATION:")
print("Total records with missing demand:", len(missing_demand))

# Check whether other important columns have values
print("\nOTHER AVAILABLE VALUES IN THESE RECORDS:")

columns_to_check = [
    "UTC time",
    "Local date",
    "Local time",
    "Hour",
    "Demand",
    "Demand forecast",
    "Net generation",
    "Adjusted demand",
    "Adjusted net generation"
]

print(missing_demand[columns_to_check].isnull().sum())

# Display the first 15 records with missing demand
print("\nFIRST 15 RECORDS WITH MISSING DEMAND:")
print(missing_demand[columns_to_check].head(15))

# Check whether demand forecast is available
forecast_available = missing_demand["Demand forecast"].notna().sum()

print("\nRECORDS WITH FORECAST AVAILABLE:")
print(forecast_available)


# Count missing demand records by date
missing_by_date = (
    missing_demand.groupby("Local date")
    .size()
    .sort_values(ascending=False)
)

print("\nDATES WITH THE MOST MISSING DEMAND RECORDS:")
print(missing_by_date.head(20))

# Find the first and last missing-demand timestamps
print("\nFIRST MISSING DEMAND TIMESTAMP:")
print(missing_demand["UTC time"].min())

print("\nLAST MISSING DEMAND TIMESTAMP:")
print(missing_demand["UTC time"].max())

# Count the number of different dates affected
print("\nNUMBER OF DIFFERENT DATES AFFECTED:")
print(missing_demand["Local date"].nunique())

# Check the total number of missing-demand records
print("\nTOTAL MISSING DEMAND RECORDS:")
print(len(missing_demand))


# Keep only records with actual electricity demand
df_demand = df_clean.dropna(subset=["Demand"]).copy()

# Compare the original and analysis-ready datasets
print("\nDEMAND DATASET CLEANING RESULTS:")

print("Original cleaned dataset:", df_clean.shape)

print("Analysis-ready demand dataset:", df_demand.shape)

print("Records excluded:", len(df_clean) - len(df_demand))

# Check for remaining missing demand values
print("\nMISSING DEMAND AFTER CLEANING:")
print(df_demand["Demand"].isnull().sum())

# Check the demand statistics
print("\nUPDATED DEMAND STATISTICS:")
print(df_demand["Demand"].describe())


df_demand.to_csv(
    "data/processed/ercot_demand_cleaned.csv",
    index=False
)

print("\nCLEANED DATASET EXPORTED SUCCESSFULLY!")


# Extract the year from the local date
df_demand["Year"] = pd.to_datetime(df_demand["Local date"]).dt.year

# Calculate average demand for each year
yearly_demand = df_demand.groupby("Year")["Demand"].mean()

# Display the results
print("\nAVERAGE ELECTRICITY DEMAND BY YEAR:")
print(yearly_demand)


plt.figure(figsize=(12, 6))

plt.plot(
    yearly_demand.index,
    yearly_demand.values,
    marker="o",
    linewidth=2
)

plt.title("Average Electricity Demand in Texas by Year")
plt.xlabel("Year")
plt.ylabel("Average Demand (MW)")

plt.xticks(yearly_demand.index)
plt.grid(True)

plt.tight_layout()
plt.show()


plt.figure(figsize=(12, 6))

plt.plot(
    yearly_demand.index,
    yearly_demand.values,
    marker="o",
    linewidth=2
)

plt.title("Average ERCOT Electricity Demand by Year")
plt.xlabel("Year")
plt.ylabel("Average Electricity Demand (MW)")

plt.xticks(yearly_demand.index)
plt.grid(True)

plt.tight_layout()
plt.show()

yearly_coverage = df_demand.groupby("Year").agg(
    First_Date=("Local date", "min"),
    Last_Date=("Local date", "max"),
    Number_of_Records=("Demand", "count")
)

print("\nYEARLY DATA COVERAGE:")
print(yearly_coverage)


complete_years = df_demand[
    df_demand["Year"].between(2019, 2024)
].copy()

complete_yearly_demand = (
    complete_years.groupby("Year")["Demand"].mean()
)

print("\nAVERAGE DEMAND FOR COMPLETE YEARS:")
print(complete_yearly_demand)

# Create a line chart
plt.figure(figsize=(12, 6))

plt.plot(
    complete_yearly_demand.index,
    complete_yearly_demand.values,
    marker="o",
    linewidth=2
)

plt.title("Average ERCOT Electricity Demand (2019–2024)")
plt.xlabel("Year")
plt.ylabel("Average Demand (MW)")

plt.xticks(complete_yearly_demand.index)
plt.grid(True)

plt.tight_layout()
plt.savefig("images/yearly_demand.png", dpi=300, bbox_inches="tight")
plt.show()


top_10_demand = df_demand.nlargest(10, "Demand")

print("\nTOP 10 HIGHEST ELECTRICITY DEMAND OBSERVATIONS:")

print(
    top_10_demand[
        ["UTC time", "Local date", "Local time", "Demand"]
    ]
)

top_10_demand = df_demand.nlargest(10, "Demand")

print("\nTOP 10 HIGHEST ELECTRICITY DEMAND OBSERVATIONS:")

print(
    top_10_demand[
        ["UTC time", "Local date", "Local time", "Demand"]
    ].to_string(index=False)
)


plt.figure(figsize=(12, 6))

labels = (
    top_10_demand["Local date"].dt.strftime("%b %d")
    + " "
    + top_10_demand["Local time"].dt.strftime("%I %p")
)

plt.bar(labels, top_10_demand["Demand"])

plt.title("Top 10 Highest ERCOT Electricity Demand Observations")
plt.xlabel("Date and Local Time")
plt.ylabel("Electricity Demand (MW)")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("images/top_10_demand.png", dpi=300, bbox_inches="tight")
plt.show()


df_demand["Month"] = pd.to_datetime(
    df_demand["Local date"]
).dt.month

monthly_demand = df_demand.groupby("Month")["Demand"].mean()

print("\nAVERAGE ELECTRICITY DEMAND BY MONTH:")
print(monthly_demand)


plt.figure(figsize=(12, 6))

plt.bar(monthly_demand.index, monthly_demand.values)

plt.title("Average ERCOT Electricity Demand by Month")
plt.xlabel("Month")
plt.ylabel("Average Electricity Demand (MW)")

plt.xticks(
    range(1, 13),
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
)

plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "images/monthly_demand.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


def assign_season(month):

    if month in [12, 1, 2]:
        return "Winter"

    elif month in [3, 4, 5]:
        return "Spring"

    elif month in [6, 7, 8]:
        return "Summer"

    else:
        return "Fall"


df_demand["Season"] = df_demand["Month"].apply(assign_season)

seasonal_demand = df_demand.groupby("Season")["Demand"].mean()

# Arrange seasons in calendar order
seasonal_demand = seasonal_demand.reindex(
    ["Winter", "Spring", "Summer", "Fall"]
)

print("\nAVERAGE ELECTRICITY DEMAND BY SEASON:")
print(seasonal_demand)


plt.figure(figsize=(10, 6))

plt.bar(
    seasonal_demand.index,
    seasonal_demand.values
)

plt.title("Average ERCOT Electricity Demand by Season")
plt.xlabel("Season")
plt.ylabel("Average Electricity Demand (MW)")

plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "images/seasonal_demand.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


df_demand["Day_of_Week"] = pd.to_datetime(
    df_demand["Local date"]
).dt.dayofweek

df_demand["Day_Type"] = df_demand["Day_of_Week"].apply(
    lambda day: "Weekend" if day >= 5 else "Weekday"
)

day_type_demand = df_demand.groupby("Day_Type")["Demand"].mean()

print("\nAVERAGE ELECTRICITY DEMAND: WEEKDAY VS WEEKEND")
print(day_type_demand)


plt.figure(figsize=(9, 6))

plt.bar(
    day_type_demand.index,
    day_type_demand.values
)

plt.title("Average ERCOT Electricity Demand: Weekday vs Weekend")
plt.xlabel("Day Type")
plt.ylabel("Average Electricity Demand (MW)")

plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "images/weekday_vs_weekend.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


df_demand["Day_Name"] = pd.to_datetime(
    df_demand["Local date"]
).dt.day_name()

daily_demand = df_demand.groupby("Day_Name")["Demand"].mean()

# Arrange days in calendar order
day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

daily_demand = daily_demand.reindex(day_order)

print("\nAVERAGE ELECTRICITY DEMAND BY DAY OF THE WEEK:")
print(daily_demand)


plt.figure(figsize=(11, 6))

plt.bar(
    daily_demand.index,
    daily_demand.values
)

plt.title("Average ERCOT Electricity Demand by Day of the Week")
plt.xlabel("Day of the Week")
plt.ylabel("Average Electricity Demand (MW)")

plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "images/demand_by_day.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# Exclude Hour 25
regular_hours = df_demand[
    df_demand["Hour"].between(1, 24)
].copy()

# Calculate average demand for each hour and day type
hourly_day_type = regular_hours.groupby(
    ["Hour", "Day_Type"]
)["Demand"].mean().unstack()

print("\nAVERAGE HOURLY DEMAND: WEEKDAY VS WEEKEND")
print(hourly_day_type)


plt.figure(figsize=(12, 6))

plt.plot(
    hourly_day_type.index,
    hourly_day_type["Weekday"],
    marker="o",
    label="Weekday"
)

plt.plot(
    hourly_day_type.index,
    hourly_day_type["Weekend"],
    marker="o",
    label="Weekend"
)

plt.title("Hourly ERCOT Electricity Demand: Weekday vs Weekend")
plt.xlabel("Reported Hour (1–24)")
plt.ylabel("Average Electricity Demand (MW)")

plt.xticks(range(1, 25))
plt.xlim(1, 24)
plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()

plt.savefig(
    "images/hourly_weekday_vs_weekend.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()