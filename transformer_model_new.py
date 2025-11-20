# ===============================
# Transformer Weekly Ambulance Demand Forecast
# ===============================

import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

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

# -------------------------------
# 2. Scale data
# -------------------------------
scaler = MinMaxScaler()
scaled_data = scaler.fit_transform(weekly_pivot.values)

# -------------------------------
# 3. Create sequences for Transformer
# -------------------------------
SEQ_LENGTH = 4  # Input history
PRED_LENGTH = 1  # Predict 1 week ahead

def create_sequences(data, seq_length, pred_length):
    X, y = [], []
    for i in range(len(data) - seq_length - pred_length + 1):
        X.append(data[i:i+seq_length])
        y.append(data[i+seq_length:i+seq_length+pred_length])
    return np.array(X), np.array(y)

X, y = create_sequences(scaled_data, SEQ_LENGTH, PRED_LENGTH)

# Convert to PyTorch tensors
X_tensor = torch.tensor(X, dtype=torch.float32)
y_tensor = torch.tensor(y, dtype=torch.float32).squeeze(1)  # remove extra dim

# Train/test split
split = int(0.8 * len(X_tensor))
X_train, X_test = X_tensor[:split], X_tensor[split:]
y_train, y_test = y_tensor[:split], y_tensor[split:]

train_dataset = TensorDataset(X_train, y_train)
test_dataset = TensorDataset(X_test, y_test)

train_loader = DataLoader(train_dataset, batch_size=8, shuffle=True)
test_loader = DataLoader(test_dataset, batch_size=8, shuffle=False)

# -------------------------------
# 4. Transformer Model
# -------------------------------
class TransformerModel(nn.Module):
    def __init__(self, num_zones, seq_length, d_model=64, nhead=4, num_layers=2, dim_feedforward=128, dropout=0.1):
        super().__init__()
        self.input_linear = nn.Linear(num_zones, d_model)
        encoder_layer = nn.TransformerEncoderLayer(d_model=d_model, nhead=nhead, dim_feedforward=dim_feedforward, dropout=dropout)
        self.transformer = nn.TransformerEncoder(encoder_layer, num_layers=num_layers)
        self.output_linear = nn.Linear(d_model, num_zones)

    def forward(self, x):
        # x shape: (batch, seq, zones)
        x = self.input_linear(x)  # (batch, seq, d_model)
        x = x.permute(1,0,2)      # Transformer expects (seq, batch, feature)
        x = self.transformer(x)
        x = x[-1,:,:]             # take last output
        x = self.output_linear(x)
        return x

num_zones = X_train.shape[2]
model = TransformerModel(num_zones=num_zones, seq_length=SEQ_LENGTH)
criterion = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

# -------------------------------
# 5. Train Transformer
# -------------------------------
EPOCHS = 100
for epoch in range(EPOCHS):
    model.train()
    for xb, yb in train_loader:
        optimizer.zero_grad()
        out = model(xb)
        loss = criterion(out, yb)
        loss.backward()
        optimizer.step()
    if (epoch+1) % 10 == 0:
        print(f"Epoch {epoch+1}/{EPOCHS}, Loss: {loss.item():.6f}")

# -------------------------------
# 6. Predict
# -------------------------------
model.eval()
preds = []
with torch.no_grad():
    for xb, _ in test_loader:
        out = model(xb)
        preds.append(out.numpy())
preds = np.vstack(preds)

# Inverse scale
y_test_inv = scaler.inverse_transform(y_test.numpy())
preds_inv = scaler.inverse_transform(preds)

# -------------------------------
# 7. Evaluate Accuracy
# -------------------------------
print("\nTransformer Accuracy per zone:")
for i, zone in enumerate(zones):
    rmse = np.sqrt(mean_squared_error(y_test_inv[:,i], preds_inv[:,i]))
    mape = mean_absolute_percentage_error(y_test_inv[:,i], preds_inv[:,i]) * 100
    print(f"{zone}: RMSE = {rmse:.2f}, MAPE = {mape:.2f}%")

# -------------------------------
# 8. Plot predictions
# -------------------------------
os.makedirs("plots", exist_ok=True)
for i, zone in enumerate(zones):
    plt.figure(figsize=(10,4))
    plt.plot(y_test_inv[:,i], label='Actual')
    plt.plot(preds_inv[:,i], label='Predicted')
    plt.title(f'Transformer Weekly Forecast - {zone}')
    plt.xlabel('Weeks')
    plt.ylabel('Ambulance Calls')
    plt.legend()
    plt.savefig(f"plots/Transformer_{zone}.png")
    plt.close()

print("\nAll Transformer plots saved in 'plots' folder.")
