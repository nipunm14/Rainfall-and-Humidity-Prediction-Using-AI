import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from tensorflow.keras import metrics

df = pd.read_csv("jaipur(1).csv")

print(df.head())
features = df[["temp_2m_max",
               "temp_2m_min",
               "temp_max",
               "temp_min",
               "weather_code",
               "wind_speed_10m_max",
               "precipitation_sum",
               "Humidity_Max",
               "Humidity_Min",
               "Humidity_Avg"]].values
targets  = df[["precipitation_sum","Humidity_Avg"]].values

scaler_X = MinMaxScaler()
scaler_y = MinMaxScaler()

X_scaled = scaler_X.fit_transform(features)
y_scaled = scaler_y.fit_transform(targets)

# 3. Convert into sequences (30 timesteps)
def create_sequences(X, y, time_steps=30):
    Xs, ys = [], []
    for i in range(len(X) - time_steps):
        Xs.append(X[i:(i+time_steps)])
        ys.append(y[i+time_steps])
    return np.array(Xs), np.array(ys)

time_steps = 30
X_data, y_data = create_sequences(X_scaled, y_scaled, time_steps)


split = int(0.8 * len(X_data))
X_train, X_test = X_data[:split], X_data[split:]
y_train, y_test = y_data[:split], y_data[split:]

print("X_train shape:", X_train.shape)  # (samples, 30, features)
print("y_train shape:", y_train.shape)  # (samples, 1)

model = Sequential()
model.add(LSTM(64, return_sequences=True, input_shape=(30, X_train.shape[2])))  # 30 days, 10 features
model.add(LSTM(32))
model.add(Dense(2))  # Predict 2 outputs: Rainfall & Humidity


model.compile(optimizer='adam', loss='mse', metrics=[metrics.MeanSquaredError()])


from tensorflow.keras.callbacks import EarlyStopping
es = EarlyStopping(monitor="val_loss", patience=10, restore_best_weights=True)
model.fit(X_train, y_train, epochs=20, batch_size=16,validation_split=0.2,callbacks=[es])

y_pred_scaled = model.predict(X_test)
y_pred = scaler_y.inverse_transform(y_pred_scaled)
y_true = scaler_y.inverse_transform(y_test)

mae_rain = mean_absolute_error(y_true[:, 0], y_pred[:, 0])
mae_humidity = mean_absolute_error(y_true[:, 1], y_pred[:, 1])
rmse_rain = mean_squared_error(y_true[:, 0], y_pred[:, 0], squared=False)
rmse_humidity = mean_squared_error(y_true[:, 1], y_pred[:, 1], squared=False)

print("📊 Model Accuracy:")
print("Rainfall MAE:", mae_rain)
print("Rainfall RMSE:", rmse_rain)
print("Humidity MAE:", mae_humidity)
print("Humidity RMSE:", rmse_humidity)

model.save("rainfall_humidity_model.h5")

import joblib
joblib.dump(scaler_X, "scaler_X.pkl")
joblib.dump(scaler_y, "scaler_y.pkl")