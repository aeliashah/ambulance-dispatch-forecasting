# src/advanced_dispatch_dashboard.py
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime
from io import BytesIO
import json
import joblib
import warnings
warnings.filterwarnings("ignore")

# Explanations
try:
    import shap
except Exception:
    shap = None

try:
    from lime.lime_tabular import LimeTabularExplainer
except Exception:
    LimeTabularExplainer = None

# -----------------------
# Page config / Styles
# -----------------------
st.set_page_config(page_title="🚑 Ambulance Dispatch Forecast Dashboard",
                   layout="wide",
                   page_icon="🚑")

BASE_DIR = Path.cwd()

# CSS: corporate header + dark theme optional
BASE_CSS = """
<style>
.header {
  display:flex; align-items:center; gap:12px; padding:12px 0;
}
.logo {
  width:64px; height:64px; border-radius:8px; object-fit:cover;
}
.kpi-card { padding:10px; border-radius:8px; box-shadow: 0 6px 18px rgba(0,0,0,0.08); }
.small { font-size:12px; color: #777; }
</style>
"""

# Dark theme CSS (applies if toggled)
DARK_CSS = """
<style>
body, .css-1d391kg { background-color: #0f1724; color: #e6eef6; }
[data-testid="stSidebar"] { background-color:#071126 !important; }
.css-1v3fvcr { color: #e6eef6; }
a { color: #7dd3fc !important; }
</style>
"""

# -----------------------
# Utilities
# -----------------------
def read_any_file(file):
    if hasattr(file, "read"):
        # streamlit uploader
        name = file.name
        if name.endswith(".csv"):
            return pd.read_csv(file)
        else:
            return pd.read_excel(file)
    else:
        p = Path(file)
        if p.suffix == ".csv":
            return pd.read_csv(p)
        return pd.read_excel(p)

def safe_to_datetime(s):
    return pd.to_datetime(s, errors="coerce")

def seasonal_shift(dt):
    # categorize shifts: morning / afternoon / night
    h = dt.hour
    if 6 <= h < 14:
        return "Morning"
    if 14 <= h < 22:
        return "Evening"
    return "Night"

def compute_metrics(actual, predicted):
    actual = np.asarray(actual)
    predicted = np.asarray(predicted)
    # align lengths
    if len(actual) != len(predicted):
        n = min(len(actual), len(predicted))
        actual = actual[-n:]
        predicted = predicted[-n:]
    rmse = np.sqrt(np.mean((actual - predicted)**2))
    mape = np.mean(np.abs((actual - predicted) / (actual + 1e-8))) * 100
    mae = np.mean(np.abs(actual - predicted))
    return float(rmse), float(mape), float(mae)

def csv_download_bytes(df, fname="data.csv"):
    return df.to_csv(index=False).encode("utf-8")

def to_excel_bytes(df):
    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="xlsxwriter") as writer:
        df.to_excel(writer, index=False)
    return buffer.getvalue()

# -----------------------
# Sidebar / Inputs
# -----------------------
with st.sidebar:
    # st.markdown("<div style='display:flex;align-items:center;gap:12px'>"
    #             "<img src='https://upload.wikimedia.org/wikipedia/en/2/2b/NED_University_logo.png' width=48/>"
    #             "<div><b>Aelia Shah</b><br><span class='small'>NED University • Data Sciences</span></div>"
    #             "</div>", unsafe_allow_html=True)
    st.title("Controls")
    uploaded_file = st.file_uploader("Upload final dataset (CSV / XLSX)", type=["csv","xlsx"])
    dataset_path = st.text_input("Or enter local file path (optional)", value="")
    st.markdown("---")
    st.markdown("**Forecast Settings**")
    model_choice = st.selectbox("Forecast model (placeholder — add your model load)", 
                                ["Auto (choose best)", "ARIMA", "SARIMA", "LSTM", "GRU", "Transformer"])
    forecast_weeks = st.slider("Forecast horizon (weeks)", 1, 52, 12)
    st.markdown("---")
    st.markdown("**UI / Theme**")
    dark_mode = st.checkbox("Enterprise Dark Theme", value=False)
    show_shap = st.checkbox("Enable SHAP explanations (if model available)", value=True)
    show_lime = st.checkbox("Enable LIME explanations (if model available)", value=False)
    st.markdown("---")
    run_button = st.button("Run Analysis", type="primary")

