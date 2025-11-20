# # # # import streamlit as st
# # # # import pandas as pd
# # # # import numpy as np
# # # # import matplotlib.pyplot as plt
# # # # from prophet import Prophet
# # # # from xgboost import XGBRegressor
# # # # # Import other model libraries (TensorFlow/Keras for LSTM, GRU, statsmodels for ARIMA/SARIMA)

# # # # st.set_page_config(page_title="Ambulance Dispatch Forecasting", layout="wide")
# # # # st.title("🚑 Ambulance Dispatch Forecasting Dashboard")

# # # # # Sidebar - Data Upload & Parameters
# # # # st.sidebar.header("Upload Data / Parameters")
# # # # uploaded_file = st.sidebar.file_uploader("Upload Dispatch CSV", type=["csv"])

# # # # model_choice = st.sidebar.selectbox(
# # # #     "Select Forecasting Model",
# # # #     ["XGBoost", "LSTM", "GRU", "Transformer", "ARIMA", "SARIMA", "Prophet"]
# # # # )

# # # # days_to_forecast = st.sidebar.number_input("Days to Forecast", min_value=1, max_value=365, value=7)

# # # # zone_filter = st.sidebar.text_input("Filter by Zone (optional)")

# # # # # Load data
# # # # if uploaded_file:
# # # #     df = pd.read_csv(uploaded_file)
# # # #     st.subheader("Historical Data Preview")
# # # #     st.dataframe(df.head())

# # # #     if zone_filter:
# # # #         df = df[df['zone'] == zone_filter]

# # # #     st.subheader(f"Running {model_choice} Forecast")

# # # #     if st.button("Run Forecast"):
# # # #         if model_choice == "Prophet":
# # # #             # Adjust column names according to your CSV
# # # #             df_prophet = df.rename(columns={"date": "ds", "dispatch_count": "y"})
# # # #             model = Prophet()
# # # #             model.fit(df_prophet)
# # # #             future = model.make_future_dataframe(periods=days_to_forecast)
# # # #             forecast = model.predict(future)
# # # #             st.subheader("Forecast vs Actual")
# # # #             fig, ax = plt.subplots(figsize=(10,5))
# # # #             ax.plot(df_prophet['ds'], df_prophet['y'], label="Actual")
# # # #             ax.plot(forecast['ds'], forecast['yhat'], label="Forecast")
# # # #             ax.legend()
# # # #             st.pyplot(fig)

# # # #             # Download forecast
# # # #             st.download_button(
# # # #                 label="Download Forecast CSV",
# # # #                 data=forecast.to_csv(index=False),
# # # #                 file_name='forecast.csv',
# # # #                 mime='text/csv'
# # # #             )

# # # #         # TODO: Add other models (XGBoost, LSTM, GRU, Transformer, ARIMA/SARIMA)
# # # #         else:
# # # #             st.warning(f"Forecast for {model_choice} not implemented yet.")

# # # # else:
# # # #     st.info("Please upload a dispatch CSV to continue.")



# # # import streamlit as st
# # # import pandas as pd
# # # import numpy as np
# # # import matplotlib.pyplot as plt
# # # from prophet import Prophet
# # # from xgboost import XGBRegressor
# # # from statsmodels.tsa.arima.model import ARIMA
# # # from tensorflow.keras.models import load_model
# # # import seaborn as sns

# # # st.set_page_config(page_title="Ambulance Dispatch Forecasting", layout="wide")
# # # st.title("🚑 Ambulance Dispatch Forecasting Dashboard")

# # # # --- Sidebar ---
# # # st.sidebar.header("Settings")
# # # uploaded_file = st.sidebar.file_uploader("Upload Historical Dispatch CSV", type=["csv"])
# # # model_choice = st.sidebar.selectbox(
# # #     "Select Forecasting Model",
# # #     ["XGBoost", "LSTM", "GRU", "Transformer", "ARIMA", "SARIMA", "Prophet"]
# # # )
# # # days_to_forecast = st.sidebar.number_input("Days to Forecast", min_value=1, max_value=365, value=7)
# # # zone_filter = st.sidebar.text_input("Filter by Zone (optional)")

# # # # --- Load data ---
# # # if uploaded_file:
# # #     df = pd.read_csv(uploaded_file)
# # #     st.subheader("Historical Data Preview")
# # #     st.dataframe(df.head())

# # #     if zone_filter:
# # #         df = df[df['zone'] == zone_filter]

# # #     # --- Run Forecast ---
# # #     if st.button("Run Forecast"):
# # #         st.subheader(f"{model_choice} Forecast for next {days_to_forecast} days")

