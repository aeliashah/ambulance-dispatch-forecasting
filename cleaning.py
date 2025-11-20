# # # # # # # import pandas as pd
# # # # # # # import random

# # # # # # # # Load your dataset
# # # # # # # df = pd.read_excel("synthetic_ambulance_data_ctgan_sindh_timefixed.xlsx")

# # # # # # # # --- Step 1: Replace meaningless EmdRemarks with realistic emergency remarks ---
# # # # # # # remarks_list = [
# # # # # # #     "Patient experiencing breathing difficulty",
# # # # # # #     "Chest pain and dizziness reported",
# # # # # # #     "Unconscious due to road accident",
# # # # # # #     "Severe abdominal pain complaint",
# # # # # # #     "Stroke symptoms observed at location",
# # # # # # #     "High fever and dehydration case",
# # # # # # #     "Burn injury at home kitchen",
# # # # # # #     "Traffic accident near main road",
# # # # # # #     "Patient found unresponsive at residence",
# # # # # # #     "Fracture suspected during fall"
# # # # # # # ]

# # # # # # # df["EmdRemarks"] = [random.choice(remarks_list) for _ in range(len(df))]

# # # # # # # # --- Step 2: Replace Address with meaningful Sindh-based addresses ---
# # # # # # # sindh_addresses = [
# # # # # # #     "Gulshan-e-Iqbal, Karachi",
# # # # # # #     "North Nazimabad, Karachi",
# # # # # # #     "Clifton Block 7, Karachi",
# # # # # # #     "Latifabad Unit 6, Hyderabad",
# # # # # # #     "Qasimabad Phase 2, Hyderabad",
# # # # # # #     "Shahbaz Town, Larkana",
# # # # # # #     "New Pind, Sukkur",
# # # # # # #     "Satellite Town, Mirpurkhas",
# # # # # # #     "Civil Hospital Road, Badin",
# # # # # # #     "Station Road, Nawabshah",
# # # # # # #     "Makli, Thatta",
# # # # # # #     "Jacobabad City Center",
# # # # # # #     "Shikarpur Main Bazar",
# # # # # # #     "Khairpur Near University Road",
# # # # # # #     "Jamshoro City Colony",
# # # # # # #     "Ghotki Near Railway Station",
# # # # # # #     "Umerkot Main Market",
# # # # # # #     "Dadu City Hospital Area"
# # # # # # # ]

# # # # # # # df["Address"] = [random.choice(sindh_addresses) for _ in range(len(df))]

# # # # # # # # --- Step 3: Save the cleaned dataset ---
# # # # # # # output_path = "synthetic_ambulance_data_ctgan_sindh_realistic.xlsx"
# # # # # # # df.to_excel(output_path, index=False)

# # # # # # # print("✅ Cleaned realistic dataset saved as:", output_path)
# # # # # # # print("🧾 Columns cleaned: Address, EmdRemarks")




# # # # # # # import pandas as pd
# # # # # # # import random

# # # # # # # # Load your dataset
# # # # # # # df = pd.read_excel("synthetic_ambulance_data_ctgan_sindh_timefixed.xlsx")

# # # # # # # # --- Step 1: Replace meaningless EmdRemarks with realistic emergency remarks ---
# # # # # # # remarks_list = [
# # # # # # #     "Patient experiencing breathing difficulty",
# # # # # # #     "Chest pain and dizziness reported",
# # # # # # #     "Unconscious due to road accident",
# # # # # # #     "Severe abdominal pain complaint",
# # # # # # #     "Stroke symptoms observed at location",
# # # # # # #     "High fever and dehydration case",
# # # # # # #     "Burn injury at home kitchen",
# # # # # # #     "Traffic accident near main road",
# # # # # # #     "Patient found unresponsive at residence",
# # # # # # #     "Fracture suspected during fall"
# # # # # # # ]
# # # # # # # df["EmdRemarks"] = [random.choice(remarks_list) for _ in range(len(df))]

# # # # # # # # --- Step 2: Replace Address with meaningful Sindh-based addresses ---
# # # # # # # sindh_addresses = [
# # # # # # #     "Gulshan-e-Iqbal, Karachi",
# # # # # # #     "North Nazimabad, Karachi",
# # # # # # #     "Clifton Block 7, Karachi",
# # # # # # #     "Latifabad Unit 6, Hyderabad",
# # # # # # #     "Qasimabad Phase 2, Hyderabad",
# # # # # # #     "Shahbaz Town, Larkana",
# # # # # # #     "New Pind, Sukkur",
# # # # # # #     "Satellite Town, Mirpurkhas",
# # # # # # #     "Civil Hospital Road, Badin",
# # # # # # #     "Station Road, Nawabshah",
# # # # # # #     "Makli, Thatta",
# # # # # # #     "Jacobabad City Center",
# # # # # # #     "Shikarpur Main Bazar",
# # # # # # #     "Khairpur Near University Road",
# # # # # # #     "Jamshoro City Colony",
# # # # # # #     "Ghotki Near Railway Station",
# # # # # # #     "Umerkot Main Market",
# # # # # # #     "Dadu City Hospital Area"
# # # # # # # ]
# # # # # # # df["Address"] = [random.choice(sindh_addresses) for _ in range(len(df))]

# # # # # # # # --- Step 3: Add realistic hospital names ---
# # # # # # # hospital_names = [
# # # # # # #     "Jinnah Postgraduate Medical Centre (JPMC), Karachi",
# # # # # # #     "Civil Hospital Karachi",
# # # # # # #     "Liaquat University Hospital, Hyderabad",
# # # # # # #     "Peoples Medical Hospital, Nawabshah",
# # # # # # #     "Ghulam Muhammad Mahar Medical College, Sukkur",
# # # # # # #     "Chandka Medical College Hospital, Larkana",
# # # # # # #     "Indus Hospital, Karachi",
# # # # # # #     "Aga Khan University Hospital, Karachi",
# # # # # # #     "Civil Hospital, Mirpurkhas",
# # # # # # #     "District Headquarters Hospital, Thatta"
# # # # # # # ]

# # # # # # # df["HospitalName"] = [random.choice(hospital_names) for _ in range(len(df))]

# # # # # # # # --- Step 4: Replace 'ShiftedTo' with realistic destinations ---
# # # # # # # shifted_to_options = [
# # # # # # #     "Emergency Ward - Jinnah Postgraduate Medical Centre (JPMC)",
# # # # # # #     "ICU - Civil Hospital Karachi",
# # # # # # #     "Trauma Center - Liaquat University Hospital, Hyderabad",
# # # # # # #     "Burn Unit - Indus Hospital, Karachi",
# # # # # # #     "General Ward - Peoples Medical Hospital, Nawabshah",
# # # # # # #     "Surgical Ward - Chandka Medical College Hospital, Larkana",
# # # # # # #     "Cardiology Department - Aga Khan University Hospital, Karachi",
# # # # # # #     "Children Ward - Civil Hospital, Mirpurkhas",
# # # # # # #     "Orthopedic Unit - Ghulam Muhammad Mahar Medical College, Sukkur",
# # # # # # #     "Emergency Unit - District Headquarters Hospital, Thatta"
# # # # # # # ]

# # # # # # # # Replace 'Unknown' or blank values with realistic ones
# # # # # # # if "ShiftedTo" in df.columns:
# # # # # # #     df["ShiftedTo"] = df["ShiftedTo"].replace(["Unknown", "N/A", None, "", " "], pd.NA)
# # # # # # #     df["ShiftedTo"] = df["ShiftedTo"].fillna(pd.Series([random.choice(shifted_to_options) for _ in range(len(df))]))
# # # # # # # else:
# # # # # # #     df["ShiftedTo"] = [random.choice(shifted_to_options) for _ in range(len(df))]

# # # # # # # # --- Step 5: Save the cleaned dataset ---
# # # # # # # output_path = "synthetic_ambulance_data_ctgan_sindh_realistic.xlsx"
# # # # # # # df.to_excel(output_path, index=False)

