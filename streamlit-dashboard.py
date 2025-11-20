import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from io import BytesIO

# -----------------------------
#     PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Ambulance Forecasting Dashboard",
    layout="wide",
    page_icon="🚑"
)

st.title("🚑 Ambulance Dispatch Forecasting Dashboard")
st.write("Upload dataset → Select Zone → Choose Model → View Forecasts & Metrics")

# -----------------------------
#     SIDEBAR
# -----------------------------
st.sidebar.header("⚙️ Controls")

uploaded_file = st.sidebar.file_uploader("Upload Final Dataset (CSV/XLSX)", type=["csv", "xlsx"])

model = st.sidebar.selectbox(
    "Select Forecasting Model",
    ["ARIMA", "SARIMA", "LSTM", "GRU", "Transformer"]
)

forecast_horizon = st.sidebar.slider("Forecast Horizon (weeks)", 1, 52, 12)

run_button = st.sidebar.button("Run Forecast")

# -----------------------------
#     UTILITIES
# -----------------------------
def load_data(file):
    if file.name.endswith(".csv"):
        return pd.read_csv(file)
    return pd.read_excel(file)

def plot_series(actual, predicted, zone):
    fig, ax = plt.subplots(figsize=(12, 4))
    ax.plot(actual.index, actual.values, label="Actual", color="black")
    ax.plot(predicted.index, predicted.values, label="Forecast", color="blue")
    ax.set_title(f"Weekly Forecast - {zone}")
    ax.legend()
    st.pyplot(fig)

def compute_metrics(actual, predicted):
    rmse = np.sqrt(np.mean((actual - predicted)**2))
    mape = np.mean(np.abs((actual - predicted) / (actual + 1e-6))) * 100
    return rmse, mape

# -----------------------------
#     MAIN LOGIC
# -----------------------------
if uploaded_file:
    df = load_data(uploaded_file)
    
    # Check columns
    required = ["CallDateTime", "Zone"]
    if not all(col in df.columns for col in required):
        st.error("Dataset must include columns: CallDateTime, Zone")
        st.stop()
    
    df["CallDateTime"] = pd.to_datetime(df["CallDateTime"], errors="coerce")
    df["week_start"] = df["CallDateTime"].dt.to_period("W").apply(lambda r: r.start_time)
    
    zones = df["Zone"].unique()
    zone_selected = st.sidebar.selectbox("Select Zone", zones)
    
    zone_df = df[df["Zone"] == zone_selected]
    weekly = zone_df.groupby("week_start").size().reset_index(name="count")
    weekly = weekly.set_index("week_start")

    st.subheader(f"📊 Weekly Dispatch Demand – {zone_selected}")
    st.line_chart(weekly["count"])

    if run_button:
        st.subheader(f"🔮 Running {model} Forecast...")
        
        # -----------------------------
        # Dummy Forecast (replace with model later)
        # -----------------------------
        # Smooth + trend + noise just for UI display
        hist = weekly["count"]
        future_index = pd.date_range(
            start=hist.index[-1] + pd.Timedelta(weeks=1),
            periods=forecast_horizon,
            freq="W-MON"
        )
        
        predicted = pd.Series(
            hist.values[-1] + np.random.randn(forecast_horizon).cumsum(),
            index=future_index
        )
        
        # -----------------------------
        # METRICS
        # -----------------------------
        rmse, mape = compute_metrics(hist[-len(predicted):].values, predicted.values)
        
        col1, col2 = st.columns(2)
        col1.metric("RMSE", f"{rmse:.2f}")
        col2.metric("MAPE", f"{mape:.2f}%")

        # -----------------------------
        # PLOT
        # -----------------------------
        st.subheader("📈 Forecast Plot")
        plot_series(hist, predicted, zone_selected)

        # -----------------------------
        # DOWNLOAD RESULTS
        # -----------------------------
        result_df = pd.DataFrame({
            "datetime": list(hist.index) + list(predicted.index),
            "actual": list(hist.values) + [None] * len(predicted),
            "forecast": [None] * len(hist) + list(predicted.values)
        })
        
        to_download = result_df.to_csv(index=False).encode("utf-8")
        
        st.download_button(
            "📥 Download Forecast CSV",
            data=to_download,
            file_name=f"forecast_{zone_selected}.csv",
            mime="text/csv"
        )

else:
    st.info("⬅ Upload a dataset to begin.")
