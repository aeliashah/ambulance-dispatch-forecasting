# # # src/data_cleaning.py

# # import pandas as pd
# # import numpy as np

# # def clean_emergency_data(file_path, save_path="EC_Data_Sample.xlsx"):
# #     """
# #     Cleans and preprocesses ambulance/emergency dataset
# #     according to FYP requirements (descriptive + predictive analytics).
# #     """

# #     # ===============================
# #     # 1. Load Dataset
# #     # ===============================
# #     df = pd.read_excel(file_path, sheet_name="Sheet1")

# #     print("✅ Data loaded successfully")
# #     print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# #     # ===============================
# #     # 2. Drop useless columns (too many nulls)
# #     # ===============================
# #     drop_cols = ['CPR', 'FirstAid', 'EmdPROQA']
# #     df.drop(columns=drop_cols, inplace=True, errors='ignore')

# #     # ===============================
# #     # 3. Handle Missing Values
# #     # ===============================
# #     df['Chiefcomplaint'].fillna("Unknown", inplace=True)
# #     df['Priority'].fillna("Unknown", inplace=True)
# #     df['Delayed_Reason'].fillna("Not Delayed", inplace=True)
# #     df['Patient_State'].fillna("Unknown", inplace=True)
# #     df['Shifted_To'].fillna("Unknown", inplace=True)
# #     df['HospitalName'].fillna("Unknown", inplace=True)

# #     # ===============================
# #     # 4. Fix Data Types
# #     # ===============================
# #     # Ensure date/time columns are datetime
# #     datetime_cols = [
# #         'CallDateTime', 'AssignCWODate', 'AmbulanceDispatchTime',
# #         'ResponseTimeAtttendant', 'HospitalReachedTime'
# #     ]
# #     for col in datetime_cols:
# #         df[col] = pd.to_datetime(df[col], errors='coerce')

# #     # Convert text duration ("0 Hour(s) 5 Minute(s)") → total minutes
# #     def convert_to_minutes(text):
# #         if pd.isna(text):
# #             return np.nan
# #         try:
# #             hrs = int(text.split("Hour(s)")[0].strip())
# #             mins = int(text.split("Hour(s)")[1].split("Minute")[0].strip())
# #             return hrs * 60 + mins
# #         except:
# #             return np.nan

# #     if 'ResponseTimePatient' in df.columns:
# #         df['ResponseTimePatient_Minutes'] = df['ResponseTimePatient'].apply(convert_to_minutes)
# #         df.drop(columns=['ResponseTimePatient'], inplace=True)

# #     # ===============================
# #     # 5. Derive Time Features
# #     # ===============================
# #     df['Date'] = df['CallDateTime'].dt.date
# #     df['Hour'] = df['CallDateTime'].dt.hour
# #     df['DayOfWeek'] = df['CallDateTime'].dt.day_name()
# #     df['Month'] = df['CallDateTime'].dt.month_name()

# #     # Define shifts based on hour of day
# #     def get_shift(hour):
# #         if 6 <= hour < 14:
# #             return "Morning"
# #         elif 14 <= hour < 22:
# #             return "Evening"
# #         else:
# #             return "Night"

# #     df['Shift'] = df['Hour'].apply(get_shift)

# #     # ===============================
# #     # 6. Calculate Delay Durations (in minutes)
# #     # ===============================
# #     def calc_minutes_diff(end, start):
# #         if pd.isna(end) or pd.isna(start):
# #             return np.nan
# #         diff = (end - start).total_seconds() / 60
# #         return diff if diff >= 0 else np.nan  # avoid negatives

# #     df['Dispatch_Delay_Min'] = df.apply(
# #         lambda x: calc_minutes_diff(x['AmbulanceDispatchTime'], x['AssignCWODate']), axis=1)

# #     df['Response_Delay_Min'] = df.apply(
# #         lambda x: calc_minutes_diff(x['ResponseTimeAtttendant'], x['AmbulanceDispatchTime']), axis=1)

# #     df['Hospital_Delay_Min'] = df.apply(
# #         lambda x: calc_minutes_diff(x['HospitalReachedTime'], x['ResponseTimeAtttendant']), axis=1)

# #     df['Total_Delay_Min'] = df[['Dispatch_Delay_Min', 'Response_Delay_Min', 'Hospital_Delay_Min']].sum(axis=1, skipna=True)

# #     # ===============================
# #     # 7. Standardize Categorical Columns
# #     # ===============================
# #     text_cols = ['Zone', 'District', 'Region', 'Chiefcomplaint', 'Priority',
# #                  'CallerType', 'AmbulanceTypeId', 'HospitalName']
# #     for col in text_cols:
# #         if col in df.columns:
# #             df[col] = df[col].astype(str).str.strip().str.lower()