# # # # # # # print("✅ Cleaned realistic dataset saved as:", output_path)
# # # # # # # print("🧾 Columns cleaned: Address, EmdRemarks, HospitalName, ShiftedTo")




# # # # # # import pandas as pd
# # # # # # import random

# # # # # # # -------------------------------------------
# # # # # # # STEP 1: Load Original Synthetic Dataset
# # # # # # # -------------------------------------------
# # # # # # df = pd.read_excel("synthetic_ambulance_data_ctgan_sindh_timefixed.xlsx")

# # # # # # # -------------------------------------------
# # # # # # # STEP 2: Replace EmdRemarks with Realistic Text
# # # # # # # -------------------------------------------
# # # # # # remarks_list = [
# # # # # #     "Patient experiencing breathing difficulty",
# # # # # #     "Chest pain and dizziness reported",
# # # # # #     "Unconscious due to road accident",
# # # # # #     "Severe abdominal pain complaint",
# # # # # #     "Stroke symptoms observed at location",
# # # # # #     "High fever and dehydration case",
# # # # # #     "Burn injury at home kitchen",
# # # # # #     "Traffic accident near main road",
# # # # # #     "Patient found unresponsive at residence",
# # # # # #     "Fracture suspected during fall"
# # # # # # ]
# # # # # # df["EmdRemarks"] = [random.choice(remarks_list) for _ in range(len(df))]

# # # # # # # -------------------------------------------
# # # # # # # STEP 3: Replace Address with Sindh-based Locations
# # # # # # # -------------------------------------------
# # # # # # sindh_addresses = [
# # # # # #     "Gulshan-e-Iqbal, Karachi",
# # # # # #     "North Nazimabad, Karachi",
# # # # # #     "Clifton Block 7, Karachi",
# # # # # #     "Latifabad Unit 6, Hyderabad",
# # # # # #     "Qasimabad Phase 2, Hyderabad",
# # # # # #     "Shahbaz Town, Larkana",
# # # # # #     "New Pind, Sukkur",
# # # # # #     "Satellite Town, Mirpurkhas",
# # # # # #     "Civil Hospital Road, Badin",
# # # # # #     "Station Road, Nawabshah",
# # # # # #     "Makli, Thatta",
# # # # # #     "Jacobabad City Center",
# # # # # #     "Shikarpur Main Bazar",
# # # # # #     "Khairpur Near University Road",
# # # # # #     "Jamshoro City Colony",
# # # # # #     "Ghotki Near Railway Station",
# # # # # #     "Umerkot Main Market",
# # # # # #     "Dadu City Hospital Area"
# # # # # # ]
# # # # # # df["Address"] = [random.choice(sindh_addresses) for _ in range(len(df))]

# # # # # # # -------------------------------------------
# # # # # # # STEP 4: Add Realistic Hospital Names
# # # # # # # -------------------------------------------
# # # # # # hospital_names = [
# # # # # #     "Jinnah Postgraduate Medical Centre (JPMC), Karachi",
# # # # # #     "Civil Hospital Karachi",
# # # # # #     "Liaquat University Hospital, Hyderabad",
# # # # # #     "Peoples Medical Hospital, Nawabshah",
# # # # # #     "Ghulam Muhammad Mahar Medical College, Sukkur",
# # # # # #     "Chandka Medical College Hospital, Larkana",
# # # # # #     "Indus Hospital, Karachi",
# # # # # #     "Aga Khan University Hospital, Karachi",
# # # # # #     "Civil Hospital, Mirpurkhas",
# # # # # #     "District Headquarters Hospital, Thatta"
# # # # # # ]
# # # # # # df["HospitalName"] = [random.choice(hospital_names) for _ in range(len(df))]

# # # # # # # -------------------------------------------
# # # # # # # STEP 5: Replace 'ShiftedTo' with Realistic Destinations
# # # # # # # -------------------------------------------
# # # # # # shifted_to_options = [
# # # # # #     "Emergency Ward - Jinnah Postgraduate Medical Centre (JPMC)",
# # # # # #     "ICU - Civil Hospital Karachi",
# # # # # #     "Trauma Center - Liaquat University Hospital, Hyderabad",
# # # # # #     "Burn Unit - Indus Hospital, Karachi",
# # # # # #     "General Ward - Peoples Medical Hospital, Nawabshah",
# # # # # #     "Surgical Ward - Chandka Medical College Hospital, Larkana",
# # # # # #     "Cardiology Department - Aga Khan University Hospital, Karachi",
# # # # # #     "Children Ward - Civil Hospital, Mirpurkhas",
# # # # # #     "Orthopedic Unit - Ghulam Muhammad Mahar Medical College, Sukkur",
# # # # # #     "Emergency Unit - District Headquarters Hospital, Thatta"
# # # # # # ]

# # # # # # if "ShiftedTo" in df.columns:
# # # # # #     df["ShiftedTo"] = df["ShiftedTo"].replace(["Unknown", "N/A", None, "", " "], pd.NA)
# # # # # #     df["ShiftedTo"] = df["ShiftedTo"].fillna(pd.Series([random.choice(shifted_to_options) for _ in range(len(df))]))
# # # # # # else:
# # # # # #     df["ShiftedTo"] = [random.choice(shifted_to_options) for _ in range(len(df))]

# # # # # # # -------------------------------------------
# # # # # # # STEP 6: Save Intermediate Cleaned Dataset
# # # # # # # -------------------------------------------
# # # # # # realistic_path = "synthetic_ambulance_data_ctgan_sindh_realistic.xlsx"
# # # # # # df.to_excel(realistic_path, index=False)
# # # # # # print("✅ Step 1 complete: Realistic data generated and saved as:", realistic_path)

# # # # # # # -------------------------------------------
# # # # # # # STEP 7: Prepare for Time-Series or Prediction Analysis
# # # # # # # Drop non-numeric, textual columns that don't help in modeling
# # # # # # # -------------------------------------------
# # # # # # columns_to_drop = ["EmdRemarks", "CallerType", "TransferType", "Patient_State", "Comments"]
# # # # # # df = df.drop(columns=[col for col in columns_to_drop if col in df.columns], errors='ignore')

# # # # # # # -------------------------------------------
# # # # # # # STEP 8: Save Final Model-Ready Dataset
# # # # # # # -------------------------------------------
# # # # # # final_path = "synthetic_ambulance_data_ctgan_sindh_time_series_ready.xlsx"
# # # # # # df.to_excel(final_path, index=False)

# # # # # # print("✅ Step 2 complete: Data cleaned for time-series prediction (zone/hour level).")
# # # # # # print("🧾 Dropped columns:", columns_to_drop)
# # # # # # print("📂 Final file saved as:", final_path)




# # # # # import pandas as pd
# # # # # import random
# # # # # import os

# # # # # # --- Step 0: Load your dataset ---
# # # # # input_path = "synthetic_ambulance_data_ctgan_sindh_timefixed.xlsx"
# # # # # df = pd.read_excel(input_path)

# # # # # # --- Step 1: Replace meaningless EmdRemarks with realistic emergency remarks ---
# # # # # remarks_list = [
# # # # #     "Patient experiencing breathing difficulty",
# # # # #     "Chest pain and dizziness reported",
# # # # #     "Unconscious due to road accident",
# # # # #     "Severe abdominal pain complaint",
# # # # #     "Stroke symptoms observed at location",
# # # # #     "High fever and dehydration case",
# # # # #     "Burn injury at home kitchen",
# # # # #     "Traffic accident near main road",
# # # # #     "Patient found unresponsive at residence",
# # # # #     "Fracture suspected during fall"
# # # # # ]
# # # # # df["EmdRemarks"] = [random.choice(remarks_list) for _ in range(len(df))]

