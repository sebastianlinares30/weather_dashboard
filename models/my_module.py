def calculate_average_temperature(weather_dataframe):
    temperature_dataframe = weather_dataframe[['Location', 'MinTemp', 'MaxTemp']].copy()
    temperature_dataframe['AverageTemp'] = (temperature_dataframe['MinTemp'] + temperature_dataframe['MaxTemp']) / 2
    average_temperature = temperature_dataframe.groupby('Location')['AverageTemp'].mean()
    average_temperature = average_temperature.reset_index()
    average_temperature['AverageTemp'] = (average_temperature['AverageTemp'].round(2))

    return average_temperature

def calculate_city_temperature_summary(weather_dataframe, city):
    city_dataframe = weather_dataframe[weather_dataframe['Location'] == city]
    average_min_temp = city_dataframe['MinTemp'].mean()
    average_max_temp = city_dataframe['MaxTemp'].mean()
    city_dataframe = city_dataframe.copy()
    city_dataframe['AverageTemp'] = (city_dataframe['MinTemp'] + city_dataframe['MaxTemp']) / 2
    average_temp = city_dataframe['AverageTemp'].mean()

    return {
        'Location': city,
        'AverageMinTemp': round(average_min_temp, 2),
        'AverageMaxTemp': round(average_max_temp, 2),
        'AverageTemp': round(average_temp, 2),
        'TotalRecords': len(city_dataframe)
    }

def calculate_city_rainfall_summary(weather_dataframe, city):
    city_dataframe = weather_dataframe[weather_dataframe['Location'] == city]
    average_rainfall = city_dataframe['Rainfall'].mean()
    total_rainfall = city_dataframe['Rainfall'].sum()
    highest_rainfall = city_dataframe['Rainfall'].max()
    rainy_records = len(city_dataframe[city_dataframe['Rainfall'] > 0])

    return {
        'Location': city,
        'AverageRainfall': round(average_rainfall, 2),
        'TotalRainfall': round(total_rainfall, 2),
        'HighestRainfall': round(highest_rainfall, 2),
        'RainyRecords': rainy_records
    }