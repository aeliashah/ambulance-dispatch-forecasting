# # transformer_weekly_forecast.py
# import os
# import warnings
# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error

# import torch
# import torch.nn as nn
# from torch.utils.data import Dataset, DataLoader

# warnings.filterwarnings("ignore")

# # -------- CONFIG ----------
# INPUT_FILE = "final-2-data_v6.xlsx"
# DATE_COL = "CallDateTime"
# ZONE_COL = "Zone"

# OUTPUT_FOLDER = "transformer-model_results"
# PLOTS_FOLDER = os.path.join(OUTPUT_FOLDER, "plots")
# os.makedirs(OUTPUT_FOLDER, exist_ok=True)
# os.makedirs(PLOTS_FOLDER, exist_ok=True)

# FORECAST_H = 12
# TRAIN_TEST_SPLIT_RATIO = 0.8

# SEQ_LEN = 8  # how many past weeks to use for predicting next week
# BATCH_SIZE = 16
# EPOCHS = 50
# LR = 0.001

# DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# # --------- HELPERS ----------
# def aggregate_weekly(df, date_col=DATE_COL, zone_col=ZONE_COL):
#     df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
#     df['week_start'] = df[date_col].dt.to_period('W').apply(lambda r: r.start_time)
#     weekly = df.groupby([zone_col, 'week_start']).size().reset_index(name='actual')
#     return weekly

# def ensure_continuous_weeks(df_zone):
#     start = df_zone['week_start'].min()
#     end = df_zone['week_start'].max()
#     idx = pd.date_range(start, end, freq='W-MON')
#     df_idx = pd.DataFrame({'week_start': idx})
#     df_zone = df_idx.merge(df_zone, on='week_start', how='left').fillna(0)
#     return df_zone

# # --------- Dataset for Transformer ----------
# class TimeSeriesDataset(Dataset):
#     def __init__(self, series, seq_len=SEQ_LEN):
#         self.series = series.values.astype(np.float32)
#         self.seq_len = seq_len

#     def __len__(self):
#         return len(self.series) - self.seq_len

#     def __getitem__(self, idx):
#         x = self.series[idx:idx+self.seq_len]
#         y = self.series[idx+self.seq_len]
#         return torch.tensor(x).unsqueeze(-1), torch.tensor(y).unsqueeze(-1)

# # --------- Transformer Model ----------
# class TransformerModel(nn.Module):
#     def __init__(self, input_size=1, d_model=64, nhead=4, num_layers=2, dropout=0.1):
#         super().__init__()
#         self.input_proj = nn.Linear(input_size, d_model)
#         encoder_layer = nn.TransformerEncoderLayer(d_model=d_model, nhead=nhead, dropout=dropout)
#         self.transformer = nn.TransformerEncoder(encoder_layer, num_layers=num_layers)
#         self.decoder = nn.Linear(d_model, 1)

#     def forward(self, x):
#         # x: (batch, seq_len, 1) -> (seq_len, batch, d_model)
#         x = self.input_proj(x)
#         x = x.permute(1,0,2)
#         out = self.transformer(x)
#         out = out[-1,:,:]  # last time step
#         out = self.decoder(out)
#         return out

# # --------- MAIN ----------
# def main():
#     print("[INFO] Loading data...")
#     df = pd.read_excel(INPUT_FILE)
#     if DATE_COL not in df.columns or ZONE_COL not in df.columns:
#         raise ValueError(f"Input must contain columns {DATE_COL} and {ZONE_COL}")

#     print("[INFO] Aggregating weekly counts per zone...")
#     weekly = aggregate_weekly(df)

#     zones = weekly[ZONE_COL].unique()
#     summary = []

#     for zone in zones:
#         print(f"\n[ZONE] {zone}")
#         df_zone = weekly[weekly[ZONE_COL] == zone][['week_start','actual']].copy()
#         df_zone = ensure_continuous_weeks(df_zone)
#         df_zone = df_zone.sort_values('week_start').reset_index(drop=True)
#         df_zone.index = pd.to_datetime(df_zone['week_start'])

#         series = df_zone['actual'].astype(np.float32)
#         n = len(series)
#         if n < SEQ_LEN+2:
#             print(f"[WARN] Not enough weeks ({n}) for zone {zone}, skipping.")
#             continue

#         # Train/test split
#         split_point = int(n * TRAIN_TEST_SPLIT_RATIO)
#         train_series = series.iloc[:split_point]
#         test_series = series.iloc[split_point:]

#         train_dataset = TimeSeriesDataset(train_series, SEQ_LEN)
#         train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True)

