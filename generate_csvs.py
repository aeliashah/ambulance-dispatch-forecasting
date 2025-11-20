# # # # # # import pandas as pd
# # # # # # import numpy as np

# # # # # # # ----------------------------
# # # # # # # 1️⃣ Load Raw Data
# # # # # # # ----------------------------
# # # # # # raw = pd.read_excel(r"data/final-2-data.xlsx", parse_dates=[
# # # # # #     'AssignCWODate','AmbulanceDispatchTime','ResponseTimeAtttendant',
# # # # # #     'ResponseTimePatient','HospitalReachedTime'
# # # # # # ])

# # # # # # # ----------------------------
# # # # # # # 2️⃣ dim_date
# # # # # # # ----------------------------
# # # # # # raw['DateOnly'] = raw['AssignCWODate'].dt.date
# # # # # # dim_date = raw[['AssignCWODate']].drop_duplicates().reset_index(drop=True)
# # # # # # dim_date['date_id'] = np.arange(1, len(dim_date)+1)
# # # # # # dim_date['DayOfWeek'] = dim_date['AssignCWODate'].dt.day_name()
# # # # # # dim_date['Month'] = dim_date['AssignCWODate'].dt.month
# # # # # # dim_date['Year'] = dim_date['AssignCWODate'].dt.year
# # # # # # dim_date['IsWeekend'] = dim_date['AssignCWODate'].dt.dayofweek.isin([5,6]).map({True:'Yes', False:'No'})
# # # # # # # Simple Shift example: Morning <12, Afternoon <18, Night >=18
# # # # # # dim_date['Shift'] = pd.cut(dim_date['AssignCWODate'].dt.hour, bins=[-1,11,17,24], labels=['Morning','Afternoon','Night'])

# # # # # # # ----------------------------
# # # # # # # 3️⃣ dim_hospital
# # # # # # # ----------------------------
# # # # # # dim_hospital = raw[['HospitalName']].drop_duplicates().reset_index(drop=True)
# # # # # # dim_hospital['hospital_id'] = np.arange(1, len(dim_hospital)+1)
# # # # # # # Location could be extracted from Address or Region if needed
# # # # # # dim_hospital['Location'] = raw.groupby('HospitalName')['HospitalReachedTime'].first().index
# # # # # # dim_hospital['HospitalType'] = 'Public'  # Placeholder, adjust as needed

# # # # # # # ----------------------------
# # # # # # # 4️⃣ dim_location
# # # # # # # ----------------------------
# # # # # # dim_location = raw[['District','Zone','Region']].drop_duplicates().reset_index(drop=True)
# # # # # # dim_location['zone_id'] = np.arange(1, len(dim_location)+1)

# # # # # # # ----------------------------
# # # # # # # 5️⃣ dim_delay_reason
# # # # # # # ----------------------------
# # # # # # dim_delay_reason = raw[['Delayed_Reason']].drop_duplicates().reset_index(drop=True)
# # # # # # dim_delay_reason['delay_reason_id'] = np.arange(1, len(dim_delay_reason)+1)
# # # # # # # Categorize reasons roughly
# # # # # # def reason_type(x):
# # # # # #     x = str(x).lower()
# # # # # #     if 'traffic' in x:
# # # # # #         return 'Traffic'
# # # # # #     elif 'patient' in x:
# # # # # #         return 'Patient Delay'
# # # # # #     elif 'equipment' in x:
# # # # # #         return 'Equipment'
# # # # # #     elif 'not delayed' in x:
# # # # # #         return 'None'
# # # # # #     else:
# # # # # #         return 'Other'
# # # # # # dim_delay_reason['ReasonType'] = dim_delay_reason['Delayed_Reason'].map(reason_type)

# # # # # # # ----------------------------
# # # # # # # 6️⃣ dim_priority
# # # # # # # ----------------------------
# # # # # # dim_priority = raw[['Priority']].drop_duplicates().reset_index(drop=True)
# # # # # # dim_priority['priority_id'] = np.arange(1, len(dim_priority)+1)
# # # # # # dim_priority = dim_priority.rename(columns={'Priority':'PriorityLevel'})

