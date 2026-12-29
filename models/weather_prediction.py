from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, recall_score

def train_weather_model(weather_dataframe):
    X = weather_dataframe[
        [
            'MinTemp',
            'MaxTemp',
            'Rainfall',
            'WindSpeed9am',
            'Humidity9am',
            'Pressure9am'
        ]
    ]

    y = weather_dataframe['RainTomorrow']

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=1,
        shuffle=True,
        stratify=y
    )

    model = make_pipeline(
        SimpleImputer(strategy='median'),
        DecisionTreeClassifier(random_state=1)
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    no_rain_recall = recall_score(
        y_test,
        predictions,
        pos_label=0
    )

    rain_recall = recall_score(
        y_test,
        predictions,
        pos_label=1
    )

    return model, accuracy, no_rain_recall, rain_recall