# Apply theme
st.markdown(BASE_CSS, unsafe_allow_html=True)
if dark_mode:
    st.markdown(DARK_CSS, unsafe_allow_html=True)

# -----------------------
# Header
# -----------------------
col1, col2 = st.columns([0.12, 0.88])
with col1:
    st.image("https://upload.wikimedia.org/wikipedia/en/2/2b/NED_University_logo.png", width=72)
with col2:
    st.markdown("<div class='header'><div><h1 style='margin:0'>🚑 Ambulance Dispatch Forecast</h1>"
                "<div class='small'>Professional Dashboard • Weekly forecasts • Explainability • Zone analytics</div></div></div>", unsafe_allow_html=True)

st.markdown("---")

# -----------------------
# Load dataset
# -----------------------
df = None
if uploaded_file:
    try:
        df = read_any_file(uploaded_file)
    except Exception as e:
        st.error(f"Could not read uploaded file: {e}")
elif dataset_path:
    p = Path(dataset_path)
    if p.exists():
        try:
            df = read_any_file(p)
        except Exception as e:
            st.error(f"Could not read file at {dataset_path}: {e}")

if df is None:
    st.info("Upload or point to a dataset to begin. The sample columns expected are: CallDateTime, Zone. Other helpful columns: DelayReason, Refused, Shift, District")
    st.stop()

# -----------------------
# Basic validation & auto-detect columns
# -----------------------
st.success("Dataset loaded")
st.write(f"Rows: {len(df):,} — Columns: {len(df.columns)}")
st.dataframe(df.head(5))

# necessary column names
if "CallDateTime" not in df.columns:
    # try common alternatives
    for cand in ["call_datetime","callDateTime","DateTime","datetime","timestamp"]:
        if cand in df.columns:
            df["CallDateTime"] = df[cand]
            break

if "Zone" not in df.columns and "zone" in df.columns:
    df["Zone"] = df["zone"]

required = ["CallDateTime","Zone"]
if not all(c in df.columns for c in required):
    st.error(f"Dataset must include columns: {required}. Found: {list(df.columns)}")
    st.stop()

# Normalize columns
df["CallDateTime"] = safe_to_datetime(df["CallDateTime"])
df = df.dropna(subset=["CallDateTime","Zone"])  # drop invalid rows
df["Zone"] = df["Zone"].astype(str)

# derive columns
df["week_start"] = df["CallDateTime"].dt.to_period("W").apply(lambda r: r.start_time)
df["shift"] = df["CallDateTime"].apply(seasonal_shift)
if "DelayReason" not in df.columns and "delay_reason" in df.columns:
    df["DelayReason"] = df["delay_reason"]
if "Refused" not in df.columns and "refused" in df.columns:
    df["Refused"] = df["refused"]

# aggregate weekly counts per zone
weekly_all = df.groupby(["Zone","week_start"]).size().reset_index(name="count")
zones = sorted(df["Zone"].unique())

# -----------------------
# Tabs / Layout
# -----------------------
tabs = st.tabs(["Overview","Weekly Trends","Forecasting","Model Performance","Explainability","Zone Comparison","Download & Report"])