# # # # # # # ----------------------------
# # # # # # # 7️⃣ dim_complaint
# # # # # # # ----------------------------
# # # # # # dim_complaint = raw[['Chiefcomplaint']].drop_duplicates().reset_index(drop=True)
# # # # # # dim_complaint['complaint_id'] = np.arange(1, len(dim_complaint)+1)
# # # # # # dim_complaint = dim_complaint.rename(columns={'Chiefcomplaint':'ChiefComplaint'})

# # # # # # # ----------------------------
# # # # # # # 8️⃣ fact_ambulance_dispatch
# # # # # # # ----------------------------
# # # # # # fact = raw.copy()

# # # # # # # Map FK IDs
# # # # # # fact = fact.merge(dim_date[['AssignCWODate','date_id']], on='AssignCWODate', how='left')
# # # # # # fact = fact.merge(dim_hospital[['HospitalName','hospital_id']], on='HospitalName', how='left')
# # # # # # fact = fact.merge(dim_location[['District','Zone','Region','zone_id']], on=['District','Zone','Region'], how='left')
# # # # # # fact = fact.merge(dim_delay_reason[['Delayed_Reason','delay_reason_id']], on='Delayed_Reason', how='left')
# # # # # # fact = fact.merge(dim_priority[['PriorityLevel','priority_id']], left_on='Priority', right_on='PriorityLevel', how='left')
# # # # # # fact = fact.merge(dim_complaint[['ChiefComplaint','complaint_id']], left_on='Chiefcomplaint', right_on='ChiefComplaint', how='left')

# # # # # # # Create CallDelayFlag
# # # # # # fact['CallDelayFlag'] = fact['Delayed_Reason'].apply(lambda x: 0 if 'Not Delayed' in str(x) else 1)

# # # # # # # Assign fact_id
# # # # # # fact['fact_id'] = np.arange(1, len(fact)+1)

# # # # # # # Select final columns
# # # # # # fact_final = fact[['fact_id','date_id','AmbulanceDispatchTime','ResponseTimeAtttendant',
# # # # # #                    'ResponseTimePatient','HospitalName','hospital_id','Shifted_To',
# # # # # #                    'delay_reason_id','CallDelayFlag','zone_id','Priority','priority_id',
# # # # # #                    'ChiefComplaint','complaint_id']]

# # # # # # # ----------------------------
# # # # # # # 9️⃣ Save CSVs
# # # # # # # ----------------------------
# # # # # # dim_date.to_csv("dim_date.csv", index=False)
# # # # # # dim_hospital.to_csv("dim_hospital.csv", index=False)
# # # # # # dim_location.to_csv("dim_location.csv", index=False)
# # # # # # dim_delay_reason.to_csv("dim_delay_reason.csv", index=False)
# # # # # # dim_priority.to_csv("dim_priority.csv", index=False)
# # # # # # dim_complaint.to_csv("dim_complaint.csv", index=False)
# # # # # # fact_final.to_csv("fact_ambulance_dispatch.csv", index=False)

# # # # # # print("✅ All CSVs generated successfully!")








# # # # # import pandas as pd

# # # # # # --- Step 1: Load the raw data ---
# # # # # df = pd.read_excel('final-2-data.xlsx')

# # # # # # --- Step 2: Clean and standardize column names ---
# # # # # df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# # # # # # --- Step 3: Create Dimension Tables ---

# # # # # # DimDate
# # # # # df['date'] = pd.to_datetime(df['date'])
# # # # # dim_date = df[['date']].drop_duplicates().reset_index(drop=True)
# # # # # dim_date['date_id'] = dim_date.index + 1
# # # # # dim_date['day'] = dim_date['date'].dt.day
# # # # # dim_date['month'] = dim_date['date'].dt.month
# # # # # dim_date['year'] = dim_date['date'].dt.year
# # # # # dim_date['day_of_week'] = dim_date['date'].dt.day_name()

# # # # # # DimZone
# # # # # dim_zone = df[['zone']].drop_duplicates().reset_index(drop=True)
# # # # # dim_zone['zone_id'] = dim_zone.index + 1