# # # # # # --- Step 2: Replace Address with meaningful Sindh-based addresses ---
# # # # # sindh_addresses = [
# # # # #     "Gulshan-e-Iqbal, Karachi",
# # # # #     "North Nazimabad, Karachi",
# # # # #     "Clifton Block 7, Karachi",
# # # # #     "Latifabad Unit 6, Hyderabad",
# # # # #     "Qasimabad Phase 2, Hyderabad",
# # # # #     "Shahbaz Town, Larkana",
# # # # #     "New Pind, Sukkur",
# # # # #     "Satellite Town, Mirpurkhas",
# # # # #     "Civil Hospital Road, Badin",
# # # # #     "Station Road, Nawabshah",
# # # # #     "Makli, Thatta",
# # # # #     "Jacobabad City Center",
# # # # #     "Shikarpur Main Bazar",
# # # # #     "Khairpur Near University Road",
# # # # #     "Jamshoro City Colony",
# # # # #     "Ghotki Near Railway Station",
# # # # #     "Umerkot Main Market",
# # # # #     "Dadu City Hospital Area"
# # # # # ]
# # # # # df["Address"] = [random.choice(sindh_addresses) for _ in range(len(df))]

# # # # # # --- Step 3: Add realistic hospital names ---
# # # # # hospital_names = [
# # # # #     "Jinnah Postgraduate Medical Centre (JPMC), Karachi",
# # # # #     "Civil Hospital Karachi",
# # # # #     "Liaquat University Hospital, Hyderabad",
# # # # #     "Peoples Medical Hospital, Nawabshah",
# # # # #     "Ghulam Muhammad Mahar Medical College, Sukkur",
# # # # #     "Chandka Medical College Hospital, Larkana",
# # # # #     "Indus Hospital, Karachi",
# # # # #     "Aga Khan University Hospital, Karachi",
# # # # #     "Civil Hospital, Mirpurkhas",
# # # # #     "District Headquarters Hospital, Thatta"
# # # # # ]
# # # # # df["HospitalName"] = [random.choice(hospital_names) for _ in range(len(df))]

# # # # # # --- Step 4: Replace ShiftedTo with short realistic unit names ---
# # # # # shifted_units = [
# # # # #     "Emergency Ward",
# # # # #     "ICU",
# # # # #     "Surgical Ward",
# # # # #     "Cardiology Unit",
# # # # #     "Orthopedic Unit",
# # # # #     "Trauma Center",
# # # # #     "Burn Unit",
# # # # #     "Children Ward",
# # # # #     "General Ward",
# # # # #     "Maternity Ward"
# # # # # ]

# # # # # # Ensure we only have one 'ShiftedTo' column and replace old values
# # # # # if "ShiftedTo" in df.columns:
# # # # #     df = df.drop(columns=["ShiftedTo"])

# # # # # df["ShiftedTo"] = [random.choice(shifted_units) for _ in range(len(df))]

# # # # # # --- Step 5: Drop unnecessary columns for time-series prediction ---
# # # # # columns_to_drop = ["EmdRemarks", "CallerType", "TransferType", "Patient_State"]
# # # # # df = df.drop(columns=[col for col in columns_to_drop if col in df.columns], errors='ignore')

# # # # # # --- Step 6: Save final cleaned data ---
# # # # # output_path = "synthetic_ambulance_data_ctgan_sindh_final.xlsx"

# # # # # # Handle locked file automatically
# # # # # if os.path.exists(output_path):
# # # # #     output_path = output_path.replace(".xlsx", "_v2.xlsx")

# # # # # df.to_excel(output_path, index=False)

# # # # # print("✅ Final cleaned dataset saved as:", output_path)
# # # # # print("🧾 Replaced columns: Address, EmdRemarks, HospitalName, ShiftedTo")
# # # # # print("🧹 Dropped columns:", columns_to_drop)



# # # # import pandas as pd
# # # # import random
# # # # import os

# # # # # --- Step 0: Load your dataset ---
# # # # input_path = "synthetic_ambulance_data_ctgan_sindh_timefixed.xlsx"
# # # # df = pd.read_excel(input_path)

# # # # # --- Step 1: Replace meaningless EmdRemarks with realistic emergency remarks ---
# # # # remarks_list = [
# # # #     "Patient experiencing breathing difficulty",
# # # #     "Chest pain and dizziness reported",
# # # #     "Unconscious due to road accident",
# # # #     "Severe abdominal pain complaint",
# # # #     "Stroke symptoms observed at location",
# # # #     "High fever and dehydration case",
# # # #     "Burn injury at home kitchen",
# # # #     "Traffic accident near main road",
# # # #     "Patient found unresponsive at residence",
# # # #     "Fracture suspected during fall"
# # # # ]
# # # # df["EmdRemarks"] = [random.choice(remarks_list) for _ in range(len(df))]

# # # # # --- Step 2: Replace Address with meaningful Sindh-based addresses ---
# # # # sindh_addresses = [
# # # #     "Gulshan-e-Iqbal, Karachi",
# # # #     "North Nazimabad, Karachi",
# # # #     "Clifton Block 7, Karachi",
# # # #     "Latifabad Unit 6, Hyderabad",
# # # #     "Qasimabad Phase 2, Hyderabad",
# # # #     "Shahbaz Town, Larkana",
# # # #     "New Pind, Sukkur",
# # # #     "Satellite Town, Mirpurkhas",
# # # #     "Civil Hospital Road, Badin",
# # # #     "Station Road, Nawabshah",
# # # #     "Makli, Thatta",
# # # #     "Jacobabad City Center",
# # # #     "Shikarpur Main Bazar",
# # # #     "Khairpur Near University Road",
# # # #     "Jamshoro City Colony",
# # # #     "Ghotki Near Railway Station",
# # # #     "Umerkot Main Market",
# # # #     "Dadu City Hospital Area"
# # # # ]
# # # # df["Address"] = [random.choice(sindh_addresses) for _ in range(len(df))]

# # # # # --- Step 3: Add realistic hospital names ---
# # # # hospital_names = [
# # # #     "Jinnah Postgraduate Medical Centre (JPMC), Karachi",
# # # #     "Civil Hospital Karachi",
# # # #     "Liaquat University Hospital, Hyderabad",
# # # #     "Peoples Medical Hospital, Nawabshah",
# # # #     "Ghulam Muhammad Mahar Medical College, Sukkur",
# # # #     "Chandka Medical College Hospital, Larkana",
# # # #     "Indus Hospital, Karachi",
# # # #     "Aga Khan University Hospital, Karachi",
# # # #     "Civil Hospital, Mirpurkhas",
# # # #     "District Headquarters Hospital, Thatta"
# # # # ]
# # # # df["HospitalName"] = [random.choice(hospital_names) for _ in range(len(df))]

# # # # # --- Step 4: Clean and replace ShiftedTo / Shifted_To column ---
# # # # shifted_units = [
# # # #     "Emergency Ward",
# # # #     "ICU",
# # # #     "Surgical Ward",
# # # #     "Cardiology Unit",
# # # #     "Orthopedic Unit",
# # # #     "Trauma Center",
# # # #     "Burn Unit",
# # # #     "Children Ward",
# # # #     "General Ward",
# # # #     "Maternity Ward"
# # # # ]

# # # # # Drop duplicate Shifted columns if both exist
# # # # for col in ["Shifted_To", "ShiftedTo"]:
# # # #     if col in df.columns:
# # # #         df = df.drop(columns=[col])

# # # # # Add clean ShiftedTo column
# # # # df["ShiftedTo"] = [random.choice(shifted_units) for _ in range(len(df))]