# ---------- Overview Tab ----------
with tabs[0]:
    st.subheader("Executive Summary")
    # KPIs (global)
    total_calls = len(df)
    last_week = df["week_start"].max()
    calls_last_week = weekly_all[weekly_all["week_start"]==last_week]["count"].sum() if last_week is not None else 0
    avg_weekly = weekly_all.groupby("week_start")["count"].sum().mean()
    st.markdown("<div style='display:flex;gap:18px'>", unsafe_allow_html=True)
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Total Calls", f"{total_calls:,}")
    k2.metric("Calls (Last Week)", f"{int(calls_last_week):,}")
    k3.metric("Avg Weekly Calls", f"{int(avg_weekly):,}")
    k4.metric("Zones", f"{len(zones)}")
    st.markdown("</div>", unsafe_allow_html=True)

    # Delays summary if available
    st.markdown("### Delays & Refused Service")
    cols = st.columns(3)
    if "DelayReason" in df.columns:
        dr = df["DelayReason"].value_counts().reset_index().rename(columns={"index":"reason","DelayReason":"count"})
        cols[0].write("Delays by Reason")
        cols[0].dataframe(dr.head(10))
        fig = px.pie(dr.head(8), names="reason", values="count", title="Top Delay Reasons")
        cols[1].plotly_chart(fig, width="stretch")
    else:
        cols[0].info("DelayReason column not found")

    if "Refused" in df.columns:
        refused = df[df["Refused"].astype(bool)]
        cols[2].write("Refused Cases")
        cols[2].metric("Refused Count", int(len(refused)))
    else:
        cols[2].info("Refused column not found")

# ---------- Weekly Trends ----------
with tabs[1]:
    st.subheader("Weekly Dispatch Trends")
    zone_sel = st.selectbox("Choose zone to inspect", zones, index=0, key="trend_zone")
    zone_weekly = weekly_all[weekly_all["Zone"]==zone_sel].set_index("week_start").sort_index()
    if len(zone_weekly)==0:
        st.warning("No weekly data for this zone")
    else:
        st.line_chart(zone_weekly["count"], use_container_width=False, width="stretch")
        st.write("Statistics")
        st.table(zone_weekly["count"].describe().astype(str))

    # shift analysis
    st.markdown("### Shift Analysis (Distribution)")
    shift_ct = df[df["Zone"]==zone_sel]["shift"].value_counts()
    st.bar_chart(shift_ct)

# ---------- Forecasting ----------
with tabs[2]:
    st.subheader("Forecasting Engine")
    st.markdown("Select zone(s) and run forecast. This app uses a placeholder forecast (random walk + trend). Replace with your model in `load_model_for_name` and forecasting section.")
    selected_zones = st.multiselect("Zones to forecast (multiple allowed)", zones, default=[zones[0]])
    run_forecast = st.button("Run Forecast for selected zones", key="run_forecast_btn")
    forecast_results = {}

    # placeholder: model loader (customize to use joblib.load or hopsworks)
    def load_model_for_name(name):
        # try local folder 'models/{name}.pkl' or similar
        model_path = BASE_DIR / "models" / f"{name}.pkl"
        if model_path.exists():
            try:
                return joblib.load(model_path)
            except Exception:
                return None
        return None

    if run_forecast and len(selected_zones)>0:
        with st.spinner("Generating forecasts..."):
            for z in selected_zones:
                hist = weekly_all[weekly_all["Zone"]==z].set_index("week_start")["count"].sort_index()
                if len(hist)<4:
                    st.warning(f"Zone {z} has insufficient history ({len(hist)} weeks). Forecast will be rough.")
                last_val = hist.iloc[-1] if len(hist)>0 else 10
                # simple placeholder forecast: linear trend + noise
                idx = pd.date_range(start=(hist.index[-1] if len(hist)>0 else pd.Timestamp.now()), periods=forecast_weeks+1, freq="W-MON")[1:]
                trend = np.linspace(last_val, last_val*(1+0.02*forecast_weeks), forecast_weeks)
                noise = np.random.randn(forecast_weeks).cumsum() * max(1, last_val*0.05)
                preds = np.maximum(0, trend + noise)
                forecast_results[z] = pd.Series(preds, index=idx)

        # show multi-zone comparison plot
        fig = px.line(title="Forecasts for selected zones")
        for z, s in forecast_results.items():
            fig.add_scatter(x=s.index, y=s.values, mode="lines+markers", name=f"{z} (forecast)")
        st.plotly_chart(fig, width="stretch")

        # show each zone metrics and downloadable csv
        for z, s in forecast_results.items():
            st.markdown(f"#### Zone: {z}")
            hist = weekly_all[weekly_all["Zone"]==z].set_index("week_start")["count"].sort_index()
            # compute metrics against last n if available
            if len(hist)>=len(s):
                eval_actual = hist[-len(s):].values
                rmse, mape, mae = compute_metrics(eval_actual, s.values)
            else:
                rmse, mape, mae = (np.nan, np.nan, np.nan)
            c1, c2, c3 = st.columns(3)
            c1.metric("RMSE", f"{rmse:.2f}" if not np.isnan(rmse) else "N/A")
            c2.metric("MAPE", f"{mape:.2f}%" if not np.isnan(mape) else "N/A")
            c3.metric("MAE", f"{mae:.2f}" if not np.isnan(mae) else "N/A")

            # combined dataframe
            combined_df = pd.DataFrame({
                "datetime": list(hist.index) + list(s.index),
                "actual": list(hist.values) + [None]*len(s),
                "forecast": [None]*len(hist) + list(s.values)
            })
            st.download_button(f"Download forecast CSV ({z})", data=csv_download_bytes(combined_df), file_name=f"forecast_{z}.csv")