# # # # # # DimReason
# # # # # dim_reason = df[['reason']].drop_duplicates().reset_index(drop=True)
# # # # # dim_reason['reason_id'] = dim_reason.index + 1

# # # # # # DimShift
# # # # # dim_shift = df[['shift']].drop_duplicates().reset_index(drop=True)
# # # # # dim_shift['shift_id'] = dim_shift.index + 1

# # # # # # DimCallerType
# # # # # dim_caller = df[['callertype']].drop_duplicates().reset_index(drop=True)
# # # # # dim_caller['caller_type_id'] = dim_caller.index + 1

# # # # # # --- Step 4: Create Fact Table ---
# # # # # fact = df.merge(dim_date, on='date', how='left') \
# # # # #          .merge(dim_zone, on='zone', how='left') \
# # # # #          .merge(dim_reason, on='reason', how='left') \
# # # # #          .merge(dim_shift, on='shift', how='left') \
# # # # #          .merge(dim_caller, on='callertype', how='left')

# # # # # fact_ambulance = fact[['date_id', 'zone_id', 'reason_id', 'shift_id', 'caller_type_id',
# # # # #                        'delayminutes', 'refusedservice']].copy()

# # # # # fact_ambulance['fact_id'] = range(1, len(fact_ambulance) + 1)

# # # # # # --- Step 5: Save the dimension and fact tables ---
# # # # # dim_date.to_csv('DimDate.csv', index=False)
# # # # # dim_zone.to_csv('DimZone.csv', index=False)
# # # # # dim_reason.to_csv('DimReason.csv', index=False)
# # # # # dim_shift.to_csv('DimShift.csv', index=False)
# # # # # dim_caller.to_csv('DimCallerType.csv', index=False)
# # # # # fact_ambulance.to_csv('FactAmbulance.csv', index=False)

# # # # # print("✅ Data transformed and saved successfully!")





# # # # import pandas as pd

# # # # # --- Step 1: Load the raw data ---
# # # # df = pd.read_excel('final-2-data.xlsx')

# # # # # --- Step 2: Clean and standardize column names ---
# # # # df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# # # # print("✅ Columns in dataset:", df.columns.tolist())

# # # # # --- Step 3: Create Dimension Tables ---

# # # # # 🗓️ DimDate
# # # # df['assigncwodate'] = pd.to_datetime(df['assigncwodate'])
# # # # dim_date = df[['assigncwodate']].drop_duplicates().reset_index(drop=True)
# # # # dim_date['date_id'] = dim_date.index + 1
# # # # dim_date['day'] = dim_date['assigncwodate'].dt.day
# # # # dim_date['month'] = dim_date['assigncwodate'].dt.month
# # # # dim_date['year'] = dim_date['assigncwodate'].dt.year
# # # # dim_date['day_of_week'] = dim_date['assigncwodate'].dt.day_name()
# # # # dim_date['is_weekend'] = dim_date['day_of_week'].isin(['Saturday', 'Sunday']).map({True: 'Yes', False: 'No'})
# # # # dim_date['shift'] = df['dayofweek'].astype(str) if 'dayofweek' in df.columns else 'Unknown'

# # # # # 🏥 DimHospital
# # # # if 'hospitalname' in df.columns:
# # # #     dim_hospital = df[['hospitalname']].drop_duplicates().reset_index(drop=True)
# # # #     dim_hospital['hospital_id'] = dim_hospital.index + 1
# # # #     dim_hospital['hospital_type'] = 'Public'  # placeholder
# # # # else:
# # # #     dim_hospital = pd.DataFrame(columns=['hospital_id', 'hospitalname', 'hospital_type'])

# # # # # 🌍 DimLocation
# # # # if {'district', 'zone', 'region'}.issubset(df.columns):
# # # #     dim_location = df[['district', 'zone', 'region']].drop_duplicates().reset_index(drop=True)
# # # #     dim_location['location_id'] = dim_location.index + 1
# # # # else:
# # # #     dim_location = pd.DataFrame(columns=['location_id', 'district', 'zone', 'region'])