# # # # # --- Step 5: Replace meaningless 'Comments' column ---
# # # # if "Comments" in df.columns:
# # # #     meaningful_comments = [
# # # #         "Patient stabilized before transport",
# # # #         "Ambulance delayed due to traffic congestion",
# # # #         "Patient already under treatment upon arrival",
# # # #         "Transported patient safely to emergency department",
# # # #         "Dispatch confirmed and route cleared",
# # # #         "Patient refused hospital transfer",
# # # #         "Patient’s family accompanied in ambulance",
# # # #         "Critical case prioritized for ICU",
# # # #         "Equipment malfunction temporarily resolved",
# # # #         "Additional support unit requested on scene",
# # # #         "Call dropped and reconnected successfully",
# # # #         "Ambulance diverted to nearest hospital",
# # # #         "Patient deceased upon arrival",
# # # #         "Case reported to local authorities",
# # # #         "Medical team completed assessment on site"
# # # #     ]
# # # #     df["Comments"] = [random.choice(meaningful_comments) for _ in range(len(df))]

# # # # # --- Step 6: Drop irrelevant text columns for prediction ---
# # # # columns_to_drop = ["EmdRemarks", "CallerType", "TransferType", "Patient_State", "EmdPROQA"]
# # # # df = df.drop(columns=[col for col in columns_to_drop if col in df.columns], errors='ignore')

# # # # # --- Step 7: Save final cleaned file ---
# # # # output_path = "synthetic_ambulance_data_ctgan_sindh_final.xlsx"
# # # # if os.path.exists(output_path):
# # # #     output_path = output_path.replace(".xlsx", "_v2.xlsx")

# # # # df.to_excel(output_path, index=False)

# # # # print("✅ Final cleaned dataset saved as:", output_path)
# # # # print("🧾 Updated columns: Address, HospitalName, ShiftedTo, Comments")
# # # # print("🧹 Dropped columns:", [col for col in columns_to_drop if col in df.columns])




# # # import pandas as pd
# # # import random
# # # import os

# # # # --- Step 0: Load your dataset ---
# # # input_path = "synthetic_ambulance_data_ctgan_sindh_final_v2-END.xlsx"
# # # df = pd.read_excel(input_path)

# # # # --- Step 1: Replace meaningless EmdRemarks with realistic emergency remarks ---
# # # remarks_list = [
# # #     "Patient experiencing breathing difficulty",
# # #     "Chest pain and dizziness reported",
# # #     "Unconscious due to road accident",
# # #     "Severe abdominal pain complaint",
# # #     "Stroke symptoms observed at location",
# # #     "High fever and dehydration case",
# # #     "Burn injury at home kitchen",
# # #     "Traffic accident near main road",
# # #     "Patient found unresponsive at residence",
# # #     "Fracture suspected during fall"
# # # ]
# # # df["EmdRemarks"] = [random.choice(remarks_list) for _ in range(len(df))]

# # # # --- Step 2: Define Sindh location mapping (Address → District/Zone/Region/Hospitals) ---
# # # location_map = {
# # #     "Karachi": {
# # #         "addresses": [
# # #             "Gulshan-e-Iqbal, Karachi",
# # #             "North Nazimabad, Karachi",
# # #             "Clifton Block 7, Karachi"
# # #         ],
# # #         "district": "Karachi District",
# # #         "zone": "Karachi Zone",
# # #         "region": "Karachi Region",
# # #         "hospitals": [
# # #             "Jinnah Postgraduate Medical Centre (JPMC), Karachi",
# # #             "Civil Hospital Karachi",
# # #             "Aga Khan University Hospital, Karachi",
# # #             "Indus Hospital, Karachi"
# # #         ]
# # #     },
# # #     "Hyderabad": {
# # #         "addresses": [
# # #             "Latifabad Unit 6, Hyderabad",
# # #             "Qasimabad Phase 2, Hyderabad"
# # #         ],
# # #         "district": "Hyderabad District",
# # #         "zone": "Hyderabad Zone",
# # #         "region": "Hyderabad Region",
# # #         "hospitals": [
# # #             "Liaquat University Hospital, Hyderabad"
# # #         ]
# # #     },
# # #     "Larkana": {
# # #         "addresses": ["Shahbaz Town, Larkana"],
# # #         "district": "Larkana District",
# # #         "zone": "Larkana Zone",
# # #         "region": "Larkana Region",
# # #         "hospitals": [
# # #             "Chandka Medical College Hospital, Larkana"
# # #         ]
# # #     },
# # #     "Sukkur": {
# # #         "addresses": ["New Pind, Sukkur"],
# # #         "district": "Sukkur District",
# # #         "zone": "Sukkur Zone",
# # #         "region": "Sukkur Region",
# # #         "hospitals": [
# # #             "Ghulam Muhammad Mahar Medical College, Sukkur"
# # #         ]
# # #     },
# # #     "Mirpurkhas": {
# # #         "addresses": ["Satellite Town, Mirpurkhas"],
# # #         "district": "Mirpurkhas District",
# # #         "zone": "Mirpurkhas Zone",
# # #         "region": "Mirpurkhas Region",
# # #         "hospitals": [
# # #             "Civil Hospital, Mirpurkhas"
# # #         ]
# # #     },
# # #     "Nawabshah": {
# # #         "addresses": ["Station Road, Nawabshah"],
# # #         "district": "Shaheed Benazirabad District",
# # #         "zone": "Nawabshah Zone",
# # #         "region": "Nawabshah Region",
# # #         "hospitals": [
# # #             "Peoples Medical Hospital, Nawabshah"
# # #         ]
# # #     },
# # #     "Thatta": {
# # #         "addresses": ["Makli, Thatta"],
# # #         "district": "Thatta District",
# # #         "zone": "Thatta Zone",
# # #         "region": "Thatta Region",
# # #         "hospitals": [
# # #             "District Headquarters Hospital, Thatta"
# # #         ]
# # #     },
# # #     "Jacobabad": {
# # #         "addresses": ["Jacobabad City Center"],
# # #         "district": "Jacobabad District",
# # #         "zone": "Jacobabad Zone",
# # #         "region": "Jacobabad Region",
# # #         "hospitals": [
# # #             "Civil Hospital, Jacobabad"
# # #         ]
# # #     },
# # #     "Khairpur": {
# # #         "addresses": ["Khairpur Near University Road"],
# # #         "district": "Khairpur District",
# # #         "zone": "Khairpur Zone",
# # #         "region": "Khairpur Region",
# # #         "hospitals": [
# # #             "Civil Hospital, Khairpur"
# # #         ]
# # #     },
# # #     "Dadu": {
# # #         "addresses": ["Dadu City Hospital Area"],
# # #         "district": "Dadu District",
# # #         "zone": "Dadu Zone",
# # #         "region": "Dadu Region",
# # #         "hospitals": [
# # #             "Civil Hospital, Dadu"
# # #         ]
# # #     }
# # # }

# # # # --- Step 3: Generate linked location-based data ---
# # # addresses, districts, zones, regions, hospitals = [], [], [], [], []

# # # for _ in range(len(df)):
# # #     city = random.choice(list(location_map.keys()))
# # #     city_data = location_map[city]

# # #     addresses.append(random.choice(city_data["addresses"]))
# # #     districts.append(city_data["district"])
# # #     zones.append(city_data["zone"])
# # #     regions.append(city_data["region"])
# # #     hospitals.append(random.choice(city_data["hospitals"]))

# # # df["Address"] = addresses
# # # df["District"] = districts
# # # df["Zone"] = zones
# # # df["Region"] = regions
# # # df["HospitalName"] = hospitals

# # # # --- Step 4: Clean and replace ShiftedTo / Shifted_To column ---
# # # shifted_units = [
# # #     "Emergency Ward",
# # #     "ICU",
# # #     "Surgical Ward",
# # #     "Cardiology Unit",
# # #     "Orthopedic Unit",
# # #     "Trauma Center",
# # #     "Burn Unit",
# # #     "General Ward",
# # #     "Maternity Ward"
# # # ]

# # # # Drop duplicates if any
# # # for col in ["Shifted_To", "ShiftedTo"]:
# # #     if col in df.columns:
# # #         df = df.drop(columns=[col])

