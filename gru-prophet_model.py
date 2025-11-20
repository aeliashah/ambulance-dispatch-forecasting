# ===============================
# Ambulance Weekly Demand Forecast
# ===============================

import matplotlib
matplotlib.use('Agg')  # Use non-GUI backend to avoid Tcl/Tk errors

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error
from prophet import Prophet
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import GRU, Dense
import os

# -------------------------------
# 1. Load Excel and aggregate weekly
# -------------------------------
df = pd.read_excel('final-2-data_v6.xlsx')
df['CallDateTime'] = pd.to_datetime(df['CallDateTime'])

# Aggregate weekly ambulance calls per zone
weekly_zone = df.groupby([pd.Grouper(key='CallDateTime', freq='W'), 'Zone']).size().reset_index(name='ambulance_count')

# Pivot table for GRU (rows=weeks, columns=zones)
weekly_pivot = weekly_zone.pivot(index='CallDateTime', columns='Zone', values='ambulance_count').fillna(0)
zones = weekly_pivot.columns

# Create output folder for plots
os.makedirs("plots", exist_ok=True)

# -------------------------------
# 2. Prophet Forecast per Zone
# -------------------------------
prophet_forecasts = {}

print("Running Prophet forecasts...")
for zone in zones:
    df_zone = weekly_zone[weekly_zone['Zone'] == zone][['CallDateTime', 'ambulance_count']].rename(columns={'CallDateTime':'ds','ambulance_count':'y'})
    
    model = Prophet(weekly_seasonality=True)
    model.fit(df_zone)
    
    future = model.make_future_dataframe(periods=12, freq='W')
    forecast = model.predict(future)
    
    prophet_forecasts[zone] = forecast[['ds','yhat']].set_index('ds')
    
    # Plot and save
    fig = model.plot(forecast)
    fig.suptitle(f'Prophet Weekly Forecast - {zone}')
    plt.savefig(f"plots/Prophet_{zone}.png")
    plt.close()

# -------------------------------
# 3. GRU Forecast for all zones
# -------------------------------

# Scale data
scaler = MinMaxScaler()
scaled_data = scaler.fit_transform(weekly_pivot.values)

# Create sequences for GRU
SEQ_LENGTH = 4  # 4 weeks history
def create_sequences_multizone(data, seq_length):
    X, y = [], []
    for i in range(len(data) - seq_length):
        X.append(data[i:i+seq_length])
        y.append(data[i+seq_length])
    return np.array(X), np.array(y)

X, y = create_sequences_multizone(scaled_data, SEQ_LENGTH)

# Train/test split
split = int(0.8 * len(X))
X_train, X_test = X[:split], X[split:]
y_train, y_test = y[:split], y[split:]

# Build GRU model
num_zones = X_train.shape[2]
gru_model = Sequential()
gru_model.add(GRU(64, activation='tanh', input_shape=(SEQ_LENGTH, num_zones)))
gru_model.add(Dense(num_zones))
gru_model.compile(optimizer='adam', loss='mse')

# Train
print("Training GRU model...")
gru_model.fit(X_train, y_train, epochs=50, batch_size=4, validation_data=(X_test, y_test))

# Predict
y_pred_scaled = gru_model.predict(X_test)
y_pred = scaler.inverse_transform(y_pred_scaled)
y_actual = scaler.inverse_transform(y_test)

# Convert to DataFrame
y_pred_df = pd.DataFrame(y_pred, columns=zones)
y_actual_df = pd.DataFrame(y_actual, columns=zones)

# -------------------------------
# 4. Evaluate Accuracy (RMSE & MAPE)
# -------------------------------
print("\nGRU Accuracy per zone:")
for zone in zones:
    rmse = np.sqrt(mean_squared_error(y_actual_df[zone], y_pred_df[zone]))
    mape = mean_absolute_percentage_error(y_actual_df[zone], y_pred_df[zone]) * 100
    print(f"{zone}: RMSE = {rmse:.2f}, MAPE = {mape:.2f}%")

# -------------------------------
# 5. Plot GRU predictions vs actual and save
# -------------------------------
for zone in zones:
    plt.figure(figsize=(10,4))
    plt.plot(y_actual_df[zone].values, label='Actual')
    plt.plot(y_pred_df[zone].values, label='Predicted')
    plt.title(f'GRU Weekly Forecast - {zone}')
    plt.xlabel('Weeks')
    plt.ylabel('Ambulance Calls')
    plt.legend()
    plt.savefig(f"plots/GRU_{zone}.png")
    plt.close()

print("\nAll plots saved in the 'plots' folder.")