# # # # # ⏱️ DimDelayReason
# # # # if 'delayed_reason' in df.columns:
# # # #     dim_delay_reason = df[['delayed_reason']].drop_duplicates().reset_index(drop=True)
# # # #     dim_delay_reason['delay_reason_id'] = dim_delay_reason.index + 1
# # # #     dim_delay_reason['reason_type'] = dim_delay_reason['delayed_reason'].apply(
# # # #         lambda x: 'Traffic' if 'Traffic' in str(x) else
# # # #                   'Equipment' if 'Equipment' in str(x) else
# # # #                   'Other' if x not in [None, 'Not Delayed'] else 'None'
# # # #     )
# # # # else:
# # # #     dim_delay_reason = pd.DataFrame(columns=['delay_reason_id', 'delayed_reason', 'reason_type'])

# # # # # 🚑 DimPriority
# # # # if 'prioritylevel' in df.columns:
# # # #     dim_priority = df[['prioritylevel']].drop_duplicates().reset_index(drop=True)
# # # #     dim_priority['priority_id'] = dim_priority.index + 1
# # # # else:
# # # #     dim_priority = pd.DataFrame(columns=['priority_id', 'prioritylevel'])

# # # # # 💬 DimComplaint
# # # # if 'chiefcomplaint' in df.columns:
# # # #     dim_complaint = df[['chiefcomplaint']].drop_duplicates().reset_index(drop=True)
# # # #     dim_complaint['complaint_id'] = dim_complaint.index + 1
# # # # else:
# # # #     dim_complaint = pd.DataFrame(columns=['complaint_id', 'chiefcomplaint'])

# # # # # ☎️ DimCallerType
# # # # if 'callertype' in df.columns:
# # # #     dim_caller_type = df[['callertype']].drop_duplicates().reset_index(drop=True)
# # # #     dim_caller_type['caller_type_id'] = dim_caller_type.index + 1
# # # # else:
# # # #     dim_caller_type = pd.DataFrame(columns=['caller_type_id', 'callertype'])

# # # # # 🕐 DimShift
# # # # if 'shifted_to' in df.columns:
# # # #     dim_shift = df[['shifted_to']].drop_duplicates().reset_index(drop=True)
# # # #     dim_shift['shift_id'] = dim_shift.index + 1
# # # # else:
# # # #     dim_shift = pd.DataFrame(columns=['shift_id', 'shifted_to'])

# # # # # 📍 DimZone
# # # # if 'zone' in df.columns:
# # # #     dim_zone = df[['zone']].drop_duplicates().reset_index(drop=True)
# # # #     dim_zone['zone_id'] = dim_zone.index + 1
# # # # else:
# # # #     dim_zone = pd.DataFrame(columns=['zone_id', 'zone'])

# # # # # --- Step 4: Create Fact Table ---
# # # # fact = (
# # # #     df
# # # #     .merge(dim_date, on='assigncwodate', how='left')
# # # #     .merge(dim_hospital, on='hospitalname', how='left')
# # # #     .merge(dim_location, on=['district', 'zone', 'region'], how='left')
# # # #     .merge(dim_delay_reason, on='delayed_reason', how='left')
# # # #     .merge(dim_priority, on='prioritylevel', how='left')
# # # #     .merge(dim_complaint, on='chiefcomplaint', how='left')
# # # #     .merge(dim_caller_type, on='callertype', how='left')
# # # #     .merge(dim_shift, on='shifted_to', how='left')
# # # #     .merge(dim_zone, on='zone', how='left')
# # # # )

# # # # # Only include relevant numeric measures and foreign keys
# # # # fact_ambulance = fact[[
# # # #     'assigncwodate', 'date_id', 'hospital_id', 'location_id', 'delay_reason_id',
# # # #     'priority_id', 'complaint_id', 'caller_type_id', 'shift_id', 'zone_id',
# # # #     'responsetimeatttendant', 'responsetimepatient'
# # # # ]].copy()

