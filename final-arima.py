# arima_weekly_forecast_updated_v2.py
import os
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

warnings.filterwarnings("ignore")

# -------- CONFIG ----------
INPUT_FILE = "final-2-data_v6.xlsx"   # change if needed
DATE_COL = "CallDateTime"
ZONE_COL = "Zone"

# New main output folder
OUTPUT_FOLDER = "arima-model_results"
PLOTS_FOLDER = os.path.join(OUTPUT_FOLDER, "plots")
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
os.makedirs(PLOTS_FOLDER, exist_ok=True)

FORECAST_H = 12   # weeks forecast horizon
TRAIN_TEST_SPLIT_RATIO = 0.8  # for simple backtest/eval

# Default ARIMA order (p,d,q) if auto_arima not available
DEFAULT_ORDER = (1, 1, 1)
DEFAULT_SEASONAL_ORDER = (0, 0, 0, 0)  # set s=52 below if you want yearly seasonality

# Try to import pmdarima.auto_arima
try:
    from pmdarima import auto_arima
    PMDARIMA_AVAILABLE = True
except Exception:
    PMDARIMA_AVAILABLE = False

from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error

# --------- HELPERS ----------
def aggregate_weekly(df, date_col=DATE_COL, zone_col=ZONE_COL):
    df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
    df['week_start'] = df[date_col].dt.to_period('W').apply(lambda r: r.start_time)
    weekly = df.groupby([zone_col, 'week_start']).size().reset_index(name='actual')
    return weekly

def ensure_continuous_weeks(df_zone):
    start = df_zone['week_start'].min()
    end = df_zone['week_start'].max()
    idx = pd.date_range(start, end, freq='W-MON')  # Monday weeks
    df_idx = pd.DataFrame({'week_start': idx})
    df_zone = df_idx.merge(df_zone, on='week_start', how='left').fillna(0)
    return df_zone

def fit_sarimax_and_forecast(series, forecast_h=FORECAST_H, order=DEFAULT_ORDER, seasonal_order=DEFAULT_SEASONAL_ORDER):
    model = SARIMAX(series, order=order, seasonal_order=seasonal_order,
                    enforce_stationarity=False, enforce_invertibility=False)
    res = model.fit(disp=False)
    start = series.index[0]
    end = series.index[-1] + pd.Timedelta(weeks=forecast_h)
    pred = res.get_prediction(start=start, end=end)
    pred_mean = pred.predicted_mean
    return pred_mean, res

