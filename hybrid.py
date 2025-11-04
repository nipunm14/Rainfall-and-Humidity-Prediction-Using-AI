import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, GRU, Dense, Dropout
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping
import joblib

# Load the data
df = pd.read_csv("jaipur(1).csv")

# 1. Select features and targets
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
targets = df[["precipitation_sum", "Humidity_Avg"]].values

# 2. Scale the data
scaler_X = MinMaxScaler()
scaler_y = MinMaxScaler()

X_scaled = scaler_X.fit_transform(features)
y_scaled = scaler_y.fit_transform(targets)

# 3. Create sequences for time series prediction
def create_sequences(X, y, time_steps=30):
    Xs, ys = [], []
    for i in range(len(X) - time_steps):
        Xs.append(X[i:(i + time_steps)])
        ys.append(y[i + time_steps])
    return np.array(Xs), np.array(ys)

time_steps = 30
X_data, y_data = create_sequences(X_scaled, y_scaled, time_steps)

# 4. Split the data into training and testing sets (80/20 split)
split = int(0.8 * len(X_data))
X_train, X_test = X_data[:split], X_data[split:]
y_train, y_test = y_data[:split], y_data[split:]

# 5. Build the hybrid LSTM-GRU model
model = Sequential()
# Add an LSTM layer with return_sequences=True to pass the sequence to the next layer
model.add(LSTM(64, return_sequences=True, input_shape=(X_train.shape[1], X_train.shape[2])))
# Add a GRU layer
model.add(GRU(32))
# Add a Dropout layer for regularization
model.add(Dropout(0.2))
# Add the final Dense layer for the two outputs (Rainfall & Humidity)
model.add(Dense(2))

# 6. Compile the model
model.compile(optimizer=Adam(learning_rate=0.001), loss='mse', metrics=['mae', 'mse'])

# 7. Define Early Stopping callback
es = EarlyStopping(monitor="val_loss", patience=10, restore_best_weights=True)

# 8. Train the model
print("Training the hybrid LSTM-GRU model...")
history = model.fit(
    X_train, y_train,
    epochs=200,
    batch_size=32,
    validation_split=0.2,
    callbacks=[es],
    verbose=1
)

# 9. Make predictions and evaluate
print("\nEvaluating the model...")
y_pred_scaled = model.predict(X_test)
y_true = scaler_y.inverse_transform(y_test)
y_pred = scaler_y.inverse_transform(y_pred_scaled)

# Calculate and print metrics
mae_rain = mean_absolute_error(y_true[:, 0], y_pred[:, 0])
mae_humidity = mean_absolute_error(y_true[:, 1], y_pred[:, 1])
rmse_rain = mean_squared_error(y_true[:, 0], y_pred[:, 0], squared=False)
rmse_humidity = mean_squared_error(y_true[:, 1], y_pred[:, 1], squared=False)

print("📊 Model Performance:")
print(f"Rainfall MAE: {mae_rain:.4f}")
print(f"Rainfall RMSE: {rmse_rain:.4f}")
print(f"Humidity MAE: {mae_humidity:.4f}")
print(f"Humidity RMSE: {rmse_humidity:.4f}")

# 10. Save the model and scalers for future use
print("\nSaving the model and scalers...")
model.save("hybrid_weather_model.h5")
joblib.dump(scaler_X, "scaler_X.pkl")
joblib.dump(scaler_y, "scaler_y.pkl")
print("Files saved: hybrid_weather_model.h5, scaler_X.pkl, scaler_y.pkl")