#         # Model
#         model = TransformerModel().to(DEVICE)
#         criterion = nn.MSELoss()
#         optimizer = torch.optim.Adam(model.parameters(), lr=LR)

#         # Training
#         model.train()
#         for epoch in range(EPOCHS):
#             epoch_loss = 0
#             for x_batch, y_batch in train_loader:
#                 x_batch, y_batch = x_batch.to(DEVICE), y_batch.to(DEVICE)
#                 optimizer.zero_grad()
#                 y_pred = model(x_batch)
#                 loss = criterion(y_pred, y_batch)
#                 loss.backward()
#                 optimizer.step()
#                 epoch_loss += loss.item()
#             if (epoch+1) % 10 == 0:
#                 print(f"Epoch {epoch+1}/{EPOCHS} - Loss: {epoch_loss/len(train_loader):.4f}")

#         # Forecast on test period (backtest)
#         model.eval()
#         pred_list = []
#         series_input = train_series[-SEQ_LEN:].tolist()
#         with torch.no_grad():
#             for i in range(len(test_series)):
#                 x_input = torch.tensor(series_input[-SEQ_LEN:], dtype=torch.float32).unsqueeze(0).unsqueeze(-1).to(DEVICE)
#                 y_pred = model(x_input).item()
#                 y_pred = max(0, y_pred)  # no negative counts
#                 pred_list.append(y_pred)
#                 series_input.append(test_series.iloc[i])  # teacher forcing

#         # Compute RMSE and MAPE
#         rmse = np.sqrt(mean_squared_error(test_series.values, pred_list))
#         mape = mean_absolute_percentage_error(test_series.values, pred_list)*100
#         print(f"[EVAL] Backtest RMSE for {zone}: {rmse:.2f}")
#         print(f"[EVAL] Backtest MAPE for {zone}: {mape:.2f}%")

#         # Forecast next FORECAST_H weeks
#         forecast_input = series[-SEQ_LEN:].tolist()
#         forecast_pred = []
#         with torch.no_grad():
#             for i in range(FORECAST_H):
#                 x_input = torch.tensor(forecast_input[-SEQ_LEN:], dtype=torch.float32).unsqueeze(0).unsqueeze(-1).to(DEVICE)
#                 y_pred = model(x_input).item()
#                 y_pred = max(0, y_pred)
#                 forecast_pred.append(y_pred)
#                 forecast_input.append(y_pred)

#         # Build output DataFrame
#         future_index = pd.date_range(series.index[-1] + pd.Timedelta(weeks=1),
#                                      series.index[-1] + pd.Timedelta(weeks=FORECAST_H),
#                                      freq='W-MON')
#         df_out = pd.DataFrame({
#             'datetime': series.index.tolist() + future_index.tolist(),
#             'actual': series.tolist() + [np.nan]*FORECAST_H,
#             'predicted_transformer': list(train_series.tolist()) + list(pred_list) + forecast_pred[-FORECAST_H:]
#         })

#         # Save CSV
#         safe_zone = str(zone).replace(" ", "_").replace("/", "_")
#         out_csv = os.path.join(OUTPUT_FOLDER, f"transformer_results_{safe_zone}.csv")
#         df_out.to_csv(out_csv, index=False)
#         print(f"[INFO] Saved predictions CSV: {out_csv}")

#         # Plot
#         plt.figure(figsize=(12,5))
#         plt.plot(df_out['datetime'], df_out['actual'], label='Actual', color='black')
#         plt.plot(df_out['datetime'], df_out['predicted_transformer'], label='Transformer Forecast', color='blue')
#         plt.axvline(series.index[-1], color='gray', linestyle='--', alpha=0.6, label='Forecast start')
#         plt.title(f"Weekly Calls - {zone}")
#         plt.xlabel("Week")
#         plt.ylabel("Call Count")
#         plt.legend()
#         plt.tight_layout()
#         plot_file = os.path.join(PLOTS_FOLDER, f"transformer_{safe_zone}.png")
#         plt.savefig(plot_file)
#         plt.close()
#         print(f"[INFO] Saved plot: {plot_file}")

#         summary.append({
#             'zone': zone,
#             'weeks': n,
#             'rmse': rmse,
#             'mape': mape,
#             'csv': out_csv,
#             'plot': plot_file
#         })

#     # Save summary
#     summary_df = pd.DataFrame(summary)
#     summary_df.to_csv(os.path.join(OUTPUT_FOLDER, "transformer_summary.csv"), index=False)
#     print("[INFO] All zones processed. Summary saved.")

# if __name__ == "__main__":
#     main()





# transformer_weekly_forecast.py
import os
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error

import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
from datetime import timedelta

warnings.filterwarnings("ignore")
torch.manual_seed(42)
np.random.seed(42)

