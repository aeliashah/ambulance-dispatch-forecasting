# ===============================
# Gradient Boosting (XGBoost) - Weekly Ambulance Demand Forecast
# ===============================

import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error
from xgboost import XGBRegressor

# -------------------------------
# 1. Load Excel and aggregate weekly (same as GRU/Prophet)
# -------------------------------
df = pd.read_excel('final-2-data_v6.xlsx')
df['CallDateTime'] = pd.to_datetime(df['CallDateTime'])

# Aggregate weekly ambulance calls per zone
weekly_zone = df.groupby([pd.Grouper(key='CallDateTime', freq='W'), 'Zone']).size().reset_index(name='ambulance_count')

# Pivot table for XGBoost (rows=weeks, columns=zones)
weekly_pivot = weekly_zone.pivot(index='CallDateTime', columns='Zone', values='ambulance_count').fillna(0)
zones = weekly_pivot.columns

# Create output folder for plots
os.makedirs("plots", exist_ok=True)

# -------------------------------
# 2. Prepare features for XGBoost (lag features)
# -------------------------------
def create_lag_features(df, lags=4):
    df_lag = df.copy()
    for i in range(1, lags+1):
        df_shifted = df.shift(i)
        df_shifted.columns = [f"{col}_lag{i}" for col in df.columns]
        df_lag = pd.concat([df_lag, df_shifted], axis=1)
    df_lag = df_lag.dropna()
    return df_lag

lag_weeks = 4
weekly_lagged = create_lag_features(weekly_pivot, lags=lag_weeks)

# -------------------------------
# 3. Train/Test Split
# -------------------------------
split_idx = int(0.8 * len(weekly_lagged))
train = weekly_lagged.iloc[:split_idx]
test = weekly_lagged.iloc[split_idx:]

# Features and targets
X_train = train.drop(columns=zones)
y_train = train[zones]

X_test = test.drop(columns=zones)
y_test = test[zones]

# -------------------------------
# 4. Train XGBoost per zone
# -------------------------------
predictions = pd.DataFrame(index=y_test.index, columns=zones)

for zone in zones:
    model = XGBRegressor(
        n_estimators=500,
        max_depth=5,
        learning_rate=0.05,
        objective='reg:squarederror',
        random_state=42
    )
    model.fit(X_train, y_train[zone])
    y_pred = model.predict(X_test)
    predictions[zone] = y_pred

    # Evaluate
    rmse = np.sqrt(mean_squared_error(y_test[zone], y_pred))
    mape = mean_absolute_percentage_error(y_test[zone], y_pred) * 100
    print(f"{zone}: RMSE = {rmse:.2f}, MAPE = {mape:.2f}%")

    # Plot predictions vs actual
    plt.figure(figsize=(10,4))
    plt.plot(y_test.index, y_test[zone], label='Actual')
    plt.plot(y_test.index, y_pred, label='Predicted')
    plt.title(f'XGBoost Weekly Forecast - {zone}')
    plt.xlabel('Weeks')
    plt.ylabel('Ambulance Calls')
    plt.legend()
    plt.savefig(f"plots/XGBoost_{zone}.png")
    plt.close()

print("\nAll XGBoost plots saved in 'plots' folder.")
