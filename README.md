# Rainfall and Humidity Prediction Using AI

A deep learning–based web application that predicts **rainfall** and **humidity** using historical weather data.  
This project integrates a **Flask backend** with a **TensorFlow model (LSTM)** and a simple, interactive dashboard built with **HTML, CSS, and JavaScript**.
It can also fetch real-time weather data via API for enhanced predictions.

---

## Overview

Accurate rainfall and humidity forecasts are essential for **agriculture, water management, and disaster preparedness**. This project provides a **lightweight AI solution** that predicts **7-day weather trends** using **historical data and real-time API data** , all presented through a **user-friendly dashboard**.

---

## Key Features

- Predicts **next-day rainfall and humidity** from user inputs  
- Provides **7-day trend visualization** via interactive charts   
- Built with **Flask**, **TensorFlow/Keras**, **scikit-learn**, and **Chart.js**  
- Clean, responsive dashboard UI  

---

## Tech Stack

| Layer | Technology |
|-------|-------------|
| **Frontend** | HTML5, CSS3, JavaScript, Chart.js |
| **Backend** | Flask (Python) | Requests (API integration) |
| **Machine Learning** | TensorFlow/Keras, NumPy, Pandas, scikit-learn |
| **Data** | Historical weather data (temperature, humidity, rainfall, wind speed),Weather API|

---

## System Architecture

Flow:
User Input → Flask Backend → TensorFlow Model,Weather API  → Predictions → Dashboard Visualization

---

### Model Exploration

During development, the following models were tested and compared for accuracy:

- LSTM (Long Short-Term Memory): Final model used for predictions.
- GRU (Gated Recurrent Unit): Tested but not used in production.
- Hybrid LSTM + GRU: Experimented with combining LSTM and GRU layers.
- Only the **best-performing hybrid model** is included in the project for predictions.


## Folder Structure
```bash
rainfall-humidity-prediction/
│
├── api.py                   # other weather parameters
├── app.py                   # Flask backend
│
├── /models                  # Model Exploration(tested, not used in final predictions)
│   ├── gru.py               # gru model
│   └── train_model.py       # lstm model
│
├── hybrid.py                # (LSTM + GRU)Model training script
├── hybrid_weather_model.h5  # Trained ML model
├── scaler_X.pkl             # Input data scaler
├── scaler_y.pkl             # Output data scaler
├── jaipur(1).csv            # Historical weather dataset
│
├── /templates
│   └── rainfall.html        # Web interface (dashboard)
│
├── /static
│   ├── style.css            # Dashboard styling
│   └── script.js            # Chart + AJAX logic
│
└── README.md                # Project documentation
```
---

## Installation & Setup

### 1️. Clone the Repository
```bash
git clone https://github.com/<your-username>/rainfall-humidity-prediction.git
cd rainfall-humidity-prediction
```
### 2. Install Dependencies
```bash
pip install -r requirements.txt
```
### 3. Run the Application
```bash
python app.py
```
### 4. Open in Browser
```bash
http://127.0.0.1:5000/
```
## 🧑‍💻 Author

Developed by **Nipun Mittal** and team
- [PURVI JAIN](https://github.com/)
- [NIPUN MITTAL](https://github.com/nipunm14)
- [PARAG GOYAL](https://github.com/)
- [TANVI GUPTA](https://github.com/)
- [MAHIKA SHUKLA](https://github.com/)
  
A collaborative project focused on AI, web development, and data-driven solutions.
