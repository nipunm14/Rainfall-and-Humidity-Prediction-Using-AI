import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import GRU, Dense ,Dropout
from tensorflow.keras.optimizers import Adam
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error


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
print("y_train shape:", y_train.shape)

model= Sequential()
model.add(GRU(50,activation="tanh",input_shape=(X_train.shape[1],X_train.shape[2])))
model.add(Dropout(0.2))
model.add(Dense(2))

model.compile(optimizer=Adam(learning_rate=0.001),loss='mse',metrics=['mae','mse'])

history = model.fit(
    X_train,y_train,
    epochs=50,
    batch_size=32,
    validation_data=(X_test,y_test),
    verbose=1
)

loss, mae,mse = model.evaluate(X_test,y_test)
print(f"MAE: {mae}, MSE; {mse}")