# # # # Assign new ShiftedTo (Children Ward removed)
# # # df["ShiftedTo"] = [random.choice(shifted_units) for _ in range(len(df))]

# # # # --- Step 5: Replace meaningless 'Comments' column ---
# # # if "Comments" in df.columns:
# # #     meaningful_comments = [
# # #         "Patient stabilized before transport",
# # #         "Ambulance delayed due to traffic congestion",
# # #         "Patient already under treatment upon arrival",
# # #         "Transported patient safely to emergency department",
# # #         "Dispatch confirmed and route cleared",
# # #         "Patient refused hospital transfer",
# # #         "Patient’s family accompanied in ambulance",
# # #         "Critical case prioritized for ICU",
# # #         "Equipment malfunction temporarily resolved",
# # #         "Additional support unit requested on scene",
# # #         "Ambulance diverted to nearest hospital",
# # #         "Patient deceased upon arrival",
# # #         "Case reported to local authorities",
# # #         "Medical team completed assessment on site"
# # #     ]
# # #     df["Comments"] = [random.choice(meaningful_comments) for _ in range(len(df))]

# # # # --- Step 6: Drop irrelevant text columns ---
# # # columns_to_drop = ["EmdRemarks", "CallerType", "TransferType", "Patient_State", "EmdPROQA"]
# # # df = df.drop(columns=[col for col in columns_to_drop if col in df.columns], errors='ignore')

# # # # --- Step 7: Save final cleaned dataset ---
# # # output_path = "synthetic_ambulance_data_ctgan_sindh_final_linked.xlsx"
# # # if os.path.exists(output_path):
# # #     output_path = output_path.replace(".xlsx", "_v2.xlsx")

# # # df.to_excel(output_path, index=False)

# # # print("✅ Final cleaned dataset saved as:", output_path)
# # # print("📍 Linked columns: Address ↔ District ↔ Zone ↔ Region ↔ HospitalName")
# # # print("🏥 ShiftedTo column fixed (Children Ward removed)")





# # import pandas as pd
# # import random
# # import os

# # # --- Step 0: Load your dataset ---
# # input_path = "synthetic_ambulance_data_ctgan_sindh_timefixed.xlsx"
# # df = pd.read_excel(input_path)

# # # --- Step 1: Replace meaningless EmdRemarks with realistic emergency remarks ---
# # remarks_list = [
# #     "Patient experiencing breathing difficulty",
# #     "Chest pain and dizziness reported",
# #     "Unconscious due to road accident",
# #     "Severe abdominal pain complaint",
# #     "Stroke symptoms observed at location",
# #     "High fever and dehydration case",
# #     "Burn injury at home kitchen",
# #     "Traffic accident near main road",
# #     "Patient found unresponsive at residence",
# #     "Fracture suspected during fall"
# # ]
# # df["EmdRemarks"] = [random.choice(remarks_list) for _ in range(len(df))]

# # # --- Step 2: Define Sindh location mapping (Address → Station/District/Zone/Region/Hospitals) ---
# # # NOTE: Stations are chosen to be city-consistent so Address & Station match city.
# # location_map = {
# #     "Karachi": {
# #         "addresses": [
# #             "Gulshan-e-Iqbal, Karachi",
# #             "North Nazimabad, Karachi",
# #             "Clifton Block 7, Karachi",
# #             "Korangi, Karachi",
# #             "Lyari, Karachi"
# #         ],
# #         "stations": [
# #             "Gulshan Police Station",
# #             "North Nazimabad Police Station",
# #             "Clifton Police Station",
# #             "Korangi Police Station",
# #             "Lyari Police Station"
# #         ],
# #         "district": "Karachi District",
# #         "zone": "Karachi Zone",
# #         "region": "Karachi Region",
# #         "hospitals": [
# #             "Jinnah Postgraduate Medical Centre (JPMC), Karachi",
# #             "Civil Hospital Karachi",
# #             "Aga Khan University Hospital, Karachi",
# #             "Indus Hospital, Karachi"
# #         ]
# #     },
# #     "Hyderabad": {
# #         "addresses": [
# #             "Latifabad Unit 6, Hyderabad",
# #             "Qasimabad Phase 2, Hyderabad",
# #             "Gulshan-e-Mineral, Hyderabad"
# #         ],
# #         "stations": [
# #             "Latifabad Police Station",
# #             "Qasimabad Police Station",
# #             "Hyderabad City Police Station"
# #         ],
# #         "district": "Hyderabad District",
# #         "zone": "Hyderabad Zone",
# #         "region": "Hyderabad Region",
# #         "hospitals": [
# #             "Liaquat University Hospital, Hyderabad",
# #             "Hayatabad Hospital, Hyderabad"
# #         ]
# #     },
# #     "Larkana": {
# #         "addresses": ["Shahbaz Town, Larkana", "Larkana City Center"],
# #         "stations": ["Larkana Police Station", "Shahbaz Town Police Station"],
# #         "district": "Larkana District",
# #         "zone": "Larkana Zone",
# #         "region": "Larkana Region",
# #         "hospitals": [
# #             "Chandka Medical College Hospital, Larkana"
# #         ]
# #     },
# #     "Sukkur": {
# #         "addresses": ["New Pind, Sukkur", "Sukkur Cantt"],
# #         "stations": ["Sukkur City Police Station", "Sukkur Cantt Police Station"],
# #         "district": "Sukkur District",
# #         "zone": "Sukkur Zone",
# #         "region": "Sukkur Region",
# #         "hospitals": [
# #             "Ghulam Muhammad Mahar Medical College, Sukkur"
# #         ]
# #     },
# #     "Mirpurkhas": {
# #         "addresses": ["Satellite Town, Mirpurkhas"],
# #         "stations": ["Mirpurkhas Police Station", "Satellite Town Police Post"],
# #         "district": "Mirpurkhas District",
# #         "zone": "Mirpurkhas Zone",
# #         "region": "Mirpurkhas Region",
# #         "hospitals": [
# #             "Civil Hospital, Mirpurkhas"
# #         ]
# #     },
# #     "Nawabshah": {
# #         "addresses": ["Station Road, Nawabshah"],
# #         "stations": ["Nawabshah City Police Station"],
# #         "district": "Shaheed Benazirabad District",
# #         "zone": "Nawabshah Zone",
# #         "region": "Nawabshah Region",
# #         "hospitals": [
# #             "Peoples Medical Hospital, Nawabshah",
# #             "Nawabshah DHQ Hospital"
# #         ]
# #     },
# #     "Thatta": {
# #         "addresses": ["Makli, Thatta", "Thatta City"],
# #         "stations": ["Thatta Police Station", "Makli Police Post"],
# #         "district": "Thatta District",
# #         "zone": "Thatta Zone",
# #         "region": "Thatta Region",
# #         "hospitals": [
# #             "District Headquarters Hospital, Thatta"
# #         ]
# #     },
# #     "Jacobabad": {
# #         "addresses": ["Jacobabad City Center"],
# #         "stations": ["Jacobabad City Police Station"],
# #         "district": "Jacobabad District",
# #         "zone": "Jacobabad Zone",
# #         "region": "Jacobabad Region",
# #         "hospitals": [
# #             "Civil Hospital, Jacobabad"
# #         ]
# #     },
# #     "Khairpur": {
# #         "addresses": ["Khairpur Near University Road", "Khairpur City Market"],
# #         "stations": ["Khairpur City Police Station", "University Road Police Post"],
# #         "district": "Khairpur District",
# #         "zone": "Khairpur Zone",
# #         "region": "Khairpur Region",
# #         "hospitals": [
# #             "Civil Hospital, Khairpur"
# #         ]
# #     },
# #     "Dadu": {
# #         "addresses": ["Dadu City Hospital Area"],
# #         "stations": ["Dadu City Police Station"],
# #         "district": "Dadu District",
# #         "zone": "Dadu Zone",
# #         "region": "Dadu Region",
# #         "hospitals": [
# #             "Civil Hospital, Dadu"
# #         ]
# #     }
# # }