# # #         # --- Prophet ---
# # #         if model_choice == "Prophet":
# # #             df_prophet = df.rename(columns={"date":"ds","dispatch_count":"y"})
# # #             model = Prophet()
# # #             model.fit(df_prophet)
# # #             future = model.make_future_dataframe(periods=days_to_forecast)
# # #             forecast = model.predict(future)

# # #             # Plot
# # #             fig, ax = plt.subplots(figsize=(10,5))
# # #             ax.plot(df_prophet['ds'], df_prophet['y'], label="Actual")
# # #             ax.plot(forecast['ds'], forecast['yhat'], label="Forecast")
# # #             ax.legend()
# # #             st.pyplot(fig)

# # #             # Download CSV
# # #             st.download_button(
# # #                 label="Download Forecast CSV",
# # #                 data=forecast.to_csv(index=False),
# # #                 file_name='forecast.csv',
# # #                 mime='text/csv'
# # #             )

# # #         # --- XGBoost ---
# # #         elif model_choice == "XGBoost":
# # #             # Example feature setup (adjust based on your dataset)
# # #             features = ["day_of_week", "hour_of_day", "is_weekend"]  # replace with your columns
# # #             X = df[features]
# # #             y = df["dispatch_count"]
# # #             model = XGBRegressor()
# # #             model.fit(X, y)

# # #             # Predict next days (dummy example, adapt to real features)
# # #             future_X = X.tail(days_to_forecast)
# # #             forecast = model.predict(future_X)

# # #             st.line_chart(forecast)

# # #         # --- ARIMA/SARIMA ---
# # #         elif model_choice in ["ARIMA", "SARIMA"]:
# # #             ts = df.set_index("date")["dispatch_count"]
# # #             model = ARIMA(ts, order=(5,1,0))  # adjust order or make SARIMA seasonal
# # #             model_fit = model.fit()
# # #             forecast = model_fit.forecast(steps=days_to_forecast)
# # #             st.line_chart(forecast)

# # #         # --- LSTM/GRU/Transformer ---
# # #         elif model_choice in ["LSTM", "GRU", "Transformer"]:
# # #             st.info("Neural network model implementation requires pre-trained models or training in separate script.")
# # #             st.warning("You can integrate your saved models here with `load_model('model.h5')` for LSTM/GRU or Transformer.")

# # #         # --- Visual Insights ---
# # #         st.subheader("Zone-wise Dispatch Heatmap")
# # #         if "hour_of_day" in df.columns:
# # #             pivot = df.pivot_table(index="hour_of_day", columns="zone", values="dispatch_count", aggfunc="sum")
# # #             fig, ax = plt.subplots(figsize=(10,5))
# # #             sns.heatmap(pivot, cmap="YlGnBu", ax=ax)
# # #             st.pyplot(fig)

# # # else:
# # #     st.info("Upload your CSV file to start forecasting.")



# # import streamlit as st
# # import pandas as pd
# # import numpy as np
# # import matplotlib.pyplot as plt
# # import seaborn as sns
# # from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error
# # from prophet import Prophet
# # from xgboost import XGBRegressor
# # from statsmodels.tsa.arima.model import ARIMA
# # from tensorflow.keras.models import load_model

# # st.set_page_config(page_title="Ambulance Dispatch Forecasting", layout="wide")
# # st.title("🚑 Ambulance Dispatch Forecasting Dashboard")

# # # --- Sidebar ---
# # st.sidebar.header("Settings")
# # uploaded_file = st.sidebar.file_uploader("Upload Historical Dispatch CSV", type=["csv"])
# # models_to_run = st.sidebar.multiselect(
# #     "Select Forecasting Models",
# #     ["XGBoost", "LSTM", "GRU", "Transformer", "ARIMA", "SARIMA", "Prophet"],
# #     default=["Prophet"]
# # )
# # days_to_forecast = st.sidebar.number_input("Days to Forecast", min_value=1, max_value=365, value=7)
# # zone_filter = st.sidebar.text_input("Filter by Zone (optional)")

# # # --- Load Data ---
# # if uploaded_file:
# #     df = pd.read_csv(uploaded_file)
# #     st.subheader("Historical Data Preview")
# #     st.dataframe(df.head())

# #     if zone_filter:
# #         df = df[df['zone'] == zone_filter]

# #     forecasts = {}
# #     metrics = {}

# #     if st.button("Run Forecast"):
# #         st.subheader(f"Forecast for next {days_to_forecast} days")