# -------- CONFIG ----------
INPUT_FILE = "final-2-data_v6.xlsx"
DATE_COL = "CallDateTime"
ZONE_COL = "Zone"

OUTPUT_FOLDER = "transformer-model_results"
PLOTS_FOLDER = os.path.join(OUTPUT_FOLDER, "plots")
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
os.makedirs(PLOTS_FOLDER, exist_ok=True)

FORECAST_H = 12
TRAIN_TEST_SPLIT_RATIO = 0.8

SEQ_LEN = 20            # increased: how many past weeks to use
BATCH_SIZE = 16
EPOCHS = 120           # increased epochs
LR = 0.001

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# --------- HELPERS ----------
def aggregate_weekly(df, date_col=DATE_COL, zone_col=ZONE_COL):
    df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
    df = df.dropna(subset=[date_col])
    df['week_start'] = df[date_col].dt.to_period('W').apply(lambda r: r.start_time)
    weekly = df.groupby([zone_col, 'week_start']).size().reset_index(name='actual')
    return weekly

def ensure_continuous_weeks(df_zone):
    start = df_zone['week_start'].min()
    end = df_zone['week_start'].max()
    idx = pd.date_range(start, end, freq='W-MON')
    df_idx = pd.DataFrame({'week_start': idx})
    df_zone = df_idx.merge(df_zone, on='week_start', how='left').fillna(0)
    return df_zone

# --------- Dataset for Transformer ----------
class TimeSeriesDataset(Dataset):
    def __init__(self, series, seq_len=SEQ_LEN):
        # series: pandas Series or 1D numpy array (already normalized)
        self.series = np.asarray(series, dtype=np.float32)
        self.seq_len = seq_len

    def __len__(self):
        return max(0, len(self.series) - self.seq_len)

    def __getitem__(self, idx):
        x = self.series[idx:idx + self.seq_len]
        y = self.series[idx + self.seq_len]
        # shapes: x -> (seq_len,), y -> ()
        return torch.tensor(x).unsqueeze(-1), torch.tensor(y).unsqueeze(-1)