# # # # # Add measure: Call Delay Flag
# # # # fact_ambulance['call_delay_flag'] = fact_ambulance['responsetimeatttendant'].apply(lambda x: 1 if x > 15 else 0)
# # # # fact_ambulance['fact_id'] = range(1, len(fact_ambulance) + 1)

# # # # # --- Step 5: Save all CSVs ---
# # # # dim_date.to_csv('dim_date.csv', index=False)
# # # # dim_hospital.to_csv('dim_hospital.csv', index=False)
# # # # dim_location.to_csv('dim_location.csv', index=False)
# # # # dim_delay_reason.to_csv('dim_delay_reason.csv', index=False)
# # # # dim_priority.to_csv('dim_priority.csv', index=False)
# # # # dim_complaint.to_csv('dim_complaint.csv', index=False)
# # # # dim_caller_type.to_csv('dim_caller_type.csv', index=False)
# # # # dim_shift.to_csv('dim_shift.csv', index=False)
# # # # dim_zone.to_csv('dim_zone.csv', index=False)
# # # # fact_ambulance.to_csv('fact_ambulance_dispatch.csv', index=False)

# # # # print("✅ All CSVs generated successfully!")




# # # import pandas as pd

# # # # --- Load dataset ---
# # # df = pd.read_excel('final-2-data.xlsx')
# # # df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# # # print("✅ Columns in dataset:", df.columns.tolist())

# # # # --- DimDate ---
# # # df['assigncwodate'] = pd.to_datetime(df['assigncwodate'])
# # # dim_date = df[['assigncwodate']].drop_duplicates().reset_index(drop=True)
# # # dim_date['date_id'] = dim_date.index + 1
# # # dim_date['day'] = dim_date['assigncwodate'].dt.day
# # # dim_date['month'] = dim_date['assigncwodate'].dt.month
# # # dim_date['year'] = dim_date['assigncwodate'].dt.year
# # # dim_date['day_of_week'] = dim_date['assigncwodate'].dt.day_name()
# # # dim_date['is_weekend'] = dim_date['day_of_week'].isin(['Saturday', 'Sunday']).map({True: 'Yes', False: 'No'})
# # # dim_date['shift'] = pd.cut(dim_date['assigncwodate'].dt.hour,
# # #                            bins=[-1, 6, 14, 22, 24],
# # #                            labels=['Night', 'Morning', 'Afternoon', 'Night'], right=False)

# # # # --- DimHospital ---
# # # if 'hospitalname' in df.columns:
# # #     dim_hospital = df[['hospitalname']].drop_duplicates().reset_index(drop=True)
# # #     dim_hospital['hospital_id'] = dim_hospital.index + 1
# # #     dim_hospital['hospital_type'] = 'Public'
# # # else:
# # #     dim_hospital = pd.DataFrame(columns=['hospital_id', 'hospitalname', 'hospital_type'])

# # # # --- DimLocation (new structure) ---
# # # location_cols = ['address', 'station', 'district', 'zone', 'region', 'locationkey']
# # # available_cols = [col for col in location_cols if col in df.columns]
# # # dim_location = df[available_cols].drop_duplicates().reset_index(drop=True)
# # # dim_location['location_id'] = dim_location.index + 1

# # # # --- DimDelayReason ---
# # # if 'delayed_reason' in df.columns:
# # #     dim_delay_reason = df[['delayed_reason']].drop_duplicates().reset_index(drop=True)
# # #     dim_delay_reason['delay_reason_id'] = dim_delay_reason.index + 1
# # # else:
# # #     dim_delay_reason = pd.DataFrame(columns=['delay_reason_id', 'delayed_reason'])

# # # # --- DimPriority ---
# # # if 'prioritylevel' in df.columns:
# # #     dim_priority = df[['prioritylevel']].drop_duplicates().reset_index(drop=True)
# # #     dim_priority['priority_id'] = dim_priority.index + 1
# # # else:
# # #     dim_priority = pd.DataFrame(columns=['priority_id', 'prioritylevel'])

