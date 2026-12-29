const uploadForm = document.getElementById('csv-upload-form');
const temperatureButton = document.getElementById('temperature-btn');
const rainfallButton = document.getElementById('rainfall-btn');
const weatherPredictionButton = document.getElementById('weather-prediction-btn');
const citySelection = document.getElementById('city-selection');
const citySelect = document.getElementById('city-select');

let temperatureChart = null;
let selectedCategory = '';

uploadForm.addEventListener('submit', async function(event) {
    event.preventDefault();

    const csvFile = document.getElementById('csv-file').files[0];
    const formData = new FormData();

    formData.append('csv-file', csvFile);

    const response = await fetch('/api/upload', {
        method: 'POST',
        body: formData
    });

    const result = await response.json();
    const uploadResult = document.getElementById('upload-result');

    uploadResult.textContent =
        result.message + '. Total Records: ' + result.total_records;

    loadTemperatureChart();

    loadCities();

});

async function loadCities() {
    const response = await fetch('/api/cities');
    const cities = await response.json();

    citySelect.innerHTML = '<option value="">Choose a city</option>';

    for (const city of cities) {
        const option = document.createElement('option');

        option.value = city;
        option.textContent = city;

        citySelect.appendChild(option);
    }
}

function selectCategory(category) {
    selectedCategory = category;

    if (category === 'weather-prediction') {
        citySelection.style.display = 'none';
        loadWeatherPrediction();
    } else {
        citySelection.style.display = 'flex';
    }

    citySelect.value = '';

    document.getElementById('weather-summary').textContent = '';
    document.getElementById('average-min-temp').textContent = '--';
    document.getElementById('average-max-temp').textContent = '--';
    document.getElementById('average-temp').textContent = '--';
    document.getElementById('total-records').textContent = '--';
}

citySelect.addEventListener('change', function() {
    const city = citySelect.value;

    if (selectedCategory === 'temperature') {
        loadCityTemperature(city);
    }

    if (selectedCategory === 'rainfall') {
        loadCityRainfall(city);
    }

});