# # # --- Step 3: Generate linked location-based data (Address, Station, District, Zone, Region, HospitalName) ---
# # addresses, stations, districts, zones, regions, hospitals = [], [], [], [], [], []

# # available_cities = list(location_map.keys())

# # for _ in range(len(df)):
# #     city = random.choice(available_cities)
# #     city_data = location_map[city]

# #     addresses.append(random.choice(city_data["addresses"]))
# #     stations.append(random.choice(city_data["stations"]))
# #     districts.append(city_data["district"])
# #     zones.append(city_data["zone"])
# #     regions.append(city_data["region"])
# #     hospitals.append(random.choice(city_data["hospitals"]))

# # # Overwrite / assign consistent columns
# # df["Address"] = addresses
# # df["Station"] = stations
# # df["District"] = districts
# # df["Zone"] = zones
# # df["Region"] = regions
# # df["HospitalName"] = hospitals

# # # --- Step 4: Clean and replace ShiftedTo / Shifted_To column (Children Ward removed, replaced by Emergency Ward) ---
# # shifted_units = [
# #     "Emergency Ward",
# #     "ICU",
# #     "Surgical Ward",
# #     "Cardiology Unit",
# #     "Orthopedic Unit",
# #     "Trauma Center",
# #     "Burn Unit",
# #     "General Ward",
# #     "Maternity Ward"
# # ]

# # # Remove old Shifted_To / ShiftedTo columns if they exist to avoid duplicates
# # for col in ["Shifted_To", "ShiftedTo"]:
# #     if col in df.columns:
# #         df = df.drop(columns=[col])

# # # Assign new ShiftedTo values
# # df["ShiftedTo"] = [random.choice(shifted_units) for _ in range(len(df))]

# # # --- Step 5: Replace meaningless 'Comments' column ---
# # if "Comments" in df.columns:
# #     meaningful_comments = [
# #         "Patient stabilized before transport",
# #         "Ambulance delayed due to traffic congestion",
# #         "Patient already under treatment upon arrival",
# #         "Transported patient safely to emergency department",
# #         "Dispatch confirmed and route cleared",
# #         "Patient refused hospital transfer",
# #         "Patient’s family accompanied in ambulance",
# #         "Critical case prioritized for ICU",
# #         "Equipment malfunction temporarily resolved",
# #         "Additional support unit requested on scene",
# #         "Ambulance diverted to nearest hospital",
# #         "Patient deceased upon arrival",
# #         "Case reported to local authorities",
# #         "Medical team completed assessment on site"
# #     ]
# #     df["Comments"] = [random.choice(meaningful_comments) for _ in range(len(df))]

# # # --- Step 6: Drop irrelevant text columns (if present) ---
# # columns_to_drop = ["EmdRemarks", "CallerType", "TransferType", "Patient_State", "EmdPROQA"]
# # # We already updated EmdRemarks and Comments above; drop Em dPROQA etc if present for prediction
# # df = df.drop(columns=[col for col in columns_to_drop if col in df.columns], errors='ignore')

# # # --- Step 7: Save final cleaned dataset ---
# # output_path = "synthetic_ambulance_data_ctgan_sindh_final_linked_stations.xlsx"
# # if os.path.exists(output_path):
# #     # keep versioning if file already exists
# #     base, ext = os.path.splitext(output_path)
# #     output_path = f"{base}_v2{ext}"

# # df.to_excel(output_path, index=False)

# # print("✅ Final cleaned dataset saved as:", output_path)
# # print("📍 Linked columns now consistent: Address ↔ Station ↔ District ↔ Zone ↔ Region ↔ HospitalName")
# # print("🏥 ShiftedTo column fixed (Children Ward removed; Emergency Ward included)")


# #new coloumn days of week added

# import pandas as pd
# import random
# import os
# from datetime import timedelta
# import numpy as np

# # --- Step 0: Load dataset ---
# input_path = "synthetic_ambulance_data_ctgan_sindh_timefixed.xlsx"
# df = pd.read_excel(input_path)

# # --- Step 1: Random realistic emergency remarks ---
# remarks_list = [
#     "Patient experiencing breathing difficulty",
#     "Chest pain and dizziness reported",
#     "Unconscious due to road accident",
#     "Severe abdominal pain complaint",
#     "Stroke symptoms observed at location",
#     "High fever and dehydration case",
#     "Burn injury at home kitchen",
#     "Traffic accident near main road",
#     "Patient found unresponsive at residence",
#     "Fracture suspected during fall"
# ]
# df["EmdRemarks"] = [random.choice(remarks_list) for _ in range(len(df))]

# # --- Step 2: Sindh location mapping (same as before) ---
# location_map = {
#     "Karachi": {
#         "addresses": [
#             "Gulshan-e-Iqbal, Karachi",
#             "North Nazimabad, Karachi",
#             "Clifton Block 7, Karachi",
#             "Korangi, Karachi",
#             "Lyari, Karachi"
#         ],
#         "stations": [
#             "Gulshan Police Station",
#             "North Nazimabad Police Station",
#             "Clifton Police Station",
#             "Korangi Police Station",
#             "Lyari Police Station"
#         ],
#         "district": "Karachi District",
#         "zone": "Karachi Zone",
#         "region": "Karachi Region",
#         "hospitals": [
#             "Jinnah Postgraduate Medical Centre (JPMC), Karachi",
#             "Civil Hospital Karachi",
#             "Aga Khan University Hospital, Karachi",
#             "Indus Hospital, Karachi"
#         ]
#     },
#     "Hyderabad": {
#         "addresses": [
#             "Latifabad Unit 6, Hyderabad",
#             "Qasimabad Phase 2, Hyderabad",
#             "Gulshan-e-Mineral, Hyderabad"
#         ],
#         "stations": [
#             "Latifabad Police Station",
#             "Qasimabad Police Station",
#             "Hyderabad City Police Station"
#         ],
#         "district": "Hyderabad District",
#         "zone": "Hyderabad Zone",
#         "region": "Hyderabad Region",
#         "hospitals": [
#             "Liaquat University Hospital, Hyderabad",
#             "Hayatabad Hospital, Hyderabad"
#         ]
#     },
#     "Larkana": {
#         "addresses": ["Shahbaz Town, Larkana", "Larkana City Center"],
#         "stations": ["Larkana Police Station", "Shahbaz Town Police Station"],
#         "district": "Larkana District",
#         "zone": "Larkana Zone",
#         "region": "Larkana Region",
#         "hospitals": [
#             "Chandka Medical College Hospital, Larkana"
#         ]
#     },
#     "Sukkur": {
#         "addresses": ["New Pind, Sukkur", "Sukkur Cantt"],
#         "stations": ["Sukkur City Police Station", "Sukkur Cantt Police Station"],
#         "district": "Sukkur District",
#         "zone": "Sukkur Zone",
#         "region": "Sukkur Region",
#         "hospitals": [
#             "Ghulam Muhammad Mahar Medical College, Sukkur"
#         ]
#     },
#     "Mirpurkhas": {
#         "addresses": ["Satellite Town, Mirpurkhas"],
#         "stations": ["Mirpurkhas Police Station", "Satellite Town Police Post"],
#         "district": "Mirpurkhas District",
#         "zone": "Mirpurkhas Zone",
#         "region": "Mirpurkhas Region",
#         "hospitals": [
#             "Civil Hospital, Mirpurkhas"
#         ]
#     },
#     "Nawabshah": {
#         "addresses": ["Station Road, Nawabshah"],
#         "stations": ["Nawabshah City Police Station"],
#         "district": "Shaheed Benazirabad District",
#         "zone": "Nawabshah Zone",
#         "region": "Nawabshah Region",
#         "hospitals": [
#             "Peoples Medical Hospital, Nawabshah",
#             "Nawabshah DHQ Hospital"
#         ]
#     },
#     "Thatta": {
#         "addresses": ["Makli, Thatta", "Thatta City"],
#         "stations": ["Thatta Police Station", "Makli Police Post"],
#         "district": "Thatta District",
#         "zone": "Thatta Zone",
#         "region": "Thatta Region",
#         "hospitals": [
#             "District Headquarters Hospital, Thatta"
#         ]
#     },
#     "Jacobabad": {
#         "addresses": ["Jacobabad City Center"],
#         "stations": ["Jacobabad City Police Station"],
#         "district": "Jacobabad District",
#         "zone": "Jacobabad Zone",
#         "region": "Jacobabad Region",
#         "hospitals": [
#             "Civil Hospital, Jacobabad"
#         ]
#     },
#     "Khairpur": {
#         "addresses": ["Khairpur Near University Road", "Khairpur City Market"],
#         "stations": ["Khairpur City Police Station", "University Road Police Post"],
#         "district": "Khairpur District",
#         "zone": "Khairpur Zone",
#         "region": "Khairpur Region",
#         "hospitals": [
#             "Civil Hospital, Khairpur"
#         ]
#     },
#     "Dadu": {
#         "addresses": ["Dadu City Hospital Area"],
#         "stations": ["Dadu City Police Station"],
#         "district": "Dadu District",
#         "zone": "Dadu Zone",
#         "region": "Dadu Region",
#         "hospitals": [
#             "Civil Hospital, Dadu"
#         ]
#     }
# }