# #         # Prophet
# #         if "Prophet" in models_to_run:
# #             df_prophet = df.rename(columns={"date":"ds","dispatch_count":"y"})
# #             model = Prophet()
# #             model.fit(df_prophet)
# #             future = model.make_future_dataframe(periods=days_to_forecast)
# #             forecast = model.predict(future)
# #             forecasts["Prophet"] = forecast["yhat"].values[-days_to_forecast:]
# #             metrics["Prophet"] = {
# #                 "RMSE": mean_squared_error(df_prophet["y"].values[-days_to_forecast:], forecasts["Prophet"], squared=False) if len(df_prophet)>=days_to_forecast else np.nan,
# #                 "MAPE": mean_absolute_percentage_error(df_prophet["y"].values[-days_to_forecast:], forecasts["Prophet"]) if len(df_prophet)>=days_to_forecast else np.nan
# #             }

# #         # XGBoost
# #         if "XGBoost" in models_to_run:
# #             features = ["day_of_week", "hour_of_day", "is_weekend"]  # adjust based on your CSV
# #             if all(col in df.columns for col in features):
# #                 X = df[features]
# #                 y = df["dispatch_count"]
# #                 model = XGBRegressor()
# #                 model.fit(X, y)
# #                 future_X = X.tail(days_to_forecast)
# #                 pred = model.predict(future_X)
# #                 forecasts["XGBoost"] = pred
# #                 metrics["XGBoost"] = {
# #                     "RMSE": mean_squared_error(y.values[-days_to_forecast:], pred, squared=False) if len(y)>=days_to_forecast else np.nan,
# #                     "MAPE": mean_absolute_percentage_error(y.values[-days_to_forecast:], pred) if len(y)>=days_to_forecast else np.nan
# #                 }
# #             else:
# #                 st.warning("XGBoost: Required feature columns not found.")

# #         # ARIMA/SARIMA
# #         if "ARIMA" in models_to_run or "SARIMA" in models_to_run:
# #             ts = df.set_index("date")["dispatch_count"]
# #             try:
# #                 model = ARIMA(ts, order=(5,1,0))
# #                 model_fit = model.fit()
# #                 forecast = model_fit.forecast(steps=days_to_forecast)
# #                 forecasts["ARIMA/SARIMA"] = forecast.values
# #                 metrics["ARIMA/SARIMA"] = {
# #                     "RMSE": mean_squared_error(ts.values[-days_to_forecast:], forecast.values, squared=False) if len(ts)>=days_to_forecast else np.nan,
# #                     "MAPE": mean_absolute_percentage_error(ts.values[-days_to_forecast:], forecast.values) if len(ts)>=days_to_forecast else np.nan
# #                 }
# #             except Exception as e:
# #                 st.warning(f"ARIMA/SARIMA forecast failed: {e}")

# #         # LSTM/GRU/Transformer placeholders
# #         for model_name in ["LSTM", "GRU", "Transformer"]:
# #             if model_name in models_to_run:
# #                 st.info(f"{model_name}: Load your pre-trained model (.h5) and integrate here.")
# #                 forecasts[model_name] = np.random.randint(5, 20, size=days_to_forecast)  # Dummy placeholder
# #                 metrics[model_name] = {"RMSE": np.nan, "MAPE": np.nan}

# #         # --- Plot Multi-Model Comparison ---
# #         st.subheader("Multi-Model Forecast Comparison")
# #         plt.figure(figsize=(12,6))
# #         for model_name, values in forecasts.items():
# #             plt.plot(range(1, days_to_forecast+1), values, label=model_name)
# #         plt.xlabel("Days Ahead")
# #         plt.ylabel("Dispatch Count")
# #         plt.title("Forecast Comparison")
# #         plt.legend()
# #         st.pyplot(plt)

# #         # --- Metrics Table ---
# #         st.subheader("Forecast Evaluation Metrics")
# #         metrics_df = pd.DataFrame(metrics).T
# #         st.dataframe(metrics_df)

# #         # --- Zone-wise Heatmap ---
# #         if "hour_of_day" in df.columns:
# #             st.subheader("Zone-wise Dispatch Heatmap")
# #             pivot = df.pivot_table(index="hour_of_day", columns="zone", values="dispatch_count", aggfunc="sum")
# #             fig, ax = plt.subplots(figsize=(10,5))
# #             sns.heatmap(pivot, cmap="YlGnBu", ax=ax)
# #             st.pyplot(fig)

# # else:
# #     st.info("Upload your CSV file to start forecasting.")
# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns
# from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error
# from prophet import Prophet
# from xgboost import XGBRegressor
# from statsmodels.tsa.arima.model import ARIMA
# from tensorflow.keras.models import load_model

# st.set_page_config(page_title="Ambulance Dispatch Forecasting", layout="wide")
# st.title("🚑 Ambulance Dispatch Forecasting Dashboard")