# ---------- Model Performance ----------
# with tabs[3]:
#     st.subheader("Model Performance & Comparison")
#     st.markdown("If you have trained model metrics JSON (model_metrics.json), place it in project root to display comparative scores.")
#     mm_path = BASE_DIR / "model_metrics.json"
#     if mm_path.exists():
#         try:
#             mm = pd.read_json(mm_path)
#             st.dataframe(mm.T)
#         except Exception as e:
#             st.error(f"Could not parse model_metrics.json: {e}")
#     else:
#         st.info("model_metrics.json not found — metrics will show after running model training pipeline.")


# new

# ---------- Model Performance ----------
with tabs[3]:
    st.subheader("Model Performance & Comparison")

    mm_path = BASE_DIR / "model_metrics.json"

    # -------------------------
    # 1) Load model_metrics.json
    # -------------------------
    if mm_path.exists():
        try:
            mm = pd.read_json(mm_path)
            st.markdown("### 📊 Model Metrics (RMSE / MAPE / MAE / R² etc.)")
            st.dataframe(mm.T)
        except Exception as e:
            st.error(f"Could not parse model_metrics.json: {e}")
    else:
        st.info("model_metrics.json not found — metrics will show after running model training pipeline.")

    st.markdown("---")

    # -------------------------
    # 2) Load visual plots
    # -------------------------
    st.markdown("### 📈 Training & Evaluation Plots (Auto-loaded from /plots folder)")

    PLOT_DIR = BASE_DIR / "plots"

    if not PLOT_DIR.exists():
        st.warning("No /plots directory found. Create a 'plots' folder in your Space and add PNG/JPG plots.")
    else:
        plot_files = (
            list(PLOT_DIR.glob("*.png")) +
            list(PLOT_DIR.glob("*.jpg")) +
            list(PLOT_DIR.glob("*.jpeg"))
        )

        if len(plot_files) == 0:
            st.info("No plot files found in the /plots folder.")
        else:
            for plot in plot_files:
                st.markdown(f"**{plot.name}**")
                st.image(str(plot), use_container_width=True)
                st.markdown("---")

