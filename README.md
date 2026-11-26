# Texas Energy Consumption & Demand Analysis

## About the Project

For this project, I analyzed historical electricity demand in Texas and explored how temperature affects electricity usage.

I used ERCOT electricity demand data and historical weather data from four Texas cities: Houston, Dallas, Pearland, and San Antonio.

My goal was to find patterns in electricity demand, compare seasonal and daily usage, and see how changes in temperature relate to electricity demand across Texas.

The dataset contains approximately 99,000 hourly electricity demand records from July 2015 to November 2026.

## Tools Used

- Python
- Pandas
- Matplotlib
- SQL
- PostgreSQL
- PyCharm
- Git and GitHub

## Data Sources

- **ERCOT:** Historical electricity demand data.
- **Open-Meteo:** Historical weather and temperature data.

I collected hourly temperature data for Houston, Dallas, Pearland, and San Antonio and combined it with the ERCOT dataset using timestamps.

## What I Analyzed

### 1. Electricity Demand Over Time

I looked at how electricity demand changed throughout the years, months, seasons, and hours of the day.

### 2. Weekdays vs. Weekends

I compared average electricity demand on weekdays and weekends to see if there was a noticeable difference.

### 3. Temperature and Electricity Demand

I compared temperatures from the four selected cities with statewide ERCOT electricity demand.

I also grouped temperatures into ranges to see how demand changed during colder, moderate, and hotter conditions.

### 4. Seasonal Temperature Analysis

I compared average temperatures in Houston, Dallas, Pearland, and San Antonio across the four seasons.

### 5. Statistical Analysis

I used Pearson correlation, Spearman correlation, and R-squared values to better understand the relationship between temperature and electricity demand.

I also compared linear and quadratic models to see which one better represented the relationship.

### 6. SQL Analysis

I imported the combined dataset into PostgreSQL and wrote SQL queries to repeat several of my Python analyses.

This helped me practice working with databases and analyzing data using SQL.

## Some Results I Found

- The highest recorded electricity demand was **91,075 MW**, on July 22, 2026, at 6 PM.
- Summer had the highest average demand at approximately **56,875.76 MW**.
- Winter had the lowest average demand at approximately **42,628.62 MW**.
- Weekday demand averaged approximately **47,782 MW**, compared with **45,827 MW** on weekends.
- Dallas had the highest temperature correlation with statewide electricity demand among the four cities, at **0.560**.
- Quadratic models fit the temperature-demand relationship better than linear models in my analysis.

## Project Files

- `data/` - Raw and processed datasets.
- `images/` - Charts and visualizations created during the project.
- `sql_queries/` - SQL queries used for the PostgreSQL analysis.
- `data_exploration.py` - Main data exploration and analysis.
- `statistical_analysis.py` - Statistical analysis and model comparisons.
- `sql_analysis.py` - Python script used to run SQL queries.
- `dowload_weather.py` - Weather data collection script.
- `validate_weather.py` - Weather dataset validation.
- `project_findings.txt` - Notes and findings from the analysis.

## What I Learned

While working on this project, I gained experience with:

- Cleaning and organizing datasets using Python.
- Working with pandas to analyze data.
- Combining datasets from different sources.
- Creating charts to understand data patterns.
- Writing SQL queries and working with PostgreSQL.
- Using statistical methods to study relationships between variables.
- Working through errors and debugging my code.

## Limitations

ERCOT electricity demand represents statewide demand, not electricity consumption for each individual city. The four cities' temperatures were used as weather indicators when comparing them with statewide demand.

Also, correlation does not necessarily mean that temperature directly causes changes in electricity demand. Other factors can influence electricity usage.

## Author

**Loleke**

University of Houston  
Mathematics – Data Science