# # --- Sidebar ---
# st.sidebar.header("Settings")
# uploaded_file = st.sidebar.file_uploader("Upload Historical Dispatch CSV", type=["csv"])
# models_to_run = st.sidebar.multiselect(
#     "Select Forecasting Models",
#     ["XGBoost", "LSTM", "GRU", "Transformer", "ARIMA", "SARIMA", "Prophet"],
#     default=["Prophet"]
# )
# days_to_forecast = st.sidebar.number_input("Days to Forecast", min_value=1, max_value=365, value=7)
# zone_filter = st.sidebar.text_input("Filter by Zone (optional)")

# # --- Load Data ---
# if uploaded_file:
#     df = pd.read_csv(uploaded_file)
#     st.subheader("Historical Data Preview")
#     st.dataframe(df.head())
    
#     # Show columns for user awareness
#     st.write("Columns in CSV:", df.columns.tolist())

#     # Safe Zone Filter
#     if zone_filter:
#         if 'zone' in df.columns:
#             df = df[df['zone'] == zone_filter]
#         else:
#             st.warning("No 'zone' column found. Zone filter skipped.")

#     forecasts = {}
#     metrics = {}

#     if st.button("Run Forecast"):
#         st.subheader(f"Forecast for next {days_to_forecast} days")

#         # --- Prophet ---
#         if "Prophet" in models_to_run:
#             if all(col in df.columns for col in ["date", "dispatch_count"]):
#                 df_prophet = df.rename(columns={"date":"ds","dispatch_count":"y"})
#                 model = Prophet()
#                 model.fit(df_prophet)
#                 future = model.make_future_dataframe(periods=days_to_forecast)
#                 forecast = model.predict(future)
#                 forecasts["Prophet"] = forecast["yhat"].values[-days_to_forecast:]
#                 if len(df_prophet) >= days_to_forecast:
#                     metrics["Prophet"] = {
#                         "RMSE": mean_squared_error(df_prophet["y"].values[-days_to_forecast:], forecasts["Prophet"], squared=False),
#                         "MAPE": mean_absolute_percentage_error(df_prophet["y"].values[-days_to_forecast:], forecasts["Prophet"])
#                     }
#                 else:
#                     metrics["Prophet"] = {"RMSE": np.nan, "MAPE": np.nan}
#             else:
#                 st.warning("Prophet: Required columns 'date' and 'dispatch_count' not found.")

#         # --- XGBoost ---
#         if "XGBoost" in models_to_run:
#             features = ["day_of_week", "hour_of_day", "is_weekend"]
#             if all(col in df.columns for col in features + ["dispatch_count"]):
#                 X = df[features]
#                 y = df["dispatch_count"]
#                 model = XGBRegressor()
#                 model.fit(X, y)
#                 future_X = X.tail(days_to_forecast)
#                 pred = model.predict(future_X)
#                 forecasts["XGBoost"] = pred
#                 if len(y) >= days_to_forecast:
#                     metrics["XGBoost"] = {
#                         "RMSE": mean_squared_error(y.values[-days_to_forecast:], pred, squared=False),
#                         "MAPE": mean_absolute_percentage_error(y.values[-days_to_forecast:], pred)
#                     }
#                 else:
#                     metrics["XGBoost"] = {"RMSE": np.nan, "MAPE": np.nan}
#             else:
#                 st.warning("XGBoost: Required feature columns not found.")

#         # --- ARIMA/SARIMA ---
#         if "ARIMA" in models_to_run or "SARIMA" in models_to_run:
#             if 'date' in df.columns and 'dispatch_count' in df.columns:
#                 ts = df.set_index("date")["dispatch_count"]
#                 try:
#                     model = ARIMA(ts, order=(5,1,0))
#                     model_fit = model.fit()
#                     forecast = model_fit.forecast(steps=days_to_forecast)
#                     forecasts["ARIMA/SARIMA"] = forecast.values
#                     if len(ts) >= days_to_forecast:
#                         metrics["ARIMA/SARIMA"] = {
#                             "RMSE": mean_squared_error(ts.values[-days_to_forecast:], forecast.values, squared=False),
#                             "MAPE": mean_absolute_percentage_error(ts.values[-days_to_forecast:], forecast.values)
#                         }
#                     else:
#                         metrics["ARIMA/SARIMA"] = {"RMSE": np.nan, "MAPE": np.nan}
#                 except Exception as e:
#                     st.warning(f"ARIMA/SARIMA forecast failed: {e}")
#             else:
#                 st.warning("ARIMA/SARIMA: Required columns 'date' and 'dispatch_count' not found.")