# #     # ===============================
# #     # 8. Create Refused/Completed Flags
# #     # ===============================
# #     df['Refused_Service'] = df['Patient_State'].str.contains("refused", case=False, na=False).astype(int)
# #     df['Completed_Service'] = ((df['Shifted_To'] != "Unknown") &
# #                                (df['Patient_State'].str.contains("refused", case=False, na=False) == False)).astype(int)

# #     # ===============================
# #     # 9. Handle Outliers (logical check)
# #     # ===============================
# #     df = df[(df['Total_Delay_Min'] >= 0) & (df['Total_Delay_Min'] <= 300)]  # keep within 5 hours

# #     # ===============================
# #     # 10. Save Cleaned Data
# #     # ===============================
# #     import os
# #     os.makedirs(os.path.dirname(save_path), exist_ok=True)
# #     df.to_csv(save_path, index=False)

# #     print(f"✅ Cleaning complete. Saved cleaned file to: {save_path}")
# #     print(f"Final shape: {df.shape}")
# #     return df


# # if __name__ == "__main__":
# #     # Example usage
# #     cleaned_df = clean_emergency_data("EC_Data_Sample.xlsx")
# #     print(cleaned_df.head())



# # # src/data_cleaning.py
# # import pandas as pd
# # import numpy as np
# # import os

# # def clean_emergency_data(file_path):
# #     # -------------------------------
# #     # 0️⃣ Load the dataset
# #     # -------------------------------
# #     df = pd.read_excel(file_path)
# #     print("✅ Data loaded successfully")
# #     print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# #     # -------------------------------
# #     # 1️⃣ Handle missing values in key text columns
# #     # -------------------------------
# #     df['Chiefcomplaint'] = df['Chiefcomplaint'].fillna("Unknown")
# #     df['Priority'] = df['Priority'].fillna("Unknown")
# #     df['Delayed_Reason'] = df['Delayed_Reason'].fillna("Not Delayed")
# #     df['Patient_State'] = df['Patient_State'].fillna("Unknown")
# #     df['Shifted_To'] = df['Shifted_To'].fillna("Unknown")
# #     df['HospitalName'] = df['HospitalName'].fillna("Unknown")

# #     # -------------------------------
# #     # 2️⃣ Convert time columns to datetime
# #     # -------------------------------
# #     time_columns = [
# #         'CallReceivedTime', 'AmbulanceDispatchTime',
# #         'AmbulanceArrivalTime', 'HospitalArrivalTime'
# #     ]
# #     for col in time_columns:
# #         if col in df.columns:
# #             df[col] = pd.to_datetime(df[col], errors='coerce')

# #     # -------------------------------
# #     # 3️⃣ Create delay columns (in minutes)
# #     # -------------------------------
# #     if all(x in df.columns for x in ['CallReceivedTime', 'AmbulanceDispatchTime']):
# #         df['DispatchDelay'] = (df['AmbulanceDispatchTime'] - df['CallReceivedTime']).dt.total_seconds() / 60

# #     if all(x in df.columns for x in ['AmbulanceDispatchTime', 'AmbulanceArrivalTime']):
# #         df['TravelDelay'] = (df['AmbulanceArrivalTime'] - df['AmbulanceDispatchTime']).dt.total_seconds() / 60

# #     if all(x in df.columns for x in ['AmbulanceArrivalTime', 'HospitalArrivalTime']):
# #         df['HospitalDelay'] = (df['HospitalArrivalTime'] - df['AmbulanceArrivalTime']).dt.total_seconds() / 60

# #     # -------------------------------
# #     # 4️⃣ Remove unrealistic or negative delay values
# #     # -------------------------------
# #     for delay_col in ['DispatchDelay', 'TravelDelay', 'HospitalDelay']:
# #         if delay_col in df.columns:
# #             df.loc[df[delay_col] < 0, delay_col] = np.nan
# #             df.loc[df[delay_col] > 300, delay_col] = np.nan  # >5 hours = outlier

# #     # -------------------------------
# #     # 5️⃣ Derive additional features
# #     # -------------------------------
# #     if 'CallReceivedTime' in df.columns:
# #         df['DayOfWeek'] = df['CallReceivedTime'].dt.day_name()
# #         df['HourOfDay'] = df['CallReceivedTime'].dt.hour
# #         df['Month'] = df['CallReceivedTime'].dt.month