# # --- Step 3: Link consistent location data ---
# addresses, stations, districts, zones, regions, hospitals = [], [], [], [], [], []
# available_cities = list(location_map.keys())

# for _ in range(len(df)):
#     city = random.choice(available_cities)
#     city_data = location_map[city]
#     addresses.append(random.choice(city_data["addresses"]))
#     stations.append(random.choice(city_data["stations"]))
#     districts.append(city_data["district"])
#     zones.append(city_data["zone"])
#     regions.append(city_data["region"])
#     hospitals.append(random.choice(city_data["hospitals"]))

# df["Address"] = addresses
# df["Station"] = stations
# df["District"] = districts
# df["Zone"] = zones
# df["Region"] = regions
# df["HospitalName"] = hospitals

# # --- Step 4: Generate realistic time columns spanning 2021–2024 ---
# def random_datetime(start_year=2021, end_year=2024):
#     start = pd.Timestamp(f"{start_year}-01-01")
#     end = pd.Timestamp(f"{end_year}-12-31 23:59:59")
#     delta = end - start
#     random_seconds = np.random.randint(0, delta.total_seconds())
#     return start + timedelta(seconds=int(random_seconds))

# call_times = [random_datetime() for _ in range(len(df))]
# df["CallDateTime"] = call_times

# # Generate other linked time columns
# assign_offsets = [timedelta(minutes=random.randint(1, 5)) for _ in df.index]
# dispatch_offsets = [timedelta(minutes=random.randint(5, 10)) for _ in df.index]
# attendant_offsets = [timedelta(minutes=random.randint(10, 20)) for _ in df.index]
# patient_offsets = [timedelta(minutes=random.randint(20, 30)) for _ in df.index]
# hospital_offsets = [timedelta(minutes=random.randint(30, 50)) for _ in df.index]

# df["AssignCWODate"] = [t + o for t, o in zip(call_times, assign_offsets)]
# df["AmbulanceDispatchTime"] = [t + o for t, o in zip(call_times, dispatch_offsets)]
# df["ResponseTimeAtttendant"] = [t + o for t, o in zip(call_times, attendant_offsets)]
# df["ResponseTimePatient"] = [t + o for t, o in zip(call_times, patient_offsets)]
# df["HospitalReachedTime"] = [t + o for t, o in zip(call_times, hospital_offsets)]

# # --- Step 5: Add DayOfWeek ---
# df["DayOfWeek"] = df["CallDateTime"].dt.day_name()

# # --- Step 6: ShiftedTo Column ---
# shifted_units = [
#     "Emergency Ward",
#     "ICU",
#     "Surgical Ward",
#     "Cardiology Unit",
#     "Orthopedic Unit",
#     "Trauma Center",
#     "Burn Unit",
#     "General Ward",
#     "Maternity Ward"
# ]
# df["ShiftedTo"] = [random.choice(shifted_units) for _ in range(len(df))]

# # --- Step 7: Replace Comments with meaningful content ---
# if "Comments" in df.columns:
#     meaningful_comments = [
#         "Patient stabilized before transport",
#         "Ambulance delayed due to traffic congestion",
#         "Patient already under treatment upon arrival",
#         "Transported patient safely to emergency department",
#         "Dispatch confirmed and route cleared",
#         "Patient refused hospital transfer",
#         "Patient’s family accompanied in ambulance",
#         "Critical case prioritized for ICU",
#         "Equipment malfunction temporarily resolved",
#         "Additional support unit requested on scene",
#         "Ambulance diverted to nearest hospital",
#         "Patient deceased upon arrival",
#         "Case reported to local authorities",
#         "Medical team completed assessment on site"
#     ]
#     df["Comments"] = [random.choice(meaningful_comments) for _ in range(len(df))]

# # --- Step 8: Drop irrelevant columns ---
# df = df.drop(columns=[c for c in ["EmdRemarks", "CallerType", "TransferType", "Patient_State", "EmdPROQA"] if c in df.columns], errors='ignore')

# # --- Step 9: Save final file ---
# output_path = "synthetic_ambulance_data_ctgan_sindh_final_time_linked.xlsx"
# if os.path.exists(output_path):
#     base, ext = os.path.splitext(output_path)
#     output_path = f"{base}_v2{ext}"

# df.to_excel(output_path, index=False)

# print("✅ Final cleaned dataset saved as:", output_path)
# print("📅 Years covered: 2021–2024 with correct DayOfWeek")
# print("⏰ Time columns logically linked to CallDateTime")
# print("🏥 Locations, zones, and hospitals now consistent")



import pandas as pd
import random
import os
from datetime import timedelta
import numpy as np

# --- Step 0: Load dataset ---
input_path = "synthetic_ambulance_data_ctgan_sindh_timefixed.xlsx"
df = pd.read_excel(input_path)

# --- Step 1: Random realistic emergency remarks ---
remarks_list = [
    "Patient experiencing breathing difficulty",
    "Chest pain and dizziness reported",
    "Unconscious due to road accident",
    "Severe abdominal pain complaint",
    "Stroke symptoms observed at location",
    "High fever and dehydration case",
    "Burn injury at home kitchen",
    "Traffic accident near main road",
    "Patient found unresponsive at residence",
    "Fracture suspected during fall"
]
df["EmdRemarks"] = [random.choice(remarks_list) for _ in range(len(df))]

