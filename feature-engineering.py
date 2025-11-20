# import pandas as pd
# import numpy as np
# import os

# # -----------------------------------------
# # Load Excel dataset
# # -----------------------------------------
# df = pd.read_excel("final-2-data_v6.xlsx")
# df.columns = df.columns.str.strip()
# # -----------------------------
# # FEATURE ENGINEERING
# # -----------------------------

# # --- DATE BASED FEATURES ---
# df["date"] = df["CallDateTime"].dt.date
# df["year"] = df["CallDateTime"].dt.year
# df["month"] = df["CallDateTime"].dt.month
# df["day"] = df["CallDateTime"].dt.day
# df["day_of_week"] = df["CallDateTime"].dt.dayofweek  # Monday = 0
# df["is_weekend"] = df["day_of_week"].isin([5, 6]).astype(int)
# df["hour"] = df["CallDateTime"].dt.hour







# # --- Create folder if it does NOT exist ---
# output_folder = "features"
# os.makedirs(output_folder, exist_ok=True)

# # --- Save file inside this folder ---
# output_path = os.path.join(output_folder, "cleaned-File_features.csv")
# df.to_csv(output_path, index=False)

# print("Feature Engineering Done! File saved to:", output_path)

































































# # -------------------------------------------
# # --- TIME DIFFERENCE FEATURES ---
# # -------------------------------------------

# # Time from Dispatch → Attendant Arrival
# df["attendant_response_minutes"] = (
#     df["ResponseTimeAtttendant"] - df["AmbulanceDispatchTime"]
# ).dt.total_seconds() / 60

# # Time from Dispatch → Patient Reached
# df["patient_response_minutes"] = (
#     df["ResponseTimePatient"] - df["AmbulanceDispatchTime"]
# ).dt.total_seconds() / 60

# # Time from Dispatch → Hospital Reached
# df["hospital_response_minutes"] = (
#     df["HospitalReachedTime"] - df["AmbulanceDispatchTime"]
# ).dt.total_seconds() / 60

# # Replace negative values (in case of timestamp issues)
# df["attendant_response_minutes"] = df["attendant_response_minutes"].clip(lower=0)
# df["patient_response_minutes"] = df["patient_response_minutes"].clip(lower=0)
# df["hospital_response_minutes"] = df["hospital_response_minutes"].clip(lower=0)

# # -------------------------------------------
# # --- DELAY FLAG ---
# # -------------------------------------------

# # Mark a case delayed if patient response > 8 minutes
# df["delay_flag"] = df["patient_response_minutes"].apply(lambda x: 1 if x > 8 else 0)

# # -------------------------------------------
# # --- BUSY HOUR FLAG ---
# # -------------------------------------------

# df["busy_hour_flag"] = df["hour"].isin([8, 9, 17, 18, 19]).astype(int)

# # -------------------------------------------
# # --- HISTORICAL ROLLING FEATURES ---
# # -------------------------------------------

# # Sort by call time
# df = df.sort_values("CallDateTime")

# # Create a simple numeric index to count calls
# df["CallCount"] = 1

# # Rolling calls by Zone
# df["rolling_calls_3hr"] = (
#     df.groupby("Zone")["CallCount"]
#       .transform(lambda x: x.rolling(3, min_periods=1).sum())
# )

# df["rolling_calls_24hr"] = (
#     df.groupby("Zone")["CallCount"]
#       .transform(lambda x: x.rolling(24, min_periods=1).sum())
# )

# print("Feature Engineering Done!")






# import pandas as pd
# import numpy as np
# import os

# # -----------------------------------------
# # Load Excel dataset
# # -----------------------------------------
# df = pd.read_excel("final-2-data_v6.xlsx")
# df.columns = df.columns.str.strip()

# # -----------------------------
# # FEATURE ENGINEERING
# # -----------------------------

# # --- DATE BASED FEATURES ---
# df["date"] = df["CallDateTime"].dt.date
# df["year"] = df["CallDateTime"].dt.year
# df["month"] = df["CallDateTime"].dt.month
# df["day"] = df["CallDateTime"].dt.day
# df["day_of_week"] = df["CallDateTime"].dt.dayofweek  # Monday = 0
# df["is_weekend"] = df["day_of_week"].isin([5, 6]).astype(int)
# df["hour"] = df["CallDateTime"].dt.hour

# # -------------------------------------------
# # --- TIME DIFFERENCE FEATURES ---
# # -------------------------------------------

# # Time from Dispatch → Attendant Arrival
# df["attendant_response_minutes"] = (
#     df["ResponseTimeAtttendant"] - df["AmbulanceDispatchTime"]
# ).dt.total_seconds() / 60

# # Time from Dispatch → Patient Reached
# df["patient_response_minutes"] = (
#     df["ResponseTimePatient"] - df["AmbulanceDispatchTime"]
# ).dt.total_seconds() / 60

# # Time from Dispatch → Hospital Reached
# df["hospital_response_minutes"] = (
#     df["HospitalReachedTime"] - df["AmbulanceDispatchTime"]
# ).dt.total_seconds() / 60

