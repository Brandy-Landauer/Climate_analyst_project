import pandas as pd
import numpy as np

climate_data = pd.read_csv('Data/climate_2021_2025_all_cities_with_snowfall.csv')

print(climate_data.head())
print(climate_data.info())
print(climate_data.duplicated().any())
print(climate_data['city'].unique())
print("lowest ", climate_data['temperature_c'].min())
print("highest ", climate_data['temperature_c'].max())
# I don't appear to have any null values
# I do want to change the datetime column data type

climate_data['datetime'] = pd.to_datetime(climate_data['datetime'])
print(climate_data.info())

climate_data['month_num'] = climate_data['datetime'].dt.month
climate_data['month_name'] = climate_data['datetime'].dt.strftime('%b')
climate_data['year'] = climate_data['datetime'].dt.year
climate_data['date'] = climate_data['datetime'].dt.date

monthly_temps = climate_data.groupby(
    ['month_num', 'month_name', 'year', 'city'])['temperature_c'].agg(
        mean_temp = 'mean', min_temp = 'min', max_temp = 'max'
        ).reset_index()
    
print(monthly_temps.info())
print(monthly_temps.head())
print(monthly_temps.tail())

daily_temps = climate_data.groupby(
    ['date', 'city'])['temperature_c'].agg(
        mean_temp = 'mean', min_temp = 'min', max_temp = 'max'
        ).reset_index()

print(daily_temps.info())
print(daily_temps.head())
print(daily_temps.tail())

hourly_cold_temp = climate_data['temperature_c'].between(-50, 7, inclusive="left")

pct_hourly_cold_temp = (hourly_cold_temp.groupby(climate_data['city']).mean() * 100).sort_values(ascending= False)
print(pct_hourly_cold_temp)

hourly_comfort_temp = climate_data['temperature_c'].between(7, 22, inclusive="left")

pct_hourly_comfort_temp = (hourly_comfort_temp.groupby(climate_data['city']).mean() * 100).sort_values(ascending= False)
print(pct_hourly_comfort_temp)

hourly_discomfort_temp = climate_data['temperature_c'].between(22, 30, inclusive="left")

pct_hourly_discomfort = (hourly_discomfort_temp.groupby(climate_data['city']).mean() * 100).sort_values(ascending= True)
print(pct_hourly_discomfort)

hourly_30_and_above = climate_data['temperature_c'].between(30, 50, inclusive="left")

pct_hourly_30_and_above = (hourly_30_and_above.groupby(climate_data['city']).mean() * 100).sort_values(ascending= True)
print(pct_hourly_30_and_above)