# # # # --- DimComplaint ---
# # # if 'chiefcomplaint' in df.columns:
# # #     dim_complaint = df[['chiefcomplaint']].drop_duplicates().reset_index(drop=True)
# # #     dim_complaint['complaint_id'] = dim_complaint.index + 1
# # # else:
# # #     dim_complaint = pd.DataFrame(columns=['complaint_id', 'chiefcomplaint'])

# # # # --- Fact Table ---
# # # fact = (
# # #     df
# # #     .merge(dim_date, on='assigncwodate', how='left')
# # #     .merge(dim_hospital, on='hospitalname', how='left')
# # #     .merge(dim_location, on=available_cols, how='left')
# # #     .merge(dim_delay_reason, on='delayed_reason', how='left')
# # #     .merge(dim_priority, on='prioritylevel', how='left')
# # #     .merge(dim_complaint, on='chiefcomplaint', how='left')
# # # )

# # # fact_ambulance = fact[[
# # #     'assigncwodate', 'date_id', 'hospital_id', 'location_id',
# # #     'delay_reason_id', 'priority_id', 'complaint_id',
# # #     'responsetimeatttendant', 'responsetimepatient'
# # # ]].copy()

# # # fact_ambulance['call_delay_flag'] = fact_ambulance['responsetimeatttendant'].apply(lambda x: 1 if x > 15 else 0)
# # # fact_ambulance['fact_id'] = range(1, len(fact_ambulance) + 1)

# # # # --- Save CSVs ---
# # # dim_date.to_csv('dim_date.csv', index=False)
# # # dim_hospital.to_csv('dim_hospital.csv', index=False)
# # # dim_location.to_csv('dim_location.csv', index=False)
# # # dim_delay_reason.to_csv('dim_delay_reason.csv', index=False)
# # # dim_priority.to_csv('dim_priority.csv', index=False)
# # # dim_complaint.to_csv('dim_complaint.csv', index=False)
# # # fact_ambulance.to_csv('fact_ambulance_dispatch.csv', index=False)

# # # print("✅ All CSVs generated successfully!")




# # import pandas as pd

# # # --- Step 1: Load the raw data ---
# # df = pd.read_excel('final-2-data.xlsx')

# # # --- Step 2: Clean and standardize column names ---
# # df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# # print("✅ Columns in dataset:", df.columns.tolist())

# # # --- Step 3: Create Dimension Tables ---

# # # ✅ DimDate
# # df['assigncwodate'] = pd.to_datetime(df['assigncwodate'])
# # dim_date = df[['assigncwodate']].drop_duplicates().reset_index(drop=True)
# # dim_date['date_id'] = dim_date.index + 1
# # dim_date['day'] = dim_date['assigncwodate'].dt.day
# # dim_date['month'] = dim_date['assigncwodate'].dt.month
# # dim_date['year'] = dim_date['assigncwodate'].dt.year
# # dim_date['day_of_week'] = dim_date['assigncwodate'].dt.day_name()
# # dim_date['is_weekend'] = dim_date['day_of_week'].isin(['Saturday', 'Sunday']).astype(int)

# # # 🕓 FIXED: allow repeated shift labels
# # dim_date['shift'] = pd.cut(
# #     dim_date['assigncwodate'].dt.hour,
# #     bins=[-1, 6, 14, 22, 24],
# #     labels=['Night', 'Morning', 'Afternoon', 'Night'],
# #     right=False,
# #     ordered=False
# # )

# # # ✅ DimHospital
# # dim_hospital = df[['hospitalname']].drop_duplicates().reset_index(drop=True)
# # dim_hospital['hospital_id'] = dim_hospital.index + 1
# # dim_hospital['hospital_type'] = dim_hospital['hospitalname'].apply(
# #     lambda x: 'Public' if 'Civil' in str(x) or 'Government' in str(x) else 'Private'
# # )
# # dim_hospital['location'] = None  # can be enriched later

# # # ✅ DimLocation
# # dim_location = df[['address', 'station', 'district', 'zone', 'region']].drop_duplicates().reset_index(drop=True)
# # dim_location['location_id'] = dim_location.index + 1

