import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Load dataset
# -----------------------------
df = pd.read_excel("final-2-data_v6.xlsx")
df.columns = df.columns.str.strip()

# -----------------------------
# Create folder for EDA results
# -----------------------------
eda_folder = "EDA_Results"
os.makedirs(eda_folder, exist_ok=True)

# -----------------------------
# 1. Basic Info
# -----------------------------
# Save general info
with open(os.path.join(eda_folder, "data_info.txt"), "w") as f:
    df.info(buf=f)
    f.write("\n\n")
    f.write("Missing values per column:\n")
    f.write(str(df.isnull().sum()))

# -----------------------------
# 2. Descriptive Statistics
# -----------------------------
desc = df.describe(include="all")
desc.to_csv(os.path.join(eda_folder, "descriptive_statistics.csv"))

# -----------------------------
# 3. Numeric Column Analysis
# -----------------------------
numeric_cols = df.select_dtypes(include=[np.number]).columns
if len(numeric_cols) > 0:
    # Histograms
    for col in numeric_cols:
        plt.figure(figsize=(6,4))
        df[col].hist(bins=30)
        plt.title(f"Histogram of {col}")
        plt.xlabel(col)
        plt.ylabel("Frequency")
        plt.tight_layout()
        plt.savefig(os.path.join(eda_folder, f"{col}_histogram.png"))
        plt.close()
    
    # Correlation Heatmap
    plt.figure(figsize=(12, 8))
    sns.heatmap(df[numeric_cols].corr(), annot=True, fmt=".2f", cmap="coolwarm")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(os.path.join(eda_folder, "correlation_heatmap.png"))
    plt.close()
else:
    print("No numeric columns found, skipping numeric plots and heatmap.")

# -----------------------------
# 4. Categorical Column Analysis
# -----------------------------
categorical_cols = df.select_dtypes(include=["object"]).columns
for col in categorical_cols:
    plt.figure(figsize=(8,4))
    df[col].value_counts().plot(kind="bar")
    plt.title(f"Value counts of {col}")
    plt.xlabel(col)
    plt.ylabel("Count")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(os.path.join(eda_folder, f"{col}_value_counts.png"))
    plt.close()

# -----------------------------
# 5. Missing Values
# -----------------------------
missing_df = df.isnull().sum().reset_index()
missing_df.columns = ["Column", "MissingCount"]
missing_df.to_csv(os.path.join(eda_folder, "missing_values.csv"), index=False)

print(f"EDA Completed! All results saved in folder: {eda_folder}")