# --- Step 2: Sindh location mapping (Hyderabad edited) ---
location_map = {
    "Karachi": {
        "addresses": [
            "Gulshan-e-Iqbal, Karachi",
            "North Nazimabad, Karachi",
            "Clifton Block 7, Karachi",
            "Korangi, Karachi",
            "Lyari, Karachi"
        ],
        "stations": [
            "Gulshan Police Station",
            "North Nazimabad Police Station",
            "Clifton Police Station",
            "Korangi Police Station",
            "Lyari Police Station"
        ],
        "district": "Karachi District",
        "zone": "Karachi Zone",
        "region": "Karachi Region",
        "hospitals": [
            "Jinnah Postgraduate Medical Centre (JPMC), Karachi",
            "Civil Hospital Karachi",
            "Aga Khan University Hospital, Karachi",
            "Indus Hospital, Karachi"
        ]
    },
    "Hyderabad": {
        "addresses": [
            "Latifabad Unit 6, Hyderabad",
            "Qasimabad Phase 2, Hyderabad",
            "Gulshan, Hyderabad"  # ✅ changed from "Gulshan-e-Mineral"
        ],
        "stations": [
            "Latifabad Police Station",
            "Qasimabad Police Station",
            "Hyderabad City Police Station"
        ],
        "district": "Hyderabad District",
        "zone": "Hyderabad Zone",
        "region": "Hyderabad Region",
        "hospitals": [
            "Liaquat University Hospital, Hyderabad",
            "Hayatabad Hospital, Hyderabad"
        ]
    },
    "Larkana": {
        "addresses": ["Shahbaz Town, Larkana", "Larkana City Center"],
        "stations": ["Larkana Police Station", "Shahbaz Town Police Station"],
        "district": "Larkana District",
        "zone": "Larkana Zone",
        "region": "Larkana Region",
        "hospitals": ["Chandka Medical College Hospital, Larkana"]
    },
    "Sukkur": {
        "addresses": ["New Pind, Sukkur", "Sukkur Cantt"],
        "stations": ["Sukkur City Police Station", "Sukkur Cantt Police Station"],
        "district": "Sukkur District",
        "zone": "Sukkur Zone",
        "region": "Sukkur Region",
        "hospitals": ["Ghulam Muhammad Mahar Medical College, Sukkur"]
    },
    "Mirpurkhas": {
        "addresses": ["Satellite Town, Mirpurkhas"],
        "stations": ["Mirpurkhas Police Station", "Satellite Town Police Post"],
        "district": "Mirpurkhas District",
        "zone": "Mirpurkhas Zone",
        "region": "Mirpurkhas Region",
        "hospitals": ["Civil Hospital, Mirpurkhas"]
    },
    "Nawabshah": {
        "addresses": ["Station Road, Nawabshah"],
        "stations": ["Nawabshah City Police Station"],
        "district": "Shaheed Benazirabad District",
        "zone": "Nawabshah Zone",
        "region": "Nawabshah Region",
        "hospitals": [
            "Peoples Medical Hospital, Nawabshah",
            "Nawabshah DHQ Hospital"
        ]
    },
    "Thatta": {
        "addresses": ["Makli, Thatta", "Thatta City"],
        "stations": ["Thatta Police Station", "Makli Police Post"],
        "district": "Thatta District",
        "zone": "Thatta Zone",
        "region": "Thatta Region",
        "hospitals": ["District Headquarters Hospital, Thatta"]
    },
    "Jacobabad": {
        "addresses": ["Jacobabad City Center"],
        "stations": ["Jacobabad City Police Station"],
        "district": "Jacobabad District",
        "zone": "Jacobabad Zone",
        "region": "Jacobabad Region",
        "hospitals": ["Civil Hospital, Jacobabad"]
    },
    "Khairpur": {
        "addresses": ["Khairpur Near University Road", "Khairpur City Market"],
        "stations": ["Khairpur City Police Station", "University Road Police Post"],
        "district": "Khairpur District",
        "zone": "Khairpur Zone",
        "region": "Khairpur Region",
        "hospitals": ["Civil Hospital, Khairpur"]
    },
    "Dadu": {
        "addresses": ["Dadu City Hospital Area"],
        "stations": ["Dadu City Police Station"],
        "district": "Dadu District",
        "zone": "Dadu Zone",
        "region": "Dadu Region",
        "hospitals": ["Civil Hospital, Dadu"]
    }
}

# --- Step 3: Link consistent location data ---
addresses, stations, districts, zones, regions, hospitals = [], [], [], [], [], []
available_cities = list(location_map.keys())

for _ in range(len(df)):
    city = random.choice(available_cities)
    city_data = location_map[city]
    addresses.append(random.choice(city_data["addresses"]))
    stations.append(random.choice(city_data["stations"]))
    districts.append(city_data["district"])
    zones.append(city_data["zone"])
    regions.append(city_data["region"])
    hospitals.append(random.choice(city_data["hospitals"]))

df["Address"] = addresses
df["Station"] = stations
df["District"] = districts
df["Zone"] = zones
df["Region"] = regions
df["HospitalName"] = hospitals

# --- Step 4: Generate sequential years (2021 → 2022 → 2023 → 2024) ---
def generate_yearly_datetimes(total_rows, start_year=2021, end_year=2024):
    years = list(range(start_year, end_year + 1))
    n_per_year = total_rows // len(years)
    remaining = total_rows % len(years)

    datetimes = []
    for year in years:
        count = n_per_year + (1 if remaining > 0 else 0)
        if remaining > 0:
            remaining -= 1
        start = pd.Timestamp(f"{year}-01-01")
        end = pd.Timestamp(f"{year}-12-31 23:59:59")
        delta = end - start
        for _ in range(count):
            random_seconds = np.random.randint(0, delta.total_seconds())
            datetimes.append(start + timedelta(seconds=int(random_seconds)))
    return datetimes

call_times = generate_yearly_datetimes(len(df))
df["CallDateTime"] = call_times

# Generate other linked time columns
assign_offsets = [timedelta(minutes=random.randint(1, 5)) for _ in df.index]
dispatch_offsets = [timedelta(minutes=random.randint(5, 10)) for _ in df.index]
attendant_offsets = [timedelta(minutes=random.randint(10, 20)) for _ in df.index]
patient_offsets = [timedelta(minutes=random.randint(20, 30)) for _ in df.index]
hospital_offsets = [timedelta(minutes=random.randint(30, 50)) for _ in df.index]

df["AssignCWODate"] = [t + o for t, o in zip(call_times, assign_offsets)]
df["AmbulanceDispatchTime"] = [t + o for t, o in zip(call_times, dispatch_offsets)]
df["ResponseTimeAtttendant"] = [t + o for t, o in zip(call_times, attendant_offsets)]
df["ResponseTimePatient"] = [t + o for t, o in zip(call_times, patient_offsets)]
df["HospitalReachedTime"] = [t + o for t, o in zip(call_times, hospital_offsets)]

# --- Step 5: Add DayOfWeek ---
df["DayOfWeek"] = df["CallDateTime"].dt.day_name()

# --- Step 6: ShiftedTo Column ---
shifted_units = [
    "Emergency Ward",
    "ICU",
    "Surgical Ward",
    "Cardiology Unit",
    "Orthopedic Unit",
    "Trauma Center",
    "Burn Unit",
    "General Ward",
    "Maternity Ward"
]
df["ShiftedTo"] = [random.choice(shifted_units) for _ in range(len(df))]

# --- Step 7: Replace Comments with meaningful content ---
if "Comments" in df.columns:
    meaningful_comments = [
        "Patient stabilized before transport",
        "Ambulance delayed due to traffic congestion",
        "Patient already under treatment upon arrival",
        "Transported patient safely to emergency department",
        "Dispatch confirmed and route cleared",
        "Patient refused hospital transfer",
        "Patient’s family accompanied in ambulance",
        "Critical case prioritized for ICU",
        "Equipment malfunction temporarily resolved",
        "Additional support unit requested on scene",
        "Ambulance diverted to nearest hospital",
        "Patient deceased upon arrival",
        "Case reported to local authorities",
        "Medical team completed assessment on site"
    ]
    df["Comments"] = [random.choice(meaningful_comments) for _ in range(len(df))]

# --- Step 8: Drop irrelevant columns ---
df = df.drop(columns=[c for c in ["EmdRemarks", "CallerType", "TransferType", "Patient_State", "EmdPROQA"] if c in df.columns], errors='ignore')

# --- Step 9: Save final file ---
output_path = "synthetic_ambulance_data_ctgan_sindh_final_time_linked_seq.xlsx"
if os.path.exists(output_path):
    base, ext = os.path.splitext(output_path)
    output_path = f"{base}_v2{ext}"

df.to_excel(output_path, index=False)

print("✅ Final cleaned dataset saved as:", output_path)
print("📅 Years covered sequentially: 2021 → 2022 → 2023 → 2024")
print("⏰ Time columns logically linked to CallDateTime")
print("🏥 'Gulshan-e-Mineral' replaced with 'Gulshan'")