# # # ✅ DimDelayReason
# # dim_delay = df[['delayed_reason']].drop_duplicates().reset_index(drop=True)
# # dim_delay['delay_reason_id'] = dim_delay.index + 1
# # dim_delay['reason_type'] = dim_delay['delayed_reason'].apply(
# #     lambda x: 'Traffic' if 'traffic' in str(x).lower()
# #     else ('Equipment' if 'equipment' in str(x).lower()
# #     else ('Other' if 'other' in str(x).lower() else 'None'))
# # )

# # # ✅ DimPriority
# # dim_priority = df[['priority']].drop_duplicates().reset_index(drop=True)
# # dim_priority['priority_id'] = dim_priority.index + 1

# # # ✅ DimComplaint
# # dim_complaint = df[['chiefcomplaint']].drop_duplicates().reset_index(drop=True)
# # dim_complaint['complaint_id'] = dim_complaint.index + 1

# # # --- Step 4: Create Fact Table ---
# # fact = (
# #     df.merge(dim_date, on='assigncwodate', how='left')
# #       .merge(dim_hospital, on='hospitalname', how='left')
# #       .merge(dim_location, on=['address', 'station', 'district', 'zone', 'region'], how='left')
# #       .merge(dim_delay, on='delayed_reason', how='left')
# #       .merge(dim_priority, on='priority', how='left')
# #       .merge(dim_complaint, on='chiefcomplaint', how='left')
# # )

# # fact_ambulance = fact[[
# #     'date_id', 'hospital_id', 'location_id', 'delay_reason_id', 'priority_id', 'complaint_id',
# #     'responsetimeatttendant', 'responsetimepatient'
# # ]].copy()

# # fact_ambulance['fact_id'] = range(1, len(fact_ambulance) + 1)
# # fact_ambulance['calldelayflag'] = fact_ambulance['responsetimepatient'].apply(lambda x: 1 if x and x > 10 else 0)

# # # --- Step 5: Save the dimension and fact tables ---
# # dim_date.to_csv('dim_date.csv', index=False)
# # dim_hospital.to_csv('dim_hospital.csv', index=False)
# # dim_location.to_csv('dim_location.csv', index=False)
# # dim_delay.to_csv('dim_delay_reason.csv', index=False)
# # dim_priority.to_csv('dim_priority.csv', index=False)
# # dim_complaint.to_csv('dim_complaint.csv', index=False)
# # fact_ambulance.to_csv('fact_ambulance_dispatch.csv', index=False)

# # print("\n✅ All CSVs generated successfully!")
# # print("📂 Files created:")
# # print(" - dim_date.csv")
# # print(" - dim_hospital.csv")
# # print(" - dim_location.csv")
# # print(" - dim_delay_reason.csv")
# # print(" - dim_priority.csv")
# # print(" - dim_complaint.csv")
# # print(" - fact_ambulance_dispatch.csv")





# import pandas as pd

# # --- Step 1: Load the raw data ---
# df = pd.read_excel('final-2-data.xlsx')

# # --- Step 2: Clean and standardize column names ---
# df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# # --- Step 3: Create consistent columns ---
# # Map your dataset to your friend’s logical fields
# df['date'] = pd.to_datetime(df['assigncwodate'])
# df['reason'] = df['delayed_reason']
# df['delayminutes'] = df['responsetimepatient']
# df['refusedservice'] = 0  # default if not available
# df['callertype'] = df['priority']  # using priority as a proxy
# df['shift'] = pd.cut(
#     df['date'].dt.hour,
#     bins=[-1, 6, 14, 22, 24],
#     labels=['Night', 'Morning', 'Afternoon', 'Night'],
#     ordered=False
# )

# # --- Step 4: Create Dimension Tables ---
# dim_date = df[['date']].drop_duplicates().reset_index(drop=True)
# dim_date['date_id'] = dim_date.index + 1
# dim_date['day'] = dim_date['date'].dt.day
# dim_date['month'] = dim_date['date'].dt.month
# dim_date['year'] = dim_date['date'].dt.year
# dim_date['day_of_week'] = df['date'].dt.day_name()