# --------- Transformer Model ----------
class TransformerModel(nn.Module):
    def __init__(self, input_size=1, d_model=128, nhead=8, num_layers=4, dropout=0.1):
        super().__init__()
        self.input_proj = nn.Linear(input_size, d_model)
        encoder_layer = nn.TransformerEncoderLayer(d_model=d_model, nhead=nhead, dropout=dropout)
        self.transformer = nn.TransformerEncoder(encoder_layer, num_layers=num_layers)
        self.decoder = nn.Linear(d_model, 1)

    def forward(self, x):
        # x: (batch, seq_len, 1)
        x = self.input_proj(x)            # (batch, seq_len, d_model)
        x = x.permute(1, 0, 2)            # (seq_len, batch, d_model)
        out = self.transformer(x)         # (seq_len, batch, d_model)
        out = out[-1, :, :]               # take last time step -> (batch, d_model)
        out = self.decoder(out)           # (batch, 1)
        return out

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
        df_zone = weekly[weekly[ZONE_COL] == zone][['week_start', 'actual']].copy()
        df_zone = ensure_continuous_weeks(df_zone)
        df_zone = df_zone.sort_values('week_start').reset_index(drop=True)
        df_zone.index = pd.to_datetime(df_zone['week_start'])

        series = df_zone['actual'].astype(np.float32)
        n = len(series)
        if n < SEQ_LEN + 2:
            print(f"[WARN] Not enough weeks ({n}) for zone {zone}, skipping.")
            continue

        # Train/test split (by index)
        split_point = int(n * TRAIN_TEST_SPLIT_RATIO)
        train_series = series.iloc[:split_point].copy()
        test_series = series.iloc[split_point:].copy()

        # Normalize using TRAIN mean/std only (no leakage)
        mean = train_series.mean()
        std = train_series.std() if train_series.std() > 0 else 1.0
        series_norm = (series - mean) / std
        train_norm = series_norm.iloc[:split_point]
        test_norm = series_norm.iloc[split_point:]

        # DataLoader
        train_dataset = TimeSeriesDataset(train_norm.values, SEQ_LEN)
        train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True, drop_last=False)

        # Model, criterion, optimizer
        model = TransformerModel().to(DEVICE)
        criterion = nn.MSELoss()
        optimizer = torch.optim.Adam(model.parameters(), lr=LR)

        # Training loop
        print("[INFO] Training model...")
        model.train()
        for epoch in range(EPOCHS):
            epoch_loss = 0.0
            count = 0
            for x_batch, y_batch in train_loader:
                x_batch = x_batch.to(DEVICE)      # (batch, seq_len, 1)
                y_batch = y_batch.to(DEVICE)      # (batch, 1)
                optimizer.zero_grad()
                y_pred = model(x_batch)
                loss = criterion(y_pred, y_batch)
                loss.backward()
                optimizer.step()
                epoch_loss += loss.item()
                count += 1
            if (epoch + 1) % 10 == 0 or epoch == 0:
                avg_loss = epoch_loss / max(1, count)
                print(f"Epoch {epoch+1}/{EPOCHS} - Loss: {avg_loss:.6f}")

        # ---------- Backtest (no teacher forcing) ----------
        model.eval()
        pred_list_norm = []
        # start from last SEQ_LEN values of TRAIN (normalized)
        series_input = train_norm.iloc[-SEQ_LEN:].tolist()

        with torch.no_grad():
            for i in range(len(test_norm)):
                x_input = torch.tensor(series_input[-SEQ_LEN:], dtype=torch.float32).unsqueeze(0).unsqueeze(-1).to(DEVICE)
                y_pred_norm = model(x_input).cpu().numpy().ravel()[0]
                pred_list_norm.append(float(y_pred_norm))
                # append model prediction (no teacher forcing)
                series_input.append(float(y_pred_norm))

        # Denormalize predictions for metric computation
        pred_list = np.array(pred_list_norm) * std + mean
        rmse = np.sqrt(mean_squared_error(test_series.values, pred_list))
        mape = mean_absolute_percentage_error(test_series.values, pred_list) * 100
        print(f"[EVAL] Backtest RMSE for {zone}: {rmse:.2f}")
        print(f"[EVAL] Backtest MAPE for {zone}: {mape:.2f}%")

        # ---------- Future forecast ----------
        # prepare input using last SEQ_LEN points from the full series normalized
        full_norm = series_norm
        forecast_input = full_norm.iloc[-SEQ_LEN:].tolist()
        forecast_norm = []
        with torch.no_grad():
            for i in range(FORECAST_H):
                x_input = torch.tensor(forecast_input[-SEQ_LEN:], dtype=torch.float32).unsqueeze(0).unsqueeze(-1).to(DEVICE)
                y_pred_norm = model(x_input).cpu().numpy().ravel()[0]
                forecast_norm.append(float(y_pred_norm))
                forecast_input.append(float(y_pred_norm))

        forecast_pred = np.array(forecast_norm) * std + mean

        # ---------- Build output DataFrame ----------
        # For plotting alignment, we'll create predicted column that is NaN for training,
        # contains backtest preds for test period and forecast preds for future weeks.
        dt_index = list(series.index)  # historical week_start datetimes
        future_index = pd.date_range(series.index[-1] + pd.Timedelta(weeks=1),
                                     series.index[-1] + pd.Timedelta(weeks=FORECAST_H),
                                     freq='W-MON').tolist()
        all_index = dt_index + future_index

        preds_full = [np.nan] * split_point  # training period: NaN (or could fill in-sample preds)
        preds_full += list(pred_list)        # test period predictions (denormalized)
        preds_full += list(forecast_pred)    # future predictions

        actual_full = list(series.values) + [np.nan] * FORECAST_H

        df_out = pd.DataFrame({
            'datetime': all_index,
            'actual': actual_full,
            'predicted_transformer': preds_full
        })

        # Save CSV
        safe_zone = str(zone).replace(" ", "_").replace("/", "_")
        out_csv = os.path.join(OUTPUT_FOLDER, f"transformer_results_{safe_zone}.csv")
        df_out.to_csv(out_csv, index=False)
        print(f"[INFO] Saved predictions CSV: {out_csv}")

        # Plot
        plt.figure(figsize=(12, 5))
        plt.plot(df_out['datetime'], df_out['actual'], label='Actual', color='black', linewidth=1)
        plt.plot(df_out['datetime'], df_out['predicted_transformer'], label='Transformer Forecast', color='blue', linewidth=1)
        # vline to indicate forecast start (last actual week)
        plt.axvline(series.index[split_point - 1], color='gray', linestyle='--', alpha=0.6, label='Forecast start')
        plt.title(f"Weekly Calls - {zone}")
        plt.xlabel("Week")
        plt.ylabel("Call Count")
        plt.legend()
        plt.tight_layout()
        plot_file = os.path.join(PLOTS_FOLDER, f"transformer_{safe_zone}.png")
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

    # Save summary
    summary_df = pd.DataFrame(summary)
    summary_df.to_csv(os.path.join(OUTPUT_FOLDER, "transformer_summary.csv"), index=False)
    print("[INFO] All zones processed. Summary saved.")

if __name__ == "__main__":
    main()