async function loadCityTemperature(city) {
    const response = await fetch(
        '/api/temperature/' + encodeURIComponent(city)
    );

    const temperatureData = await response.json();

    document.getElementById('summary-title-1').textContent = 'Average Minimum';
    document.getElementById('summary-title-2').textContent = 'Average Maximum';
    document.getElementById('summary-title-3').textContent = 'Average Temperature';
    document.getElementById('summary-title-4').textContent = 'Total Records';
    document.getElementById('average-min-temp').textContent = temperatureData.AverageMinTemp + ' °C';
    document.getElementById('average-max-temp').textContent = temperatureData.AverageMaxTemp + ' °C';
    document.getElementById('average-temp').textContent = temperatureData.AverageTemp + ' °C';
    document.getElementById('total-records').textContent = temperatureData.TotalRecords;
    document.getElementById('chart-title').textContent = 'Temperature Summary for ' + city;
    document.getElementById('weather-summary').textContent =
        city + ' has an average temperature of ' +
        temperatureData.AverageTemp + ' °C, with an average minimum of ' +
        temperatureData.AverageMinTemp + ' °C and an average maximum of ' +
        temperatureData.AverageMaxTemp + ' °C across ' +
        temperatureData.TotalRecords + ' weather records.';

    const chartCanvas = document.getElementById('temperature-chart');

    if (temperatureChart !== null) {
        temperatureChart.destroy();
    }

    temperatureChart = new Chart(chartCanvas, {
        type: 'bar',
        data: {
            labels: [
                'Average Minimum',
                'Average Maximum',
                'Average Temperature'
            ],

            datasets: [{
                label: 'Temperature (°C)',
                data: [
                    temperatureData.AverageMinTemp,
                    temperatureData.AverageMaxTemp,
                    temperatureData.AverageTemp
                ],

                backgroundColor: [
                    '#6D8CE1',
                    '#06A27E',
                    '#85c797'
                ]
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            scales: {
                y: {
                    beginAtZero: true,

                    title: {
                        display: true,
                        text: 'Temperature (°C)'
                    }
                }
            }
        }
    });
}

async function loadCityRainfall(city) {
    const response = await fetch(
        '/api/rainfall/' + encodeURIComponent(city)
    );

    const rainfallData = await response.json();

    document.getElementById('summary-title-1').textContent = 'Average Rainfall';
    document.getElementById('summary-title-2').textContent = 'Total Rainfall';
    document.getElementById('summary-title-3').textContent = 'Highest Rainfall';
    document.getElementById('summary-title-4').textContent = 'Rainy Records';
    document.getElementById('average-min-temp').textContent = rainfallData.AverageRainfall + ' mm';
    document.getElementById('average-max-temp').textContent = rainfallData.TotalRainfall + ' mm';
    document.getElementById('average-temp').textContent = rainfallData.HighestRainfall + ' mm';
    document.getElementById('total-records').textContent = rainfallData.RainyRecords;
    document.getElementById('chart-title').textContent = 'Rainfall Summary for ' + city;
    document.getElementById('weather-summary').textContent =
        city + ' recorded an average rainfall of ' +
        rainfallData.AverageRainfall + ' mm, with a total rainfall of ' +
        rainfallData.TotalRainfall + ' mm and a highest recorded rainfall of ' +
        rainfallData.HighestRainfall + ' mm. There were ' +
        rainfallData.RainyRecords + ' rainy records.';

    const chartCanvas = document.getElementById('temperature-chart');

    if (temperatureChart !== null) {
        temperatureChart.destroy();
    }

    temperatureChart = new Chart(chartCanvas, {
        type: 'bar',
        data: {
            labels: [
                'Average Rainfall',
                'Total Rainfall',
                'Highest Rainfall'
            ],

            datasets: [{
                label: 'Rainfall (mm)',
                data: [
                    rainfallData.AverageRainfall,
                    rainfallData.TotalRainfall,
                    rainfallData.HighestRainfall
                ],
                backgroundColor: [
                    '#6D8CE1',
                    '#06A27E',
                    '#85c797'
                ]
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            scales: {
                y: {
                    beginAtZero: true,

                    title: {
                        display: true,
                        text: 'Rainfall (mm)'
                    }
                }
            }
        }
    });
}

temperatureButton.addEventListener('click', function() {
    selectCategory('temperature');
});

rainfallButton.addEventListener('click', function() {
    selectCategory('rainfall');
});

weatherPredictionButton.addEventListener('click', function() {
    selectCategory('weather-prediction');
});

async function loadTemperatureChart() {
    const response = await fetch('/api/average-temperature');
    const temperatureData = await response.json();
    const locations = [];
    const temperatures = [];

    for (const row of temperatureData) {
        locations.push(row.Location);
        temperatures.push(row.AverageTemp);
    }

    const chartCanvas = document.getElementById('temperature-chart');

    if (temperatureChart !== null) {
        temperatureChart.destroy();
    }

    temperatureChart = new Chart(chartCanvas, {
        type: 'line',
        data: {
            labels: locations,
            datasets: [{
                label: 'Average Temperature (°C)',
                data: temperatures,
                borderColor: '#06A27E',
                backgroundColor: 'rgba(6, 162, 126, 0.15)',
                borderWidth: 2,
                tension: 0.3
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            scales: {
                y: {
                    beginAtZero: false,
                    title: {
                        display: true,
                        text: 'Temperature (°C)'
                    }
                },

                x: {
                    title: {
                        display: true,
                        text: 'Location'
                    },
                    ticks: {
                        autoSkip: true,
                        maxTicksLimit: 15,
                        maxRotation: 45,
                        minRotation: 45
                    }
                }
            }
        }
    });
}

async function loadWeatherPrediction() {
    const response = await fetch('/api/weather-prediction');
    const predictionData = await response.json();

    document.getElementById('summary-title-1').textContent = 'Overall Accuracy';
    document.getElementById('summary-title-2').textContent = 'No Rain Recall';
    document.getElementById('summary-title-3').textContent = 'Rain Recall';
    document.getElementById('summary-title-4').textContent = 'Model';
    document.getElementById('average-min-temp').textContent = predictionData.Accuracy + '%';
    document.getElementById('average-max-temp').textContent = predictionData.NoRainRecall + '%';
    document.getElementById('average-temp').textContent = predictionData.RainRecall + '%';
    document.getElementById('total-records').textContent = 'Decision Tree';
    document.getElementById('chart-title').textContent = 'Rain Tomorrow Prediction Performance';
    document.getElementById('weather-summary').textContent =
        'The model achieved ' + predictionData.Accuracy +
        '% overall accuracy. It correctly identifies ' +
        predictionData.NoRainRecall + '% of days without rain and ' +
        predictionData.RainRecall + '% of days with rain.';

    const chartCanvas = document.getElementById('temperature-chart');

    if (temperatureChart !== null) {
        temperatureChart.destroy();
    }

    temperatureChart = new Chart(chartCanvas, {
        type: 'bar',
        data: {
            labels: ['No Rain', 'Rain'],
            datasets: [{
                label: 'Prediction Recall (%)',
                data: [
                    predictionData.NoRainRecall,
                    predictionData.RainRecall
                ],
                backgroundColor: [
                    '#6D8CE1',
                    '#06A27E'
                ]
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            scales: {
                y: {
                    beginAtZero: true,
                    max: 100,

                    title: {
                        display: true,
                        text: 'Recall (%)'
                    }
                }
            }
        }
    });
}

const logoutButton = document.getElementById("logout-btn");

logoutButton.addEventListener("click", async function () {
    const response = await fetch("/logout", {
        method: "POST"
    });

    const result = await response.json();
    if (result.success) {
        window.location.href = "/";
    }
});