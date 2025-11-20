# # Step 1: Install dependencies (Run this only once in Terminal, not inside Python)
# # pip install sdv==1.13.1 pandas openpyxl numpy

# # Step 2: Import libraries
# import pandas as pd
# import random
# from sdv.single_table import CTGANSynthesizer
# from sdv.metadata import SingleTableMetadata

# # Step 3: Load your original ambulance data
# file_path = "cleaned_data_final_python.xlsx"  # Make sure the file is in the same folder
# df = pd.read_excel(file_path)
# print("✅ Original data shape:", df.shape)

# # Step 4: Define table metadata (automatically inferred)
# metadata = SingleTableMetadata()
# metadata.detect_from_dataframe(df)

# # Step 5: Train CTGAN synthesizer
# print("🧠 Training CTGAN model, please wait...")
# synthesizer = CTGANSynthesizer(metadata)
# synthesizer.fit(df)
# print("✅ Model training complete!")

# # Step 6: Generate 80,000 synthetic samples
# synthetic_data = synthesizer.sample(80000)
# print("✅ Synthetic data generated:", synthetic_data.shape)

# # Step 7: Save to Excel
# output_path = "synthetic_ambulance_data_ctgan.xlsx"
# synthetic_data.to_excel(output_path, index=False)
# print(f"💾 Saved synthetic dataset: {output_path}")

# # Step 8: Replace unrealistic locations with Sindh area names
# sindh_areas = [
#     "Karachi", "Hyderabad", "Sukkur", "Larkana", "Mirpurkhas",
#     "Nawabshah", "Badin", "Thatta", "Jacobabad", "Shikarpur",
#     "Khairpur", "Dadu", "Jamshoro", "Umerkot", "Ghotki"
# ]

# # Check if 'City' column exists and fix it
# if 'City' in synthetic_data.columns:
#     synthetic_data['City'] = synthetic_data['City'].apply(
#         lambda x: random.choice(sindh_areas)
#         if not isinstance(x, str) or x.strip().lower() not in [a.lower() for a in sindh_areas]
#         else x
#     )
# else:
#     print("⚠️ 'City' column not found — please rename your location column to 'City' if needed.")

# # Step 9: Save final Sindh-based synthetic dataset
# final_output = "synthetic_ambulance_data_ctgan_sindh.xlsx"
# synthetic_data.to_excel(final_output, index=False)
# print(f"✅ Final Sindh-only dataset saved as: {final_output}")



import pandas as pd
import random
from datetime import timedelta

# Load your synthetic data
df = pd.read_excel("synthetic_ambulance_data_ctgan_sindh.xlsx")

# Check if expected columns exist
time_cols = [
    "CallDateTime", "AssignCWODate", "AmbulanceDispatchTime",
    "ResponseTimeAtttendant", "ResponseTimePatient",
    "HospitalReachedTime"
]

# Convert all to datetime safely
for col in time_cols:
    if col in df.columns:
        df[col] = pd.to_datetime(df[col], errors='coerce')

# Function to repair each row logically
def fix_time_sequence(row):
    # Base call time — if missing, assign a random one
    call_time = row["CallDateTime"]
    if pd.isnull(call_time):
        call_time = pd.Timestamp("2023-01-01") + pd.to_timedelta(random.randint(0, 365*4*24*60), unit='m')

    # Sequential realistic offsets
    assign_time = call_time + timedelta(minutes=random.randint(2, 10))
    dispatch_time = assign_time + timedelta(minutes=random.randint(3, 15))
    attendant_time = dispatch_time + timedelta(minutes=random.randint(5, 20))
    patient_time = attendant_time + timedelta(minutes=random.randint(5, 15))
    hospital_time = patient_time + timedelta(minutes=random.randint(10, 30))

    # Keep all within same date
    same_day = call_time.date()
    assign_time = assign_time.replace(year=call_time.year, month=call_time.month, day=call_time.day)
    dispatch_time = dispatch_time.replace(year=call_time.year, month=call_time.month, day=call_time.day)
    attendant_time = attendant_time.replace(year=call_time.year, month=call_time.month, day=call_time.day)
    patient_time = patient_time.replace(year=call_time.year, month=call_time.month, day=call_time.day)
    hospital_time = hospital_time.replace(year=call_time.year, month=call_time.month, day=call_time.day)

    # Assign back
    row["CallDateTime"] = call_time
    row["AssignCWODate"] = assign_time
    row["AmbulanceDispatchTime"] = dispatch_time
    row["ResponseTimeAtttendant"] = attendant_time
    row["ResponseTimePatient"] = patient_time
    row["HospitalReachedTime"] = hospital_time
    return row

# Apply fix
df = df.apply(fix_time_sequence, axis=1)

# Save new cleaned data
df.to_excel("synthetic_ambulance_data_ctgan_sindh_timefixed.xlsx", index=False)

print("✅ Fixed all time sequences and saved to synthetic_ambulance_data_ctgan_sindh_timefixed.xlsx")
