from flask import Flask, request, jsonify, render_template
import requests
import numpy as np
from datetime import date, timedelta
from tensorflow.keras.models import load_model
import joblib
from flask_cors import CORS



app = Flask(__name__)
CORS(app)  # This enables CORS for all routes

@app.route('/')
def home():
    return render_template("RAINFALL.html")

# Load your trained LSTM model and scalers
model = load_model("rainfall_humidity_model.h5",compile=False)
scaler_X = joblib.load("scaler_X.pkl")
scaler_y = joblib.load("scaler_y.pkl")

# Fixed location
LATITUDE = 26.9167
LONGITUDE = 75.8167

# Feature order used in training
feature_order = [
    "temp_2m_max", "temp_2m_min", "temp_max", "temp_min",
    "weather_code", "wind_speed_10m_max", "precipitation_sum",
    "Humidity_Max", "Humidity_Min", "Humidity_Avg"
]

@app.route("/predict", methods=["POST"])
def predict():
    """
    Expects JSON: {"temp_max": <float>, "Humidity_Avg": <float>}
    """
    user_input = request.json
    temp_max_today = user_input["temp_max"]
    humidity_today = user_input["Humidity_Avg"]

    # Prepare date range: last 30 days
    end_date = date.today()
    start_date = end_date - timedelta(days=29)
    start_date_str = start_date.isoformat()
    end_date_str = end_date.isoformat()

    # Fetch data from Open-Meteo API
    params = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "daily": ",".join([
            "temperature_2m_max",
            "temperature_2m_min",
            "apparent_temperature_max",
            "apparent_temperature_min",
            "weather_code",
            "wind_speed_10m_max",
            "precipitation_sum",
            "relative_humidity_2m_max",
            "relative_humidity_2m_min"
        ]),
        "timezone": "Asia/Kolkata",
        "start_date": start_date_str,
        "end_date": end_date_str
    }

    response = requests.get("https://api.open-meteo.com/v1/forecast", params=params)
    api_data = response.json()["daily"]

    # Build 30-day sequence
    sequence = []
    for i in range(30):
        day_features = [
            api_data["temperature_2m_max"][i],
            api_data["temperature_2m_min"][i],
            api_data["apparent_temperature_max"][i],  # temp_max
            api_data["apparent_temperature_min"][i],  # temp_min
            api_data["weather_code"][i],
            api_data["wind_speed_10m_max"][i],
            api_data["precipitation_sum"][i],
            api_data["relative_humidity_2m_max"][i],
            api_data["relative_humidity_2m_min"][i],
            (api_data["relative_humidity_2m_max"][i] + api_data["relative_humidity_2m_min"][i])/2  # Humidity_Avg
        ]
        sequence.append(day_features)

    # Replace last day’s temp_max and Humidity_Avg with user input
    sequence[-1][2] = temp_max_today  # temp_max
    sequence[-1][9] = humidity_today  # Humidity_Avg

    # Scale
    X_seq = scaler_X.transform(sequence)
    X_seq = X_seq.reshape(1, 30, len(feature_order))  # (1, 30, 10)

    # # Predict
    # pred_scaled = model.predict(X_seq)
    # pred = scaler_y.inverse_transform(pred_scaled)

    # return jsonify({
    #     "rainfall_prediction": float(pred[0][0]),
    #     "humidity_prediction": float(pred[0][1])
    
    # })

    rainfall_7day = []
    humidity_7day = []

    for _ in range(7):
        pred_scaled = model.predict(X_seq)
        pred = scaler_y.inverse_transform(pred_scaled)[0]

        rainfall_7day.append(float(pred[0]))
        humidity_7day.append(float(pred[1]))

        last_day = X_seq[0, -1].copy()
        last_day[-2:] = pred_scaled[0]  # update rainfall & humidity in scaled form

        new_seq = np.vstack([X_seq[0, 1:], last_day])
        X_seq = new_seq.reshape(1, 30, len(feature_order))

    return jsonify({
        "rainfall_prediction": rainfall_7day,
        "humidity_prediction": humidity_7day
})

if __name__ == "__main__":
    app.run(debug=True)