# #     # Shift feature (Morning/Evening/Night)
# #     def get_shift(hour):
# #         if pd.isna(hour):
# #             return 'Unknown'
# #         if 6 <= hour < 14:
# #             return 'Morning'
# #         elif 14 <= hour < 22:
# #             return 'Evening'
# #         else:
# #             return 'Night'

# #     if 'HourOfDay' in df.columns:
# #         df['Shift'] = df['HourOfDay'].apply(get_shift)

# #     # -------------------------------
# #     # 6️⃣ Clean and standardize text columns
# #     # -------------------------------
# #     for col in ['Zone', 'District', 'Chiefcomplaint', 'Delayed_Reason', 'HospitalName']:
# #         if col in df.columns:
# #             df[col] = df[col].astype(str).str.strip().str.title()

# #     # -------------------------------
# #     # 7️⃣ Remove duplicates
# #     # -------------------------------
# #     df = df.drop_duplicates()

# #     # -------------------------------
# #     # 8️⃣ Drop rows with all timestamps missing
# #     # -------------------------------
# #     if all(col in df.columns for col in time_columns):
# #         df = df.dropna(subset=['CallReceivedTime', 'AmbulanceDispatchTime'], how='all')

# #     # -------------------------------
# #     # 9️⃣ Save cleaned dataset
# #     # -------------------------------
# #     save_path = "cleaned_data.xlsx"
# #     df.to_excel(save_path, index=False)
# #     print(f"✅ Cleaned file saved as: {save_path}")

# #     # -------------------------------
# #     # 🔟 Summary
# #     # -------------------------------
# #     print("\n📊 Cleaning Summary:")
# #     print(f"• Final rows: {df.shape[0]}")
# #     print(f"• Final columns: {df.shape[1]}")
# #     print(f"• Null values remaining: {df.isnull().sum().sum()}")
# #     print(f"• Delay columns created: {[col for col in df.columns if 'Delay' in col]}")
# #     print("• Features added: DayOfWeek, HourOfDay, Month, Shift")
# #     print("\n🎉 Data cleaning complete and ready for analysis!")

# #     return df


# # # ---------------------------------
# # # Run the function directly
# # # ---------------------------------
# # if __name__ == "__main__":
# #     clean_emergency_data("../EC_Data_Sample.xlsx")



# # src/data_cleaning.py
# import pandas as pd
# import numpy as np
# import os

# def clean_emergency_data(file_path):
#     # -------------------------------
#     # 0️⃣ Load the dataset
#     # -------------------------------
#     df = pd.read_excel(file_path)
#     print("✅ Data loaded successfully")
#     print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

#     # -------------------------------
#     # 1️⃣ Handle missing values in key text columns
#     # -------------------------------
#     df['Chiefcomplaint'] = df['Chiefcomplaint'].fillna("Unknown")
#     df['Priority'] = df['Priority'].fillna("Unknown")
#     df['Delayed_Reason'] = df['Delayed_Reason'].fillna("Not Delayed")
#     df['Patient_State'] = df['Patient_State'].fillna("Unknown")
#     df['Shifted_To'] = df['Shifted_To'].fillna("Unknown")
#     df['HospitalName'] = df['HospitalName'].fillna("Unknown")

#     # -------------------------------
#     # 🧩 Drop irrelevant or mostly empty columns
#     # -------------------------------
#     irrelevant_cols = ['FirstAid', 'CPR']
#     for col in irrelevant_cols:
#         if col in df.columns:
#             missing_ratio = df[col].isna().mean()
#             if missing_ratio > 0.9:  # Drop if >90% empty
#                 df = df.drop(columns=[col])
#                 print(f"🗑️ Dropped column: {col} (missing {missing_ratio:.1%})")
#             else:
#                 print(f"⚠️ Kept column: {col} (missing {missing_ratio:.1%}) — may be useful later")

#     # -------------------------------
#     # 2️⃣ Convert time columns to datetime
#     # -------------------------------
#     time_columns = [
#         'CallReceivedTime', 'AmbulanceDispatchTime',
#         'AmbulanceArrivalTime', 'HospitalArrivalTime'
#     ]
#     for col in time_columns:
#         if col in df.columns:
#             df[col] = pd.to_datetime(df[col], errors='coerce')

#     # -------------------------------
#     # 3️⃣ Create delay columns (in minutes)
#     # -------------------------------
#     if all(x in df.columns for x in ['CallReceivedTime', 'AmbulanceDispatchTime']):
#         df['DispatchDelay'] = (df['AmbulanceDispatchTime'] - df['CallReceivedTime']).dt.total_seconds() / 60

#     if all(x in df.columns for x in ['AmbulanceDispatchTime', 'AmbulanceArrivalTime']):
#         df['TravelDelay'] = (df['AmbulanceArrivalTime'] - df['AmbulanceDispatchTime']).dt.total_seconds() / 60