# dim_zone = df[['zone']].drop_duplicates().reset_index(drop=True)
# dim_zone['zone_id'] = dim_zone.index + 1

# dim_reason = df[['reason']].drop_duplicates().reset_index(drop=True)
# dim_reason['reason_id'] = dim_reason.index + 1

# dim_shift = df[['shift']].drop_duplicates().reset_index(drop=True)
# dim_shift['shift_id'] = dim_shift.index + 1

# dim_caller = df[['callertype']].drop_duplicates().reset_index(drop=True)
# dim_caller['caller_type_id'] = dim_caller.index + 1

# # --- Step 5: Fact Table ---
# fact = (
#     df.merge(dim_date, on='date', how='left')
#       .merge(dim_zone, on='zone', how='left')
#       .merge(dim_reason, on='reason', how='left')
#       .merge(dim_shift, on='shift', how='left')
#       .merge(dim_caller, on='callertype', how='left')
# )

# fact_ambulance = fact[['date_id', 'zone_id', 'reason_id', 'shift_id', 'caller_type_id',
#                        'delayminutes', 'refusedservice']].copy()

# fact_ambulance['fact_id'] = range(1, len(fact_ambulance) + 1)

# # --- Step 6: Save all CSVs ---
# dim_date.to_csv('DimDate.csv', index=False)
# dim_zone.to_csv('DimZone.csv', index=False)
# dim_reason.to_csv('DimReason.csv', index=False)
# dim_shift.to_csv('DimShift.csv', index=False)
# dim_caller.to_csv('DimCallerType.csv', index=False)
# fact_ambulance.to_csv('FactAmbulance.csv', index=False)

# print("✅ Your CSVs generated successfully and match your friend’s structure!")









import pandas as pd

# --- Step 1: Load the raw data ---
df = pd.read_excel('final-2-data_v6.xlsx')

# --- Step 2: Clean and standardize column names ---
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# --- Step 3: Create Dimension Tables ---

# DimDate
df['date'] = pd.to_datetime(df['date'])
dim_date = df[['date']].drop_duplicates().reset_index(drop=True)
dim_date['date_id'] = dim_date.index + 1
dim_date['day'] = dim_date['date'].dt.day
dim_date['month'] = dim_date['date'].dt.month
dim_date['year'] = dim_date['date'].dt.year
dim_date['day_of_week'] = dim_date['date'].dt.day_name()

# DimZone
dim_zone = df[['zone']].drop_duplicates().reset_index(drop=True)
dim_zone['zone_id'] = dim_zone.index + 1

# DimReason
dim_reason = df[['reason']].drop_duplicates().reset_index(drop=True)
dim_reason['reason_id'] = dim_reason.index + 1

# DimShift
dim_shift = df[['shift']].drop_duplicates().reset_index(drop=True)
dim_shift['shift_id'] = dim_shift.index + 1

# DimCallerType
dim_caller = df[['callertype']].drop_duplicates().reset_index(drop=True)
dim_caller['caller_type_id'] = dim_caller.index + 1

# --- Step 4: Create Fact Table ---
fact = df.merge(dim_date, on='date', how='left') \
         .merge(dim_zone, on='zone', how='left') \
         .merge(dim_reason, on='reason', how='left') \
         .merge(dim_shift, on='shift', how='left') \
         .merge(dim_caller, on='callertype', how='left')

fact_ambulance = fact[['date_id', 'zone_id', 'reason_id', 'shift_id', 'caller_type_id',
                       'delayminutes', 'refusedservice']].copy()

fact_ambulance['fact_id'] = range(1, len(fact_ambulance) + 1)

# --- Step 5: Save the dimension and fact tables ---
dim_date.to_csv('DimDate.csv', index=False)
dim_zone.to_csv('DimZone.csv', index=False)
dim_reason.to_csv('DimReason.csv', index=False)
dim_shift.to_csv('DimShift.csv', index=False)
dim_caller.to_csv('DimCallerType.csv', index=False)
fact_ambulance.to_csv('FactAmbulance.csv', index=False)

print("✅ Data transformed and saved successfully!")