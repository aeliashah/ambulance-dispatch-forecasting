# ===============================
# ARIMA / SARIMA Weekly Ambulance Demand Forecast
# ===============================

import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error

# -------------------------------
# 1. Load Excel and aggregate weekly
# -------------------------------
df = pd.read_excel('final-2-data_v6.xlsx')
df['CallDateTime'] = pd.to_datetime(df['CallDateTime'])

# Aggregate weekly ambulance calls per zone
weekly_zone = df.groupby([pd.Grouper(key='CallDateTime', freq='W'), 'Zone']).size().reset_index(name='ambulance_count')

# Pivot table (rows=weeks, columns=zones)
weekly_pivot = weekly_zone.pivot(index='CallDateTime', columns='Zone', values='ambulance_count').fillna(0)
zones = weekly_pivot.columns

# Create output folder
os.makedirs("plots", exist_ok=True)

# -------------------------------
# 2. Fit ARIMA / SARIMA per zone
# -------------------------------
predictions = pd.DataFrame(index=weekly_pivot.index[-int(0.2*len(weekly_pivot)):], columns=zones)

for zone in zones:
    ts = weekly_pivot[zone]
    
    # Split train/test (80/20)
    split_idx = int(0.8 * len(ts))
    train, test = ts[:split_idx], ts[split_idx:]
    
    # Fit SARIMA (seasonal weekly pattern)
    # p,d,q = ARIMA orders, P,D,Q = seasonal orders (weekly seasonality=52)
    model = SARIMAX(train, order=(1,1,1), seasonal_order=(1,1,1,52), enforce_stationarity=False, enforce_invertibility=False)
    model_fit = model.fit(disp=False)
    
    # Forecast
    forecast = model_fit.forecast(steps=len(test))
    predictions[zone] = forecast.values
    
    # Evaluate
    rmse = np.sqrt(mean_squared_error(test, forecast))
    mape = mean_absolute_percentage_error(test, forecast) * 100
    print(f"{zone}: RMSE = {rmse:.2f}, MAPE = {mape:.2f}%")
    
    # Plot
    plt.figure(figsize=(10,4))
    plt.plot(train.index, train, label='Train')
    plt.plot(test.index, test, label='Actual')
    plt.plot(test.index, forecast, label='Forecast')
    plt.title(f'SARIMA Weekly Forecast - {zone}')
    plt.xlabel('Weeks')
    plt.ylabel('Ambulance Calls')
    plt.legend()
    plt.savefig(f"plots/SARIMA_{zone}.png")
    plt.close()

print("\nAll SARIMA plots saved in 'plots' folder.")
