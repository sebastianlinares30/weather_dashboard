import pytest
import io
from models.load_any_csv_to_df import AsyncCSVLoader

@pytest.mark.asyncio
async def test_total_weather_records():
    csv_data = "City,Temperature\nSydney,25\nMelbourne,18\nPerth,30"
    uploaded_file = io.BytesIO(csv_data.encode('utf-8'))
    loader = AsyncCSVLoader()
    dataframe = await loader.load_uploaded_csv(uploaded_file)

    assert len(dataframe) == 3

@pytest.mark.asyncio
async def test_weather_dataframe_columns():
    csv_data = "City,Temperature\nSydney,25\nMelbourne,18"
    uploaded_file = io.BytesIO(csv_data.encode('utf-8'))
    loader = AsyncCSVLoader()
    dataframe = await loader.load_uploaded_csv(uploaded_file)

    assert 'City' in dataframe.columns
    assert 'Temperature' in dataframe.columns