# # Replace negative values (in case of timestamp issues)
# df["attendant_response_minutes"] = df["attendant_response_minutes"].clip(lower=0)
# df["patient_response_minutes"] = df["patient_response_minutes"].clip(lower=0)
# df["hospital_response_minutes"] = df["hospital_response_minutes"].clip(lower=0)

# # -------------------------------------------
# # --- DELAY FLAG ---
# # -------------------------------------------

# # Mark a case delayed if patient response > 8 minutes
# df["delay_flag"] = df["patient_response_minutes"].apply(lambda x: 1 if x > 8 else 0)

# # -------------------------------------------
# # --- BUSY HOUR FLAG ---
# # -------------------------------------------

# df["busy_hour_flag"] = df["hour"].isin([8, 9, 17, 18, 19]).astype(int)

# # -------------------------------------------
# # --- HISTORICAL ROLLING FEATURES ---
# # -------------------------------------------

# # Sort by call time
# df = df.sort_values("CallDateTime")

# # Create a simple numeric index to count calls
# df["CallCount"] = 1

# # Rolling calls by Zone
# df["rolling_calls_3hr"] = (
#     df.groupby("Zone")["CallCount"]
#       .transform(lambda x: x.rolling(3, min_periods=1).sum())
# )

# df["rolling_calls_24hr"] = (
#     df.groupby("Zone")["CallCount"]
#       .transform(lambda x: x.rolling(24, min_periods=1).sum())
# )

# # -------------------------------------------
# # --- SAVE FEATURE FILE ---
# # -------------------------------------------

# # Create folder if it does NOT exist
# output_folder = "features"
# os.makedirs(output_folder, exist_ok=True)

# # Save file inside this folder with datetime format preserved
# output_path = os.path.join(output_folder, "cleaned_features.csv")
# df.to_csv(output_path, index=False, date_format="%Y-%m-%d %H:%M:%S")

# print("Feature Engineering Done! File saved to:", output_path)














import pandas as pd
import numpy as np

# Load your original ambulance dataset
df = pd.read_excel("final-2-data_v6.xlsx")

# Convert datetime
df["CallDateTime"] = pd.to_datetime(df["CallDateTime"])
df["AssignCWODate"] = pd.to_datetime(df["AssignCWODate"], errors="coerce")
df["AmbulanceDispatchTime"] = pd.to_datetime(df["AmbulanceDispatchTime"], errors="coerce")
df["ResponseTimeAtttendant"] = pd.to_datetime(df["ResponseTimeAtttendant"], errors="coerce")
df["ResponseTimePatient"] = pd.to_datetime(df["ResponseTimePatient"], errors="coerce")
df["HospitalReachedTime"] = pd.to_datetime(df["HospitalReachedTime"], errors="coerce")

# ------------------------------------------
# 1. Basic Time Features
# ------------------------------------------
df["date"] = df["CallDateTime"].dt.date
df["year"] = df["CallDateTime"].dt.year
df["month"] = df["CallDateTime"].dt.month
df["day"] = df["CallDateTime"].dt.day
df["day_of_week"] = df["CallDateTime"].dt.weekday   # 0 = Monday, 6 = Sunday
df["is_weekend"] = df["day_of_week"].isin([5, 6]).astype(int)
df["hour"] = df["CallDateTime"].dt.hour

# ------------------------------------------
# 2. Response Time Features (minutes)
# ------------------------------------------
df["attendant_response_minutes"] = (
    (df["ResponseTimeAtttendant"] - df["AmbulanceDispatchTime"])
    .dt.total_seconds() / 60
).fillna(0).clip(lower=0)

df["patient_response_minutes"] = (
    (df["ResponseTimePatient"] - df["ResponseTimeAtttendant"])
    .dt.total_seconds() / 60
).fillna(0).clip(lower=0)

df["hospital_response_minutes"] = (
    (df["HospitalReachedTime"] - df["ResponseTimePatient"])
    .dt.total_seconds() / 60
).fillna(0).clip(lower=0)

# ------------------------------------------
# 3. Delay Flag
# ------------------------------------------
df["delay_flag"] = (df["hospital_response_minutes"] > 15).astype(int)

# ------------------------------------------
# 4. Busy Hour
# ------------------------------------------
df["busy_hour_flag"] = df["hour"].isin([11,12,13,18,19,20]).astype(int)

# ------------------------------------------
# 5. Call Count (each row = 1 call)
# ------------------------------------------
df["CallCount"] = 1

# ------------------------------------------
# 6. Rolling Features (sorted by time)
# ------------------------------------------
df = df.sort_values("CallDateTime")

df["rolling_calls_3hr"] = (
    df.set_index("CallDateTime")["CallCount"]
      .rolling("3H").sum()
      .reset_index(drop=True)
)

df["rolling_calls_24hr"] = (
    df.set_index("CallDateTime")["CallCount"]
      .rolling("24H").sum()
      .reset_index(drop=True)
)

# Save result
df.to_excel("final_with_features.xlsx", index=False)
print("Feature engineering completed. File saved: final_with_features.xlsx")