# ---------- Explainability (SHAP / LIME) ----------
with tabs[4]:
    st.subheader("Explainable AI")
    if not show_shap and not show_lime:
        st.info("Enable SHAP or LIME in the sidebar to see explanations.")
    else:
        # pick a zone + instance
        shap_zone = st.selectbox("Choose zone for explanation", zones, index=0, key="shap_zone")
        features = ["count"]  # default
        # Prepare a small features table from weekly history aggregated features
        w = weekly_all[weekly_all["Zone"]==shap_zone].set_index("week_start").sort_index()
        if len(w) < 4:
            st.warning("Not enough data to compute local explanations.")
        else:
            # create simple features for demo: last 3 weeks counts, rolling mean, rolling std
            X = pd.DataFrame({
                "lag_1": w["count"].shift(1),
                "lag_2": w["count"].shift(2),
                "lag_3": w["count"].shift(3),
                "roll_mean_3": w["count"].rolling(3).mean(),
                "roll_std_3": w["count"].rolling(3).std().fillna(0)
            }).dropna()
            X = X.reset_index(drop=True)
            st.write("Feature sample (last rows):")
            st.dataframe(X.tail())

            # train a simple RF for demonstration (local explainers)
            rf_demo = None
            try:
                from sklearn.ensemble import RandomForestRegressor
                rf_demo = RandomForestRegressor(n_estimators=50, random_state=42)
                rf_demo.fit(X.values, w["count"].iloc[3:].values)  # aligned
            except Exception as e:
                st.error(f"Could not train local demo model for explainers: {e}")

            if rf_demo is not None:
                # choose instance
                idx = st.slider("Select row index for explanation (0 = oldest)", 0, len(X)-1, len(X)-1)
                inst = X.iloc[[idx]].values

                if show_shap and shap is not None:
                    try:
                        expl = shap.Explainer(rf_demo, X.values)
                        sv = expl(inst)
                        st.write("SHAP (bar)")
                        fig_shap, ax = plt.subplots(figsize=(6,3))
                        shap.plots.bar(sv, max_display=6, show=False)
                        st.pyplot(fig_shap, bbox_inches='tight')
                    except Exception as e:
                        st.error(f"SHAP error: {e}")
                elif show_shap:
                    st.error("SHAP not installed. Install `shap` package to enable this.")

                if show_lime and LimeTabularExplainer is not None:
                    exp = LimeTabularExplainer(X.values, feature_names=X.columns.tolist(), mode="regression")
                    exp_inst = exp.explain_instance(inst.ravel(), rf_demo.predict, num_features=5)
                    fig_lime = exp_inst.as_pyplot_figure()
                    st.write("LIME Explanation")
                    st.pyplot(fig_lime)
                elif show_lime:
                    st.error("LIME not installed. Install `lime` package to enable this.")

# ---------- Zone Comparison ----------
with tabs[5]:
    st.subheader("Zone Comparison")
    multi = st.multiselect("Select zones to compare", zones, default=zones[:3])
    if multi:
        comp = weekly_all[weekly_all["Zone"].isin(multi)].pivot_table(index="week_start", columns="Zone", values="count", fill_value=0)
        st.line_chart(comp, width=800)
        st.write("Summary stats for selected zones")
        st.dataframe(comp.describe().T)

# ---------- Download & Report ----------
with tabs[6]:
    st.subheader("Export & Report")
    st.write("Download snapshots or a combined report.")
    # full aggregated CSV
    agg = weekly_all.groupby(["Zone","week_start"])["count"].sum().reset_index()
    st.download_button("Download aggregated weekly CSV", data=csv_download_bytes(agg), file_name="weekly_aggregated.csv")
    st.download_button("Download raw dataset (CSV)", data=csv_download_bytes(df), file_name="raw_dataset.csv")
    if st.button("Export quick PDF report (basic)"):
        # lightweight PDF generation using matplotlib (summary) - placeholder
        st.info("PDF export not implemented in this demo. Use notebook/report generator to create polished PDF.")

# Footer
st.markdown("---")
st.caption(f"Generated: {datetime.now():%Y-%m-%d %H:%M:%S} • Built for FYP presentation • Customize model loading for production")
#   GOOD ONE ABOVE WORKED