# --------- MAIN ----------
def main():
    print("[INFO] Loading data...")
    df = pd.read_excel(INPUT_FILE)
    if DATE_COL not in df.columns or ZONE_COL not in df.columns:
        raise ValueError(f"Input must contain columns {DATE_COL} and {ZONE_COL}")

    print("[INFO] Aggregating weekly counts per zone...")
    weekly = aggregate_weekly(df)

    zones = weekly[ZONE_COL].unique()
    summary = []

    for zone in zones:
        print(f"\n[ZONE] {zone}")
        df_zone = weekly[weekly[ZONE_COL] == zone][['week_start','actual']].copy()
        df_zone = ensure_continuous_weeks(df_zone)
        df_zone = df_zone.sort_values('week_start').reset_index(drop=True)
        df_zone.index = pd.to_datetime(df_zone['week_start'])

        series = df_zone['actual'].astype(float)
        n = len(series)
        if n < 10:
            print(f"[WARN] Not enough weeks ({n}) for zone {zone}, skipping.")
            continue

        # Split for simple backtest
        split_point = int(n * TRAIN_TEST_SPLIT_RATIO)
        train_series = series.iloc[:split_point]
        test_series = series.iloc[split_point:]

        # Optionally find best ARIMA with pmdarima
        if PMDARIMA_AVAILABLE:
            print("[INFO] Finding best ARIMA order via auto_arima (may take time)...")
            try:
                stepwise = auto_arima(train_series, start_p=0, start_q=0,
                                       max_p=4, max_q=4, seasonal=False,
                                       d=None, trace=False, error_action='ignore',
                                       suppress_warnings=True, stepwise=True)
                order = stepwise.order
                seasonal_order = (0,0,0,0)
                print(f"[INFO] auto_arima selected order={order}, seasonal={seasonal_order}")
            except Exception as e:
                print("[WARN] auto_arima failed, using default order. Err:", e)
                order = DEFAULT_ORDER
                seasonal_order = DEFAULT_SEASONAL_ORDER
        else:
            order = DEFAULT_ORDER
            seasonal_order = DEFAULT_SEASONAL_ORDER

        # Fit on training and forecast for test period (backtest)
        print(f"[INFO] Fitting SARIMAX order={order} ...")
        try:
            model_bt = SARIMAX(train_series, order=order, seasonal_order=seasonal_order,
                               enforce_stationarity=False, enforce_invertibility=False).fit(disp=False)
            bt_pred = model_bt.get_forecast(steps=len(test_series)).predicted_mean

            # compute RMSE and MAPE
            rmse = np.sqrt(mean_squared_error(test_series.values, bt_pred.values))
            mape = mean_absolute_percentage_error(test_series.values, bt_pred.values) * 100  # %
            
            print(f"[EVAL] Backtest RMSE for {zone}: {rmse:.2f}")
            print(f"[EVAL] Backtest MAPE for {zone}: {mape:.2f}%")
        except Exception as e:
            print(f"[WARN] Backtest failed: {e}")
            rmse = None
            mape = None

        # Fit on full series and forecast future
        try:
            full_pred_mean, res_full = fit_sarimax_and_forecast(series, forecast_h=FORECAST_H, order=order, seasonal_order=seasonal_order)
        except Exception as e:
            print(f"[ERROR] Full model fit/forecast failed for {zone}: {e}")
            continue

        # Build output DataFrame
        out_index = full_pred_mean.index
        df_out = pd.DataFrame({
            'datetime': out_index,
            'actual': [series.get(idx, np.nan) for idx in out_index],
            'predicted_arima': full_pred_mean.values
        })

        # Save CSV
        safe_zone = str(zone).replace(" ", "_").replace("/", "_")
        out_csv = os.path.join(OUTPUT_FOLDER, f"arima_results_{safe_zone}.csv")
        df_out.to_csv(out_csv, index=False)
        print(f"[INFO] Saved predictions CSV: {out_csv}")

        # Plot (historical + forecast)
        plt.figure(figsize=(12,5))
        plt.plot(df_out['datetime'], df_out['actual'], label='Actual', color='black')
        plt.plot(df_out['datetime'], df_out['predicted_arima'], label='ARIMA Forecast', color='blue')
        plt.axvline(series.index[-1], color='gray', linestyle='--', alpha=0.6, label='Forecast start')
        plt.title(f"Weekly Calls - {zone}")
        plt.xlabel("Week")
        plt.ylabel("Call Count")
        plt.legend()
        plt.tight_layout()
        plot_file = os.path.join(PLOTS_FOLDER, f"arima_{safe_zone}.png")
        plt.savefig(plot_file)
        plt.close()
        print(f"[INFO] Saved plot: {plot_file}")

        summary.append({
            'zone': zone,
            'weeks': n,
            'rmse': rmse,
            'mape': mape,
            'csv': out_csv,
            'plot': plot_file
        })

    # Summarize
    summary_df = pd.DataFrame(summary)
    summary_df.to_csv(os.path.join(OUTPUT_FOLDER, "arima_summary.csv"), index=False)
    print("\n[INFO] All zones processed. Summary saved to", os.path.join(OUTPUT_FOLDER, "arima_summary.csv"))
    print("[INFO] Check the output folder for per-zone CSVs and plots inside 'arima-model_results'.")
    
if __name__ == "__main__":
    main()
