import pandas as pd
import numpy as np

# Load Excel file
df = pd.read_excel("final-2-data_v6.xlsx")

# -----------------------------------------
# 1. BASIC CLEANING
# -----------------------------------------

# Strip extra spaces from column names
df.columns = df.columns.str.strip()

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows where CallDateTime (main timestamp) is missing
df = df.dropna(subset=["CallDateTime"])

# Convert date/time columns to datetime
datetime_cols = [
    "CallDateTime", 
    "AssignCWODate", 
    "AmbulanceDispatchTime", 
    "ResponseTimeAtttendant",
    "ResponseTimePatient",
    "HospitalReachedTime"
]

for col in datetime_cols:
    df[col] = pd.to_datetime(df[col], errors='coerce')

# Drop rows where CallDateTime could not convert
df = df.dropna(subset=["CallDateTime"])

# -----------------------------------------
# 2. HANDLE NUMERIC MISSING
# -----------------------------------------

numeric_cols = df.select_dtypes(include=['int64','float64']).columns

for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())

# -----------------------------------------
# 3. HANDLE CATEGORICAL MISSING
# -----------------------------------------

categorical_cols = df.select_dtypes(include=['object']).columns

for col in categorical_cols:
    df[col] = df[col].fillna("Unknown")

print("Cleaning Successful!")
print(df.head())