#         # --- LSTM/GRU/Transformer placeholders ---
#         for model_name in ["LSTM", "GRU", "Transformer"]:
#             if model_name in models_to_run:
#                 st.info(f"{model_name}: Load your pre-trained model (.h5) and integrate here.")
#                 forecasts[model_name] = np.random.randint(5, 20, size=days_to_forecast)  # Placeholder
#                 metrics[model_name] = {"RMSE": np.nan, "MAPE": np.nan}

#         # --- Multi-Model Forecast Comparison ---
#         if forecasts:
#             st.subheader("Multi-Model Forecast Comparison")
#             plt.figure(figsize=(12,6))
#             for model_name, values in forecasts.items():
#                 plt.plot(range(1, days_to_forecast+1), values, label=model_name)
#             plt.xlabel("Days Ahead")
#             plt.ylabel("Dispatch Count")
#             plt.title("Forecast Comparison")
#             plt.legend()
#             st.pyplot(plt)

#         # --- Metrics Table ---
#         if metrics:
#             st.subheader("Forecast Evaluation Metrics")
#             metrics_df = pd.DataFrame(metrics).T
#             st.dataframe(metrics_df)

#         # --- Zone-wise Heatmap ---
#         if all(col in df.columns for col in ["hour_of_day", "dispatch_count", "zone"]):
#             st.subheader("Zone-wise Dispatch Heatmap")
#             pivot = df.pivot_table(index="hour_of_day", columns="zone", values="dispatch_count", aggfunc="sum")
#             fig, ax = plt.subplots(figsize=(10,5))
#             sns.heatmap(pivot, cmap="YlGnBu", ax=ax)
#             st.pyplot(fig)
#         else:
#             st.info("Zone-wise heatmap skipped (missing 'hour_of_day' or 'zone' column).")

# else:
#     st.info("Upload your CSV file to start forecasting.")



# app.py
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error
from sklearn.preprocessing import MinMaxScaler
from xgboost import XGBRegressor
from statsmodels.tsa.arima.model import ARIMA
from prophet import Prophet
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, GRU, Dense
from tensorflow.keras.callbacks import EarlyStopping
import io

st.set_page_config(page_title="Ambulance Dispatch Forecasting", layout="wide")
st.title("🚑 Ambulance Dispatch Forecasting (Excel → Models → Metrics)")

# -------------------------
# Sidebar - inputs
# -------------------------
st.sidebar.header("Settings")
uploaded_file = st.sidebar.file_uploader("Upload Excel file (.xlsx) with ambulance data", type=["xlsx", "xls"])
zone_choice = st.sidebar.selectbox("Run per Zone or Overall?", ["Overall (all zones)", "Specific Zone"])
selected_zone = None
test_days = st.sidebar.number_input("Forecast horizon (days)", min_value=1, max_value=90, value=14)
agg_level = st.sidebar.selectbox("Aggregation level for modeling", ["Daily (recommended)"], index=0)
min_data_days = st.sidebar.number_input("Minimum historic days required to run models", value=60, min_value=14)

# -------------------------
# Utility functions
# -------------------------
def parse_dates(df):
    # Parse CallDateTime to datetime
    if 'CallDateTime' in df.columns:
        df['CallDateTime'] = pd.to_datetime(df['CallDateTime'], errors='coerce')
        # extract date, hour, dayname
        df['date'] = df['CallDateTime'].dt.floor('D')
        df['hour_of_day'] = df['CallDateTime'].dt.hour
        # If DayOfWeek exists already keep it; otherwise create
        if 'DayOfWeek' not in df.columns:
            df['DayOfWeek'] = df['CallDateTime'].dt.day_name()
        # weekend flag
        df['is_weekend'] = df['DayOfWeek'].isin(['Friday','Saturday','Sunday']).astype(int)
    else:
        st.error("No 'CallDateTime' column found in uploaded Excel. Please ensure your file contains this column.")
    return df

def aggregate_daily_counts(df, zone=None):
    # Group by date and optionally zone; return dataframe with columns ['date','zone','count']
    if zone:
        g = df[df['Zone'] == zone].groupby('date').size().rename('count').reset_index()
        g['zone'] = zone
    else:
        g = df.groupby('date').size().rename('count').reset_index()
        g['zone'] = 'ALL'
    # Ensure continuous date index (fill zeros)
    g = g.set_index('date').asfreq('D', fill_value=0).rename_axis('date').reset_index()
    return g[['date','zone','count']]

def train_test_split_series(series, test_size):
    # series is pandas Series indexed by date or numpy array
    if isinstance(series, pd.Series):
        values = series.values
    else:
        values = np.array(series)
    n = len(values)
    if n < test_size + 1:
        return None, None  # not enough data
    train = values[:n - test_size]
    test = values[n - test_size:]
    return train, test