#     if all(x in df.columns for x in ['AmbulanceArrivalTime', 'HospitalArrivalTime']):
#         df['HospitalDelay'] = (df['HospitalArrivalTime'] - df['AmbulanceArrivalTime']).dt.total_seconds() / 60

#     # -------------------------------
#     # 4️⃣ Remove unrealistic or negative delay values
#     # -------------------------------
#     for delay_col in ['DispatchDelay', 'TravelDelay', 'HospitalDelay']:
#         if delay_col in df.columns:
#             df.loc[df[delay_col] < 0, delay_col] = np.nan
#             df.loc[df[delay_col] > 300, delay_col] = np.nan  # >5 hours = outlier

#     # -------------------------------
#     # 5️⃣ Derive additional features
#     # -------------------------------
#     if 'CallReceivedTime' in df.columns:
#         df['DayOfWeek'] = df['CallReceivedTime'].dt.day_name()
#         df['HourOfDay'] = df['CallReceivedTime'].dt.hour
#         df['Month'] = df['CallReceivedTime'].dt.month

#     # Shift feature (Morning/Evening/Night)
#     def get_shift(hour):
#         if pd.isna(hour):
#             return 'Unknown'
#         if 6 <= hour < 14:
#             return 'Morning'
#         elif 14 <= hour < 22:
#             return 'Evening'
#         else:
#             return 'Night'

#     if 'HourOfDay' in df.columns:
#         df['Shift'] = df['HourOfDay'].apply(get_shift)

#     # -------------------------------
#     # 6️⃣ Clean and standardize text columns
#     # -------------------------------
#     for col in ['Zone', 'District', 'Chiefcomplaint', 'Delayed_Reason', 'HospitalName']:
#         if col in df.columns:
#             df[col] = df[col].astype(str).str.strip().str.title()

#     # -------------------------------
#     # 7️⃣ Remove duplicates
#     # -------------------------------
#     df = df.drop_duplicates()

#     # -------------------------------
#     # 8️⃣ Drop rows with all timestamps missing
#     # -------------------------------
#     if all(col in df.columns for col in time_columns):
#         df = df.dropna(subset=['CallReceivedTime', 'AmbulanceDispatchTime'], how='all')

#     # -------------------------------
#     # 9️⃣ Save cleaned dataset
#     # -------------------------------
#     save_path = "cleaned_data.xlsx"
#     df.to_excel(save_path, index=False)
#     print(f"✅ Cleaned file saved as: {save_path}")

#     # -------------------------------
#     # 🔟 Summary
#     # -------------------------------
#     print("\n📊 Cleaning Summary:")
#     print(f"• Final rows: {df.shape[0]}")
#     print(f"• Final columns: {df.shape[1]}")
#     print(f"• Null values remaining: {df.isnull().sum().sum()}")
#     print(f"• Delay columns created: {[col for col in df.columns if 'Delay' in col]}")
#     print("• Features added: DayOfWeek, HourOfDay, Month, Shift")
#     print("\n🎉 Data cleaning complete and ready for analysis!")

#     return df


# # ---------------------------------
# # Run the function directly
# # ---------------------------------
# if __name__ == "__main__":
#     clean_emergency_data("../EC_Data_Sample.xlsx")



# src/data_cleaning.py
import pandas as pd
import numpy as np
import os

