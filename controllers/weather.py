from flask import Blueprint, jsonify
from models import calculate_average_temperature, calculate_city_temperature_summary, calculate_city_rainfall_summary
from . import shared_data

weather_blueprint = Blueprint('weather', __name__)

@weather_blueprint.route('/api/cities')
def get_cities():
    cities = shared_data.weather_dataframe['Location'].dropna().unique().tolist()
    cities.sort()

    return jsonify(cities)

@weather_blueprint.route('/api/temperature/<city>')
def get_city_temperature(city):
    temperature_summary = calculate_city_temperature_summary(shared_data.weather_dataframe, city)

    return jsonify(temperature_summary)

@weather_blueprint.route('/api/rainfall/<city>')
def get_city_rainfall(city):
    rainfall_summary = calculate_city_rainfall_summary(shared_data.weather_dataframe, city)

    return jsonify(rainfall_summary)

@weather_blueprint.route('/api/weather-prediction')
def get_weather_prediction():

    return jsonify(shared_data.weather_model_results)

@weather_blueprint.route('/api/average-temperature')
def get_average_temperature():

    average_temperature = calculate_average_temperature(shared_data.weather_dataframe)

    return jsonify(
        average_temperature.to_dict(orient='records')
    )