def make_lags(df_counts, lags=7):
    # df_counts has 'count' column
    df = df_counts.copy()
    for i in range(1, lags+1):
        df[f'lag_{i}'] = df['count'].shift(i)
    df = df.dropna().reset_index(drop=True)
    return df

def series_to_supervised(data, n_input, n_out=1):
    # create sequences for LSTM/GRU
    X, y = [], []
    for i in range(len(data) - n_input - n_out + 1):
        X.append(data[i:(i + n_input)])
        y.append(data[(i + n_input):(i + n_input + n_out)])
    return np.array(X), np.array(y)

def build_lstm(input_shape):
    model = Sequential()
    model.add(LSTM(64, activation='tanh', input_shape=input_shape))
    model.add(Dense(1))
    model.compile(optimizer='adam', loss='mse')
    return model

def build_gru(input_shape):
    model = Sequential()
    model.add(GRU(64, activation='tanh', input_shape=input_shape))
    model.add(Dense(1))
    model.compile(optimizer='adam', loss='mse')
    return model

# -------------------------
# Main flow
# -------------------------
if uploaded_file is None:
    st.info("Upload your Excel file (e.g., the one with columns CallDateTime, Zone, etc.).")
    st.stop()

# Load excel
try:
    df_raw = pd.read_excel(uploaded_file, engine='openpyxl')
except Exception as e:
    st.error(f"Failed to read Excel file: {e}")
    st.stop()

st.subheader("File columns detected")
st.write(df_raw.columns.tolist())

# parse and prepare
df = parse_dates(df_raw)

# choose zone if needed
zones = df['Zone'].dropna().unique().tolist() if 'Zone' in df.columns else []
if zone_choice == "Specific Zone":
    if not zones:
        st.warning("No 'Zone' values found — switching to Overall.")
        zone_choice = "Overall (all zones)"
    else:
        selected_zone = st.selectbox("Select Zone:", zones)

# aggregate counts
if zone_choice == "Specific Zone" and selected_zone:
    df_counts = aggregate_daily_counts(df, zone=selected_zone)
else:
    df_counts = aggregate_daily_counts(df, zone=None)

st.subheader("Aggregated daily counts (first & last rows)")
st.write(df_counts.head())
st.write(df_counts.tail())

# minimal data check
if len(df_counts) < min_data_days:
    st.warning(f"Only {len(df_counts)} days of data available. Increase historic data or lower min requirement.")
    # we will still attempt with caution

# prepare series
ts = pd.Series(df_counts['count'].values, index=pd.to_datetime(df_counts['date']))
st.line_chart(ts)

# split into train/test
train_vals, test_vals = train_test_split_series(ts, test_days)
if train_vals is None:
    st.error("Not enough data for the requested test/forecast horizon. Reduce 'Forecast horizon' or provide more history.")
    st.stop()

# container for results
results = {}
metrics = {}

# -------------------------
# 1) Prophet
# -------------------------
st.markdown("## Prophet")
if 'date' in df_counts.columns and 'count' in df_counts.columns:
    df_prophet = df_counts.rename(columns={'date':'ds','count':'y'})[['ds','y']]
    # Fit on train period only
    df_prophet_train = df_prophet.iloc[:len(train_vals)]
    try:
        m = Prophet(daily_seasonality=True)
        m.fit(df_prophet_train)
        future = m.make_future_dataframe(periods=test_days)
        fc = m.predict(future)
        prophet_forecast = fc['yhat'].values[-test_days:]
        results['Prophet'] = prophet_forecast
        # metrics
        rmse_p = mean_squared_error(test_vals, prophet_forecast, squared=False)
        mape_p = mean_absolute_percentage_error(test_vals, prophet_forecast)
        metrics['Prophet'] = {'RMSE': float(rmse_p), 'MAPE': float(mape_p)}
        st.write("Prophet RMSE:", rmse_p, "MAPE:", mape_p)
        # plot
        fig, ax = plt.subplots(figsize=(10,4))
        ax.plot(ts.index[-(len(test_vals)+30):], np.concatenate([train_vals[-30:] if len(train_vals)>30 else train_vals, test_vals]), label='Actual (tail)')
        ax.plot(pd.date_range(ts.index[-test_days], periods=test_days), prophet_forecast, label='Prophet Forecast')
        ax.legend()
        st.pyplot(fig)
    except Exception as e:
        st.warning(f"Prophet failed: {e}")
else:
    st.warning("Prophet skipped: required columns not present.")

