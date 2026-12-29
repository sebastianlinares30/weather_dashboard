from flask import Blueprint, request, jsonify
import asyncio
from models import AsyncCSVLoader, train_weather_model
from . import shared_data

upload_blueprint = Blueprint('upload', __name__)

@upload_blueprint.route('/api/upload', methods=['POST'])
def upload_csv():
    uploaded_file = request.files['csv-file']

    if uploaded_file.filename != 'Weather Training Data.csv':
        return jsonify({'error': 'Incorrect CSV file'}), 400

    csv_loader = AsyncCSVLoader()

    shared_data.weather_dataframe = asyncio.run(
        csv_loader.load_uploaded_csv(uploaded_file)
    )

    _, accuracy, no_rain_recall, rain_recall = train_weather_model(
        shared_data.weather_dataframe
    )

    shared_data.weather_model_results = {
        'Accuracy': round(accuracy * 100, 2),
        'NoRainRecall': round(no_rain_recall * 100, 2),
        'RainRecall': round(rain_recall * 100, 2)
    }

    return jsonify({
        'message': 'CSV uploaded successfully',
        'total_records': len(shared_data.weather_dataframe)
    })