def clean_emergency_data(file_path):
    # -------------------------------
    # 0️⃣ Load the dataset
    # -------------------------------
    df = pd.read_excel(file_path)
    print("✅ Data loaded successfully")
    print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

    # -------------------------------
    # 1️⃣ Handle missing values in key text columns
    # -------------------------------
    df['Chiefcomplaint'] = df['Chiefcomplaint'].fillna("Unknown")
    df['Priority'] = df['Priority'].fillna("Unknown")
    df['Delayed_Reason'] = df['Delayed_Reason'].fillna("Not Delayed")
    df['Patient_State'] = df['Patient_State'].fillna("Unknown")
    df['Shifted_To'] = df['Shifted_To'].fillna("Unknown")
    df['HospitalName'] = df['HospitalName'].fillna("Unknown")

    # -------------------------------
    # 2️⃣ Convert time columns to datetime
    # -------------------------------
    time_columns = [
        'CallReceivedTime', 'AmbulanceDispatchTime',
        'AmbulanceArrivalTime', 'HospitalArrivalTime'
    ]
    for col in time_columns:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')

    # -------------------------------
    # 3️⃣ Create delay columns (in minutes)
    # -------------------------------
    if all(x in df.columns for x in ['CallReceivedTime', 'AmbulanceDispatchTime']):
        df['DispatchDelay'] = (df['AmbulanceDispatchTime'] - df['CallReceivedTime']).dt.total_seconds() / 60

    if all(x in df.columns for x in ['AmbulanceDispatchTime', 'AmbulanceArrivalTime']):
        df['TravelDelay'] = (df['AmbulanceArrivalTime'] - df['AmbulanceDispatchTime']).dt.total_seconds() / 60

    if all(x in df.columns for x in ['AmbulanceArrivalTime', 'HospitalArrivalTime']):
        df['HospitalDelay'] = (df['HospitalArrivalTime'] - df['AmbulanceArrivalTime']).dt.total_seconds() / 60

    # -------------------------------
    # 4️⃣ Remove unrealistic or negative delay values
    # -------------------------------
    for delay_col in ['DispatchDelay', 'TravelDelay', 'HospitalDelay']:
        if delay_col in df.columns:
            df.loc[df[delay_col] < 0, delay_col] = np.nan
            df.loc[df[delay_col] > 300, delay_col] = np.nan  # >5 hours = outlier

    # -------------------------------
    # 5️⃣ Derive additional features
    # -------------------------------
    if 'CallReceivedTime' in df.columns:
        df['DayOfWeek'] = df['CallReceivedTime'].dt.day_name()
        df['HourOfDay'] = df['CallReceivedTime'].dt.hour
        df['Month'] = df['CallReceivedTime'].dt.month

    # Shift feature (Morning/Evening/Night)
    def get_shift(hour):
        if pd.isna(hour):
            return 'Unknown'
        if 6 <= hour < 14:
            return 'Morning'
        elif 14 <= hour < 22:
            return 'Evening'
        else:
            return 'Night'

    if 'HourOfDay' in df.columns:
        df['Shift'] = df['HourOfDay'].apply(get_shift)

    # -------------------------------
    # 6️⃣ Clean and standardize text columns
    # -------------------------------
    for col in ['Zone', 'District', 'Chiefcomplaint', 'Delayed_Reason', 'HospitalName']:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.title()

    # -------------------------------
    # 7️⃣ Fill textual columns (EmdRemarks, EmdPROQA, Comments)
    # -------------------------------
    for col in ['EmdRemarks', 'EmdPROQA', 'Comments']:
        if col in df.columns:
            # Forward fill and backward fill
            df[col] = df[col].ffill().bfill()
            # Replace any remaining NaN
            df[col] = df[col].fillna("No Info Available")

    # -------------------------------
    # 8️⃣ Drop irrelevant or mostly empty columns
    # -------------------------------
    irrelevant_cols = ['FirstAid', 'CPR']
    for col in irrelevant_cols:
        if col in df.columns:
            missing_ratio = df[col].isna().mean()
            if missing_ratio > 0.9:  # Drop if >90% empty
                df = df.drop(columns=[col])
                print(f"🗑️ Dropped column: {col} (missing {missing_ratio:.1%})")
            else:
                print(f"⚠️ Kept column: {col} (missing {missing_ratio:.1%}) — may be useful later")

    # -------------------------------
    # 9️⃣ Remove duplicates
    # -------------------------------
    df = df.drop_duplicates()

    # -------------------------------
    # 🔟 Drop rows with all timestamps missing
    # -------------------------------
    if all(col in df.columns for col in time_columns):
        df = df.dropna(subset=['CallReceivedTime', 'AmbulanceDispatchTime'], how='all')

    # -------------------------------
    # 11️⃣ Save cleaned dataset
    # -------------------------------
    save_path = "cleaned_data_final.xlsx"
    df.to_excel(save_path, index=False)
    print(f"✅ Cleaned file saved as: {save_path}")

    # -------------------------------
    # 12️⃣ Summary
    # -------------------------------
    print("\n📊 Cleaning Summary:")
    print(f"• Final rows: {df.shape[0]}")
    print(f"• Final columns: {df.shape[1]}")
    print(f"• Null values remaining: {df.isnull().sum().sum()}")
    print(f"• Delay columns created: {[col for col in df.columns if 'Delay' in col]}")
    print("• Features added: DayOfWeek, HourOfDay, Month, Shift")
    print("• Text fields (EmdRemarks, EmdPROQA, Comments) filled intelligently")
    print("\n🎉 Data cleaning complete and ready for descriptive + predictive analytics!")

    return df


# ---------------------------------
# Run the function directly
# ---------------------------------
if __name__ == "__main__":
    clean_emergency_data("../EC_Data_Sample.xlsx")