# -------------------------
# 2) XGBoost (lag features)
# -------------------------
st.markdown("## XGBoost (lag features)")
lags = 7
df_lags = make_lags(df_counts[['date','count']].rename(columns={'date':'date'}).set_index('date').reset_index())
# ensure datetime index
df_lags['date'] = pd.to_datetime(df_lags['date'])
# train/test split on df_lags
if len(df_lags) > test_days:
    train_l = df_lags.iloc[:len(df_lags)-test_days]
    test_l = df_lags.iloc[len(df_lags)-test_days:]
    feat_cols = [f'lag_{i}' for i in range(1, lags+1)]
    X_train = train_l[feat_cols].values
    y_train = train_l['count'].values
    X_test = test_l[feat_cols].values
    y_test = test_l['count'].values
    try:
        xgb = XGBRegressor(objective='reg:squarederror', n_estimators=200, learning_rate=0.05)
        xgb.fit(X_train, y_train)
        xgb_pred = xgb.predict(X_test)
        results['XGBoost'] = xgb_pred
        rmse_x = mean_squared_error(y_test, xgb_pred, squared=False)
        mape_x = mean_absolute_percentage_error(y_test, xgb_pred)
        metrics['XGBoost'] = {'RMSE': float(rmse_x), 'MAPE': float(mape_x)}
        st.write("XGBoost RMSE:", rmse_x, "MAPE:", mape_x)
        # plot
        fig, ax = plt.subplots(figsize=(10,4))
        ax.plot(test_l['date'], y_test, label='Actual')
        ax.plot(test_l['date'], xgb_pred, label='XGBoost')
        ax.legend()
        st.pyplot(fig)
    except Exception as e:
        st.warning(f"XGBoost failed: {e}")
else:
    st.info("Not enough rows with lag features for XGBoost.")

# -------------------------
# 3) ARIMA
# -------------------------
st.markdown("## ARIMA")
try:
    ts_for_arima = ts.copy()
    # statsmodels expects a Series with datetime index
    model_arima = ARIMA(ts_for_arima[:len(train_vals)], order=(5,1,0))
    arima_fit = model_arima.fit()
    arima_fc = arima_fit.forecast(steps=test_days)
    results['ARIMA'] = arima_fc.values
    rmse_a = mean_squared_error(test_vals, arima_fc.values, squared=False)
    mape_a = mean_absolute_percentage_error(test_vals, arima_fc.values)
    metrics['ARIMA'] = {'RMSE': float(rmse_a), 'MAPE': float(mape_a)}
    st.write("ARIMA RMSE:", rmse_a, "MAPE:", mape_a)
    # plot
    fig, ax = plt.subplots(figsize=(10,4))
    ax.plot(ts.index[-(len(test_vals)+30):], np.concatenate([train_vals[-30:] if len(train_vals)>30 else train_vals, test_vals]), label='Actual (tail)')
    ax.plot(pd.date_range(ts.index[-test_days], periods=test_days), arima_fc.values, label='ARIMA Forecast')
    ax.legend()
    st.pyplot(fig)
except Exception as e:
    st.warning(f"ARIMA failed: {e}")

# -------------------------
# 4) LSTM
# -------------------------
st.markdown("## LSTM")
try:
    # prepare numeric series and scaler
    scaler = MinMaxScaler()
    data_all = ts.values.reshape(-1,1)
    data_scaled = scaler.fit_transform(data_all).flatten()
    n_input = 14  # days of history to use
    Xs, ys = series_to_supervised(data_scaled, n_input, n_out=1)
    # Train/test split
    n_total = Xs.shape[0]
    if n_total > test_days:
        split_idx = n_total - test_days
        X_train_seq, X_test_seq = Xs[:split_idx], Xs[split_idx:]
        y_train_seq, y_test_seq = ys[:split_idx], ys[split_idx:]
        # reshape for LSTM [samples, timesteps, features]
        X_train_seq = X_train_seq.reshape((X_train_seq.shape[0], X_train_seq.shape[1], 1))
        X_test_seq = X_test_seq.reshape((X_test_seq.shape[0], X_test_seq.shape[1], 1))
        model_lstm = build_lstm((X_train_seq.shape[1], 1))
        es = EarlyStopping(monitor='loss', patience=5, restore_best_weights=True, verbose=0)
        model_lstm.fit(X_train_seq, y_train_seq, epochs=50, batch_size=16, verbose=0, callbacks=[es])
        pred_lstm_scaled = model_lstm.predict(X_test_seq).flatten()
        pred_lstm = scaler.inverse_transform(pred_lstm_scaled.reshape(-1,1)).flatten()
        # align length with test_vals
        results['LSTM'] = pred_lstm
        rmse_l = mean_squared_error(test_vals[-len(pred_lstm):], pred_lstm, squared=False)
        mape_l = mean_absolute_percentage_error(test_vals[-len(pred_lstm):], pred_lstm)
        metrics['LSTM'] = {'RMSE': float(rmse_l), 'MAPE': float(mape_l)}
        st.write("LSTM RMSE:", rmse_l, "MAPE:", mape_l)
        # plot
        fig, ax = plt.subplots(figsize=(10,4))
        ax.plot(ts.index[-len(pred_lstm):], test_vals[-len(pred_lstm):], label='Actual')
        ax.plot(ts.index[-len(pred_lstm):], pred_lstm, label='LSTM')
        ax.legend()
        st.pyplot(fig)
    else:
        st.info("Not enough data to train LSTM sequence model.")
except Exception as e:
    st.warning(f"LSTM failed: {e}")

# -------------------------
# 5) GRU
# -------------------------
st.markdown("## GRU")
try:
    # reuse same scaler/data
    n_input = 14
    Xs, ys = series_to_supervised(data_scaled, n_input, n_out=1)
    n_total = Xs.shape[0]
    if n_total > test_days:
        split_idx = n_total - test_days
        X_train_seq, X_test_seq = Xs[:split_idx], Xs[split_idx:]
        y_train_seq, y_test_seq = ys[:split_idx], ys[split_idx:]
        X_train_seq = X_train_seq.reshape((X_train_seq.shape[0], X_train_seq.shape[1], 1))
        X_test_seq = X_test_seq.reshape((X_test_seq.shape[0], X_test_seq.shape[1], 1))
        model_gru = build_gru((X_train_seq.shape[1], 1))
        es = EarlyStopping(monitor='loss', patience=5, restore_best_weights=True, verbose=0)
        model_gru.fit(X_train_seq, y_train_seq, epochs=50, batch_size=16, verbose=0, callbacks=[es])
        pred_gru_scaled = model_gru.predict(X_test_seq).flatten()
        pred_gru = scaler.inverse_transform(pred_gru_scaled.reshape(-1,1)).flatten()
        results['GRU'] = pred_gru
        rmse_g = mean_squared_error(test_vals[-len(pred_gru):], pred_gru, squared=False)
        mape_g = mean_absolute_percentage_error(test_vals[-len(pred_gru):], pred_gru)
        metrics['GRU'] = {'RMSE': float(rmse_g), 'MAPE': float(mape_g)}
        st.write("GRU RMSE:", rmse_g, "MAPE:", mape_g)
        # plot
        fig, ax = plt.subplots(figsize=(10,4))
        ax.plot(ts.index[-len(pred_gru):], test_vals[-len(pred_gru):], label='Actual')
        ax.plot(ts.index[-len(pred_gru):], pred_gru, label='GRU')
        ax.legend()
        st.pyplot(fig)
    else:
        st.info("Not enough data to train GRU sequence model.")
except Exception as e:
    st.warning(f"GRU failed: {e}")

# -------------------------
# Summary table: metrics
# -------------------------
st.header("✅ Summary: Evaluation Metrics (on holdout/test set)")
if metrics:
    metrics_df = pd.DataFrame(metrics).T
    st.dataframe(metrics_df)
else:
    st.info("No metric results to show.")

# -------------------------
# Multi-model comparison plot (test period)
# -------------------------
st.header("Multi-model comparison (on test period)")
plt.figure(figsize=(12,5))
x_dates = pd.date_range(ts.index[-test_days], periods=test_days)
plt.plot(x_dates, test_vals, label='Actual', linewidth=2, color='black')
for name, preds in results.items():
    # ensure length matches test_days; if shorter align to tail
    arr = np.array(preds)
    if len(arr) < test_days:
        arr = np.concatenate([np.full(test_days - len(arr), np.nan), arr])
    plt.plot(x_dates, arr, label=name)
plt.legend()
plt.xlabel("Date")
plt.ylabel("Dispatch count")
st.pyplot(plt)

# -------------------------
# Allow download of each model's forecast predictions (for test horizon)
# -------------------------
st.header("Download forecasts (CSV)")
for name, preds in results.items():
    df_out = pd.DataFrame({
        'date': pd.date_range(ts.index[-test_days], periods=test_days),
        'model': name,
        'forecast': np.array(preds).reshape(-1,)
    })
    csv = df_out.to_csv(index=False).encode('utf-8')
    st.download_button(label=f"Download {name} forecast CSV", data=csv, file_name=f"{name}_forecast.csv", mime="text/csv")

st.success("Done — models trained and evaluated on your data. Adjust settings in the sidebar and re-run if you want different horizon or zone.")
