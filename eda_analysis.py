# # # # # # # # # # # src/eda_analysis.py
# # # # # # # # # # import pandas as pd
# # # # # # # # # # import matplotlib.pyplot as plt
# # # # # # # # # # import seaborn as sns
# # # # # # # # # # import os

# # # # # # # # # # # ✅ Step 1: Load the cleaned dataset
# # # # # # # # # # file_path = os.path.join(os.path.dirname(__file__), "../data/cleaned_data_final_python.xlsx")
# # # # # # # # # # df = pd.read_csv(file_path)

# # # # # # # # # # # ✅ Step 2: Basic info about dataset
# # # # # # # # # # print("Shape of data:", df.shape)
# # # # # # # # # # print("\nColumn names:", df.columns.tolist())
# # # # # # # # # # print("\nMissing values:\n", df.isnull().sum())

# # # # # # # # # # # ✅ Step 3: Basic descriptive stats
# # # # # # # # # # print("\nDescriptive Statistics:\n", df.describe(include='all'))

# # # # # # # # # # # ✅ Step 4: Plot settings
# # # # # # # # # # sns.set(style="whitegrid")
# # # # # # # # # # plt.rcParams['figure.figsize'] = (10, 6)

# # # # # # # # # # # ✅ Step 5: Zone-wise Dispatch Delay
# # # # # # # # # # if 'Zone' in df.columns and 'DispatchDelay' in df.columns:
# # # # # # # # # #     plt.figure()
# # # # # # # # # #     sns.boxplot(x='Zone', y='DispatchDelay', data=df)
# # # # # # # # # #     plt.title('Dispatch Delay by Zone')
# # # # # # # # # #     plt.xticks(rotation=45)
# # # # # # # # # #     plt.tight_layout()
# # # # # # # # # #     plt.show()

# # # # # # # # # # # ✅ Step 6: Travel Delay by Shift
# # # # # # # # # # if 'Shift' in df.columns and 'TravelDelay' in df.columns:
# # # # # # # # # #     plt.figure()
# # # # # # # # # #     sns.barplot(x='Shift', y='TravelDelay', data=df, estimator='mean')
# # # # # # # # # #     plt.title('Average Travel Delay by Shift')
# # # # # # # # # #     plt.tight_layout()
# # # # # # # # # #     plt.show()

# # # # # # # # # # # ✅ Step 7: Chief Complaints Frequency
# # # # # # # # # # if 'Chiefcomplaint' in df.columns:
# # # # # # # # # #     plt.figure()
# # # # # # # # # #     df['Chiefcomplaint'].value_counts().head(10).plot(kind='barh', color='teal')
# # # # # # # # # #     plt.title('Top 10 Chief Complaints')
# # # # # # # # # #     plt.xlabel('Count')
# # # # # # # # # #     plt.ylabel('Chief Complaint')
# # # # # # # # # #     plt.tight_layout()
# # # # # # # # # #     plt.show()

# # # # # # # # # # # ✅ Step 8: Priority Level Distribution
# # # # # # # # # # if 'Priority' in df.columns:
# # # # # # # # # #     plt.figure()
# # # # # # # # # #     sns.countplot(x='Priority', data=df, palette='coolwarm')
# # # # # # # # # #     plt.title('Distribution of Priority Levels')
# # # # # # # # # #     plt.tight_layout()
# # # # # # # # # #     plt.show()

# # # # # # # # # # # ✅ Step 9: Refused Services by Zone
# # # # # # # # # # if 'Refused' in df.columns and 'Zone' in df.columns:
# # # # # # # # # #     plt.figure()
# # # # # # # # # #     refused_data = df[df['Refused'] == 1]  # assuming 1 = refused
# # # # # # # # # #     sns.countplot(x='Zone', data=refused_data, order=df['Zone'].value_counts().index)
# # # # # # # # # #     plt.title('Refused Services per Zone')
# # # # # # # # # #     plt.xticks(rotation=45)
# # # # # # # # # #     plt.tight_layout()
# # # # # # # # # #     plt.show()

# # # # # # # # # # print("\n✅ EDA completed successfully!")
# # # # # # # # # # src/eda_analysis.py
# # # # # # # # # import pandas as pd
# # # # # # # # # import matplotlib.pyplot as plt
# # # # # # # # # import seaborn as sns
# # # # # # # # # import os

# # # # # # # # # # ✅ Step 1: Load the cleaned Excel dataset
# # # # # # # # # file_path = os.path.join(os.path.dirname(__file__), "../data/cleaned_data_final_python.xlsx")
# # # # # # # # # df = pd.read_excel(file_path)

# # # # # # # # # # ✅ Step 2: Basic info about dataset
# # # # # # # # # print("Shape of data:", df.shape)
# # # # # # # # # print("\nColumn names:", df.columns.tolist())
# # # # # # # # # print("\nMissing values:\n", df.isnull().sum())

# # # # # # # # # # ✅ Step 3: Basic descriptive stats
# # # # # # # # # print("\nDescriptive Statistics:\n", df.describe(include='all'))

# # # # # # # # # # ✅ Step 4: Plot settings
# # # # # # # # # sns.set(style="whitegrid")
# # # # # # # # # plt.rcParams['figure.figsize'] = (10, 6)

# # # # # # # # # # ✅ Step 5: Zone-wise Dispatch Delay
# # # # # # # # # if 'Zone' in df.columns and 'DispatchDelay' in df.columns:
# # # # # # # # #     plt.figure()
# # # # # # # # #     sns.boxplot(x='Zone', y='DispatchDelay', data=df)
# # # # # # # # #     plt.title('Dispatch Delay by Zone')
# # # # # # # # #     plt.xticks(rotation=45)
# # # # # # # # #     plt.tight_layout()
# # # # # # # # #     plt.show()

# # # # # # # # # # ✅ Step 6: Travel Delay by Shift
# # # # # # # # # if 'Shift' in df.columns and 'TravelDelay' in df.columns:
# # # # # # # # #     plt.figure()
# # # # # # # # #     sns.barplot(x='Shift', y='TravelDelay', data=df, estimator='mean')
# # # # # # # # #     plt.title('Average Travel Delay by Shift')
# # # # # # # # #     plt.tight_layout()
# # # # # # # # #     plt.show()

# # # # # # # # # # ✅ Step 7: Chief Complaints Frequency
# # # # # # # # # if 'Chiefcomplaint' in df.columns:
# # # # # # # # #     plt.figure()
# # # # # # # # #     df['Chiefcomplaint'].value_counts().head(10).plot(kind='barh', color='teal')
# # # # # # # # #     plt.title('Top 10 Chief Complaints')
# # # # # # # # #     plt.xlabel('Count')
# # # # # # # # #     plt.ylabel('Chief Complaint')
# # # # # # # # #     plt.tight_layout()
# # # # # # # # #     plt.show()

# # # # # # # # # # ✅ Step 8: Priority Level Distribution
# # # # # # # # # if 'Priority' in df.columns:
# # # # # # # # #     plt.figure()
# # # # # # # # #     sns.countplot(x='Priority', data=df, palette='coolwarm')
# # # # # # # # #     plt.title('Distribution of Priority Levels')
# # # # # # # # #     plt.tight_layout()
# # # # # # # # #     plt.show()

# # # # # # # # # # ✅ Step 9: Refused Services by Zone
# # # # # # # # # if 'Refused' in df.columns and 'Zone' in df.columns:
# # # # # # # # #     plt.figure()
# # # # # # # # #     refused_data = df[df['Refused'] == 1]  # assuming 1 = refused
# # # # # # # # #     sns.countplot(x='Zone', data=refused_data, order=df['Zone'].value_counts().index)
# # # # # # # # #     plt.title('Refused Services per Zone')
# # # # # # # # #     plt.xticks(rotation=45)
# # # # # # # # #     plt.tight_layout()
# # # # # # # # #     plt.show()

# # # # # # # # # print("\n✅ EDA completed successfully!")


# # # # # # # # # src/eda_analysis.py
# # # # # # # # import os
# # # # # # # # import pandas as pd
# # # # # # # # import matplotlib.pyplot as plt
# # # # # # # # import seaborn as sns

# # # # # # # # # === 1️⃣ Load cleaned dataset ===
# # # # # # # # input_path = "synthetic_ambulance_data_ctgan_sindh_realistic.xlsx"  # update if different
# # # # # # # # df = pd.read_excel(input_path)

# # # # # # # # # === 2️⃣ Make sure output folder exists ===
# # # # # # # # output_dir = "eda_outputs"
# # # # # # # # os.makedirs(output_dir, exist_ok=True)

# # # # # # # # # === 3️⃣ Basic preprocessing ===
# # # # # # # # # Standardize column names
# # # # # # # # df.columns = df.columns.str.strip().str.replace(" ", "_")

# # # # # # # # # Extract time features if timestamp exists
# # # # # # # # if 'Call_Time' in df.columns:
# # # # # # # #     df['Call_Time'] = pd.to_datetime(df['Call_Time'], errors='coerce')
# # # # # # # #     df['CallHour'] = df['Call_Time'].dt.hour
# # # # # # # #     df['CallDayOfWeek'] = df['Call_Time'].dt.day_name()
# # # # # # # #     df['CallMonth'] = df['Call_Time'].dt.month_name()

# # # # # # # # # === 4️⃣ Summary metrics ===
# # # # # # # # summary_metrics = {
# # # # # # # #     "total_calls": len(df),
# # # # # # # #     "total_delayed": (df['Delayed_Reason'] != "Not Delayed").sum() if 'Delayed_Reason' in df else 0,
# # # # # # # #     "total_refused": df['Comments'].str.contains("refus", case=False, na=False).sum(),
# # # # # # # #     "unique_zones": df['Zone'].nunique() if 'Zone' in df else 0,
# # # # # # # #     "unique_complaints": df['Chief_Complaint'].nunique() if 'Chief_Complaint' in df else 0
# # # # # # # # }
# # # # # # # # pd.DataFrame([summary_metrics]).to_csv(f"{output_dir}/summary_metrics.csv", index=False)

# # # # # # # # # === 5️⃣ Caller type distribution ===
# # # # # # # # if 'Caller_Type' in df.columns:
# # # # # # # #     caller_counts = df['Caller_Type'].value_counts().reset_index()
# # # # # # # #     caller_counts.columns = ['Caller_Type', 'Count']
# # # # # # # #     caller_counts.to_csv(f"{output_dir}/caller_type_distribution.csv", index=False)

# # # # # # # #     plt.figure(figsize=(6,4))
# # # # # # # #     sns.barplot(data=caller_counts, x='Caller_Type', y='Count', palette='coolwarm')
# # # # # # # #     plt.title("Caller Type Distribution")
# # # # # # # #     plt.tight_layout()
# # # # # # # #     plt.savefig(f"{output_dir}/caller_type_distribution.png")
# # # # # # # #     plt.close()

# # # # # # # # # === 6️⃣ Delay analysis by Zone ===
# # # # # # # # if 'Zone' in df.columns and 'Delayed_Reason' in df.columns:
# # # # # # # #     df['IsDelayed'] = df['Delayed_Reason'] != "Not Delayed"
# # # # # # # #     delay_zone = df.groupby('Zone')['IsDelayed'].sum().reset_index()
# # # # # # # #     delay_zone.to_csv(f"{output_dir}/delay_by_zone.csv", index=False)

# # # # # # # #     plt.figure(figsize=(10,4))
# # # # # # # #     sns.barplot(data=delay_zone, x='Zone', y='IsDelayed', palette='viridis')
# # # # # # # #     plt.title("Delayed Calls by Zone")
# # # # # # # #     plt.xticks(rotation=45)
# # # # # # # #     plt.tight_layout()
# # # # # # # #     plt.savefig(f"{output_dir}/delays_by_zone.png")
# # # # # # # #     plt.close()

# # # # # # # # # === 7️⃣ Delay reasons frequency ===
# # # # # # # # if 'Delayed_Reason' in df.columns:
# # # # # # # #     delay_reason = df['Delayed_Reason'].value_counts().reset_index()
# # # # # # # #     delay_reason.columns = ['Delayed_Reason', 'Count']
# # # # # # # #     delay_reason.to_csv(f"{output_dir}/delay_by_reason.csv", index=False)

# # # # # # # # # === 8️⃣ Refused calls by Zone / District ===
# # # # # # # # for col in ['Zone', 'District']:
# # # # # # # #     if col in df.columns:
# # # # # # # #         refused = df[df['Comments'].str.contains("refus", case=False, na=False)]
# # # # # # # #         if not refused.empty:
# # # # # # # #             refused_count = refused[col].value_counts().reset_index()
# # # # # # # #             refused_count.columns = [col, 'Refused_Count']
# # # # # # # #             refused_count.to_csv(f"{output_dir}/refused_by_{col.lower()}.csv", index=False)

# # # # # # # # # === 9️⃣ Chief complaint frequency ===
# # # # # # # # if 'Chief_Complaint' in df.columns:
# # # # # # # #     top_complaints = df['Chief_Complaint'].value_counts().head(10).reset_index()
# # # # # # # #     top_complaints.columns = ['Chief_Complaint', 'Count']
# # # # # # # #     top_complaints.to_csv(f"{output_dir}/top_complaints_overall.csv", index=False)

# # # # # # # #     plt.figure(figsize=(10,4))
# # # # # # # #     sns.barplot(data=top_complaints, x='Chief_Complaint', y='Count', palette='crest')
# # # # # # # #     plt.title("Top 10 Chief Complaints")
# # # # # # # #     plt.xticks(rotation=45, ha='right')
# # # # # # # #     plt.tight_layout()
# # # # # # # #     plt.savefig(f"{output_dir}/top10_chief_complaints.png")
# # # # # # # #     plt.close()

# # # # # # # # # === 🔟 Trends by Month / Day ===
# # # # # # # # if 'CallMonth' in df.columns:
# # # # # # # #     month_complaint = df.groupby('CallMonth')['Chief_Complaint'].count().reset_index()
# # # # # # # #     month_complaint.columns = ['Month', 'Complaint_Count']
# # # # # # # #     month_complaint.to_csv(f"{output_dir}/complaint_by_month.csv", index=False)

# # # # # # # # if 'CallDayOfWeek' in df.columns:
# # # # # # # #     day_complaint = df.groupby('CallDayOfWeek')['Chief_Complaint'].count().reset_index()
# # # # # # # #     day_complaint.columns = ['Day', 'Complaint_Count']
# # # # # # # #     day_complaint.to_csv(f"{output_dir}/complaint_by_day.csv", index=False)

# # # # # # # # # === 11️⃣ Zone-Hour Heatmap (Demand pattern) ===
# # # # # # # # if 'Zone' in df.columns and 'CallHour' in df.columns:
# # # # # # # #     pivot_zone_hour = df.pivot_table(index='Zone', columns='CallHour', values='Chief_Complaint', aggfunc='count', fill_value=0)
# # # # # # # #     pivot_zone_hour.to_csv(f"{output_dir}/pivot_zone_hour.csv")

# # # # # # # #     plt.figure(figsize=(12,6))
# # # # # # # #     sns.heatmap(pivot_zone_hour, cmap='YlOrRd')
# # # # # # # #     plt.title("Calls per Zone per Hour")
# # # # # # # #     plt.tight_layout()
# # # # # # # #     plt.savefig(f"{output_dir}/heatmap_zone_hour.png")
# # # # # # # #     plt.close()

# # # # # # # # print("✅ EDA complete! All results saved in:", os.path.abspath(output_dir))



# # # # # # # import pandas as pd
# # # # # # # import matplotlib.pyplot as plt
# # # # # # # import seaborn as sns
# # # # # # # import os

# # # # # # # # ===============================
# # # # # # # # 📂 Load Dataset
# # # # # # # # ===============================
# # # # # # # file_path = "synthetic_ambulance_data_ctgan_sindh_final_v2-END.xlsx"
# # # # # # # os.makedirs("output", exist_ok=True)

# # # # # # # # Load Excel
# # # # # # # df = pd.read_excel(file_path)
# # # # # # # print("✅ Data Loaded Successfully!\n")

# # # # # # # # ===============================
# # # # # # # # 🔍 Column Setup (based on your dataset)
# # # # # # # # ===============================
# # # # # # # time_col = 'CallDateTime'
# # # # # # # complaint_col = 'Chiefcomplaint'
# # # # # # # zone_col = 'Zone'
# # # # # # # delay_reason_col = 'Delayed_Reason'

# # # # # # # # ===============================
# # # # # # # # ⏰ Convert Time Column
# # # # # # # # ===============================
# # # # # # # df[time_col] = pd.to_datetime(df[time_col], errors='coerce')
# # # # # # # df['CallDayOfWeek'] = df[time_col].dt.day_name()
# # # # # # # df['CallHour'] = df[time_col].dt.hour

# # # # # # # print(f"⏰ Using time column: {time_col}")
# # # # # # # print(f"💬 Using complaint column: {complaint_col}\n")

# # # # # # # # ===============================
# # # # # # # # 📊 Basic Dataset Overview
# # # # # # # # ===============================
# # # # # # # print("📋 Columns:\n", df.columns.tolist(), "\n")
# # # # # # # print("📈 Dataset Shape:", df.shape)
# # # # # # # print("\n📊 Missing Values:\n", df.isnull().sum())
# # # # # # # print("\n📊 Data Types:\n", df.dtypes)

# # # # # # # # ===============================
# # # # # # # # 🚑 1. Complaint Frequency
# # # # # # # # ===============================
# # # # # # # plt.figure(figsize=(10, 4))
# # # # # # # complaint_count = df[complaint_col].value_counts().reset_index()
# # # # # # # complaint_count.columns = [complaint_col, 'Count']
# # # # # # # sns.barplot(data=complaint_count.head(10), x=complaint_col, y='Count', palette='viridis')
# # # # # # # plt.title("Top 10 Chief Complaints")
# # # # # # # plt.xticks(rotation=45)
# # # # # # # plt.tight_layout()
# # # # # # # plt.savefig("output/eda_top_complaints.png")
# # # # # # # print("📈 Saved: output/eda_top_complaints.png")

# # # # # # # # ===============================
# # # # # # # # 🌍 2. Zone-wise Complaint Count
# # # # # # # # ===============================
# # # # # # # if zone_col in df.columns:
# # # # # # #     plt.figure(figsize=(8, 4))
# # # # # # #     zone_complaints = df.groupby(zone_col)[complaint_col].count().reset_index()
# # # # # # #     zone_complaints.columns = [zone_col, 'Count']
# # # # # # #     sns.barplot(data=zone_complaints, x=zone_col, y='Count', palette='coolwarm')
# # # # # # #     plt.title("Complaints by Zone")
# # # # # # #     plt.tight_layout()
# # # # # # #     plt.savefig("output/eda_zone_complaints.png")
# # # # # # #     print("📈 Saved: output/eda_zone_complaints.png")

# # # # # # # # ===============================
# # # # # # # # ⏱️ 3. Delayed Reasons
# # # # # # # # ===============================
# # # # # # # if delay_reason_col in df.columns:
# # # # # # #     plt.figure(figsize=(10, 4))
# # # # # # #     delay_counts = df[delay_reason_col].value_counts().reset_index()
# # # # # # #     delay_counts.columns = [delay_reason_col, 'Count']
# # # # # # #     sns.barplot(data=delay_counts.head(10), x=delay_reason_col, y='Count', palette='magma')
# # # # # # #     plt.title("Top 10 Delay Reasons")
# # # # # # #     plt.xticks(rotation=45)
# # # # # # #     plt.tight_layout()
# # # # # # #     plt.savefig("output/eda_delay_reasons.png")
# # # # # # #     print("📈 Saved: output/eda_delay_reasons.png")

# # # # # # # # ===============================
# # # # # # # # 🕒 4. Hourly Call Distribution
# # # # # # # # ===============================
# # # # # # # plt.figure(figsize=(8, 4))
# # # # # # # sns.histplot(df['CallHour'].dropna(), bins=24, kde=True)
# # # # # # # plt.title("Calls by Hour of the Day")
# # # # # # # plt.xlabel("Hour")
# # # # # # # plt.ylabel("Number of Calls")
# # # # # # # plt.tight_layout()
# # # # # # # plt.savefig("output/eda_hourly_calls.png")
# # # # # # # print("📈 Saved: output/eda_hourly_calls.png")

# # # # # # # # ===============================
# # # # # # # # 📅 5. Day of Week Analysis
# # # # # # # # ===============================
# # # # # # # plt.figure(figsize=(8, 4))
# # # # # # # day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
# # # # # # # sns.countplot(data=df, x='CallDayOfWeek', order=day_order, palette='Set2')
# # # # # # # plt.title("Call Volume by Day of Week")
# # # # # # # plt.xticks(rotation=45)
# # # # # # # plt.tight_layout()
# # # # # # # plt.savefig("output/eda_calls_by_day.png")
# # # # # # # print("📈 Saved: output/eda_calls_by_day.png")

# # # # # # # # ===============================
# # # # # # # # ✅ Summary
# # # # # # # # ===============================
# # # # # # # print("\n✅ EDA Completed Successfully!")
# # # # # # # print("Top 5 Chief Complaints:\n", complaint_count.head())
# # # # # # # print("\nTop 5 Delay Reasons:\n", delay_counts.head() if delay_reason_col in df.columns else "N/A")



# # # # # # import pandas as pd
# # # # # # import matplotlib.pyplot as plt
# # # # # # import seaborn as sns
# # # # # # import os

# # # # # # # ===============================
# # # # # # # 📂 Load Dataset
# # # # # # # ===============================
# # # # # # file_path = "synthetic_ambulance_data_ctgan_sindh_final_v2-END.xlsx"
# # # # # # os.makedirs("output", exist_ok=True)

# # # # # # # Load Excel
# # # # # # df = pd.read_excel(file_path)
# # # # # # print("✅ Data Loaded Successfully!\n")

# # # # # # # ===============================
# # # # # # # 🔍 Column Setup (based on your dataset)
# # # # # # # ===============================
# # # # # # time_col = 'CallDateTime'
# # # # # # complaint_col = 'Chiefcomplaint'
# # # # # # zone_col = 'Zone'
# # # # # # delay_reason_col = 'Delayed_Reason'

# # # # # # # ===============================
# # # # # # # ⏰ Convert Time Column
# # # # # # # ===============================
# # # # # # df[time_col] = pd.to_datetime(df[time_col], errors='coerce')
# # # # # # df['CallDayOfWeek'] = df[time_col].dt.day_name()
# # # # # # df['CallHour'] = df[time_col].dt.hour

# # # # # # print(f"⏰ Using time column: {time_col}")
# # # # # # print(f"💬 Using complaint column: {complaint_col}\n")

# # # # # # # ===============================
# # # # # # # 📊 Basic Dataset Overview
# # # # # # # ===============================
# # # # # # print("📋 Columns:\n", df.columns.tolist(), "\n")
# # # # # # print("📈 Dataset Shape:", df.shape)
# # # # # # print("\n📊 Missing Values:\n", df.isnull().sum())

# # # # # # # Create ExcelWriter for summaries
# # # # # # excel_summary_path = "output/eda_summary_data.xlsx"
# # # # # # writer = pd.ExcelWriter(excel_summary_path, engine='openpyxl')

# # # # # # # ===============================
# # # # # # # 🚑 1. Complaint Frequency
# # # # # # # ===============================
# # # # # # plt.figure(figsize=(10, 4))
# # # # # # complaint_count = df[complaint_col].value_counts().reset_index()
# # # # # # complaint_count.columns = [complaint_col, 'Count']
# # # # # # sns.barplot(data=complaint_count.head(10), x=complaint_col, y='Count', palette='viridis')
# # # # # # plt.title("Top 10 Chief Complaints")
# # # # # # plt.xticks(rotation=45)
# # # # # # plt.tight_layout()
# # # # # # plt.savefig("output/eda_top_complaints.png")
# # # # # # complaint_count.to_excel(writer, sheet_name="Top_Complaints", index=False)
# # # # # # print("📈 Saved: output/eda_top_complaints.png & Excel sheet Top_Complaints")

# # # # # # # ===============================
# # # # # # # 🌍 2. Zone-wise Complaint Count
# # # # # # # ===============================
# # # # # # if zone_col in df.columns:
# # # # # #     plt.figure(figsize=(8, 4))
# # # # # #     zone_complaints = df.groupby(zone_col)[complaint_col].count().reset_index()
# # # # # #     zone_complaints.columns = [zone_col, 'Count']
# # # # # #     sns.barplot(data=zone_complaints, x=zone_col, y='Count', palette='coolwarm')
# # # # # #     plt.title("Complaints by Zone")
# # # # # #     plt.tight_layout()
# # # # # #     plt.savefig("output/eda_zone_complaints.png")
# # # # # #     zone_complaints.to_excel(writer, sheet_name="Zone_Complaints", index=False)
# # # # # #     print("📈 Saved: output/eda_zone_complaints.png & Excel sheet Zone_Complaints")

# # # # # # # ===============================
# # # # # # # ⏱️ 3. Delayed Reasons
# # # # # # # ===============================
# # # # # # if delay_reason_col in df.columns:
# # # # # #     plt.figure(figsize=(10, 4))
# # # # # #     delay_counts = df[delay_reason_col].value_counts().reset_index()
# # # # # #     delay_counts.columns = [delay_reason_col, 'Count']
# # # # # #     sns.barplot(data=delay_counts.head(10), x=delay_reason_col, y='Count', palette='magma')
# # # # # #     plt.title("Top 10 Delay Reasons")
# # # # # #     plt.xticks(rotation=45)
# # # # # #     plt.tight_layout()
# # # # # #     plt.savefig("output/eda_delay_reasons.png")
# # # # # #     delay_counts.to_excel(writer, sheet_name="Delay_Reasons", index=False)
# # # # # #     print("📈 Saved: output/eda_delay_reasons.png & Excel sheet Delay_Reasons")

# # # # # # # ===============================
# # # # # # # 🕒 4. Hourly Call Distribution
# # # # # # # ===============================
# # # # # # plt.figure(figsize=(8, 4))
# # # # # # hourly_calls = df['CallHour'].value_counts().sort_index().reset_index()
# # # # # # hourly_calls.columns = ['Hour', 'Call_Count']
# # # # # # sns.barplot(data=hourly_calls, x='Hour', y='Call_Count', palette='crest')
# # # # # # plt.title("Calls by Hour of the Day")
# # # # # # plt.xlabel("Hour")
# # # # # # plt.ylabel("Number of Calls")
# # # # # # plt.tight_layout()
# # # # # # plt.savefig("output/eda_hourly_calls.png")
# # # # # # hourly_calls.to_excel(writer, sheet_name="Hourly_Calls", index=False)
# # # # # # print("📈 Saved: output/eda_hourly_calls.png & Excel sheet Hourly_Calls")

# # # # # # # ===============================
# # # # # # # 📅 5. Day of Week Analysis
# # # # # # # ===============================
# # # # # # plt.figure(figsize=(8, 4))
# # # # # # day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
# # # # # # daywise_calls = df['CallDayOfWeek'].value_counts().reindex(day_order).reset_index()
# # # # # # daywise_calls.columns = ['Day', 'Call_Count']
# # # # # # sns.barplot(data=daywise_calls, x='Day', y='Call_Count', palette='Set2')
# # # # # # plt.title("Call Volume by Day of Week")
# # # # # # plt.xticks(rotation=45)
# # # # # # plt.tight_layout()
# # # # # # plt.savefig("output/eda_calls_by_day.png")
# # # # # # daywise_calls.to_excel(writer, sheet_name="Daywise_Calls", index=False)
# # # # # # print("📈 Saved: output/eda_calls_by_day.png & Excel sheet Daywise_Calls")

# # # # # # # ===============================
# # # # # # # ✅ Save all Excel sheets
# # # # # # # ===============================
# # # # # # writer.close()

# # # # # # # ===============================
# # # # # # # ✅ Summary
# # # # # # # ===============================
# # # # # # print("\n✅ EDA Completed Successfully!")
# # # # # # print("All visualizations saved in /output folder.")
# # # # # # print("All numeric summaries saved in output/eda_summary_data.xlsx")




# # # # # # =====================================================
# # # # # # 🧠 Sindh Ambulance Service - EDA (Descriptive Analytics)
# # # # # # =====================================================

# # # # # import pandas as pd
# # # # # import matplotlib.pyplot as plt
# # # # # import seaborn as sns

# # # # # # -------------------------------
# # # # # # 1️⃣ Load Dataset
# # # # # # -------------------------------
# # # # # file_path = "data\final-data.xlsx"
# # # # # df = pd.read_excel(file_path)

# # # # # # Display basic info
# # # # # print("✅ Data Loaded Successfully")
# # # # # print("Shape:", df.shape)
# # # # # print("\nColumns:", df.columns.tolist())

# # # # # # -------------------------------
# # # # # # 2️⃣ Basic Data Overview
# # # # # # -------------------------------
# # # # # print("\n--- Missing Values ---\n", df.isnull().sum())
# # # # # print("\n--- Data Types ---\n", df.dtypes)

# # # # # # If datetime columns exist, ensure correct format
# # # # # for col in ["CallDateTime", "AssignCWODate", "AmbulanceDispatchTime",
# # # # #             "ResponseTimeAtttendant", "ResponseTimePatient", "HospitalReachedTime"]:
# # # # #     if col in df.columns:
# # # # #         df[col] = pd.to_datetime(df[col], errors="coerce")

# # # # # # Extract time-based features for trends
# # # # # if "CallDateTime" in df.columns:
# # # # #     df["Year"] = df["CallDateTime"].dt.year
# # # # #     df["Month"] = df["CallDateTime"].dt.month_name()
# # # # #     df["Hour"] = df["CallDateTime"].dt.hour
# # # # #     df["DayOfWeek"] = df["CallDateTime"].dt.day_name()

# # # # # # -------------------------------
# # # # # # 3️⃣ DELAYS ANALYSIS
# # # # # # -------------------------------
# # # # # # Assuming ResponseTimeAtttendant or ResponseTimePatient is delay indicator
# # # # # if "ResponseTimeAtttendant" in df.columns:
# # # # #     df["DelayCategory"] = pd.cut(df["ResponseTimeAtttendant"],
# # # # #                                  bins=[0, 5, 10, 20, 30, 60, 9999],
# # # # #                                  labels=["<5min", "5-10min", "10-20min", "20-30min", "30-60min", ">60min"])

# # # # #     delay_summary = df.groupby(["Zone", "DelayCategory"]).size().reset_index(name="Frequency")

# # # # #     plt.figure(figsize=(10,6))
# # # # #     sns.countplot(data=df, x="DelayCategory", order=df["DelayCategory"].cat.categories, palette="coolwarm")
# # # # #     plt.title("⏱️ Delay Frequency Distribution")
# # # # #     plt.xlabel("Delay Duration")
# # # # #     plt.ylabel("Number of Cases")
# # # # #     plt.tight_layout()
# # # # #     plt.show()

# # # # #     plt.figure(figsize=(10,6))
# # # # #     sns.countplot(data=df, y="Zone", hue="DelayCategory", palette="Spectral")
# # # # #     plt.title("⏰ Delay Analysis by Zone")
# # # # #     plt.xlabel("Count")
# # # # #     plt.ylabel("Zone")
# # # # #     plt.legend(title="Delay Category")
# # # # #     plt.tight_layout()
# # # # #     plt.show()

# # # # # # -------------------------------
# # # # # # 4️⃣ REFUSED SERVICE ANALYSIS
# # # # # # -------------------------------
# # # # # # If Comments or Status column indicates refusal
# # # # # if "Comments" in df.columns:
# # # # #     df["RefusedService"] = df["Comments"].str.contains("refus", case=False, na=False)
# # # # #     refused_summary = df.groupby(["District", "Zone"])["RefusedService"].sum().reset_index()

# # # # #     plt.figure(figsize=(10,6))
# # # # #     sns.barplot(data=refused_summary, x="Zone", y="RefusedService", palette="Reds_r")
# # # # #     plt.title("🚫 Refused Service Count per Zone")
# # # # #     plt.xticks(rotation=45)
# # # # #     plt.ylabel("Refused Cases")
# # # # #     plt.tight_layout()
# # # # #     plt.show()

# # # # # # -------------------------------
# # # # # # 5️⃣ CALLER TYPE ANALYSIS
# # # # # # -------------------------------
# # # # # if "CallerType" in df.columns:
# # # # #     plt.figure(figsize=(7,5))
# # # # #     sns.countplot(data=df, x="CallerType", palette="Set2")
# # # # #     plt.title("☎️ Distribution of Calls by Caller Type")
# # # # #     plt.xlabel("Caller Type")
# # # # #     plt.ylabel("Number of Calls")
# # # # #     plt.tight_layout()
# # # # #     plt.show()

# # # # # # -------------------------------
# # # # # # 6️⃣ CHIEF COMPLAINT TRENDS
# # # # # # -------------------------------
# # # # # if "ChiefComplaint" in df.columns:
# # # # #     # Most common complaints overall
# # # # #     plt.figure(figsize=(10,6))
# # # # #     df["ChiefComplaint"].value_counts().head(10).plot(kind="bar", color="teal")
# # # # #     plt.title("🩺 Top 10 Chief Complaints (Overall)")
# # # # #     plt.xlabel("Complaint Type")
# # # # #     plt.ylabel("Frequency")
# # # # #     plt.tight_layout()
# # # # #     plt.show()

# # # # #     # Trends by Day of Week
# # # # #     if "DayOfWeek" in df.columns:
# # # # #         plt.figure(figsize=(10,6))
# # # # #         sns.countplot(data=df, x="DayOfWeek", hue="ChiefComplaint", 
# # # # #                       order=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
# # # # #                       palette="husl")
# # # # #         plt.title("📅 Chief Complaints by Day of Week")
# # # # #         plt.xticks(rotation=30)
# # # # #         plt.tight_layout()
# # # # #         plt.show()

# # # # #     # Monthly Trends
# # # # #     if "Month" in df.columns:
# # # # #         monthly_complaints = df.groupby("Month")["ChiefComplaint"].value_counts().unstack().fillna(0)
# # # # #         monthly_complaints.plot(kind="bar", stacked=True, figsize=(12,6), colormap="tab20")
# # # # #         plt.title("📆 Monthly Chief Complaint Trends")
# # # # #         plt.xlabel("Month")
# # # # #         plt.ylabel("Number of Cases")
# # # # #         plt.tight_layout()
# # # # #         plt.show()

# # # # # # -------------------------------
# # # # # # 7️⃣ SUMMARY INSIGHTS
# # # # # # -------------------------------
# # # # # print("\n✅ EDA Summary:")
# # # # # print(f"Total Records: {len(df)}")
# # # # # if "DelayCategory" in df.columns:
# # # # #     print("\nTop Delay Categories:\n", df["DelayCategory"].value_counts().head(3))
# # # # # if "ChiefComplaint" in df.columns:
# # # # #     print("\nMost Common Chief Complaints:\n", df["ChiefComplaint"].value_counts().head(5))
# # # # # if "Zone" in df.columns:
# # # # #     print("\nTop Zones by Case Volume:\n", df["Zone"].value_counts().head(5))
# # # # # print("\nEDA Completed Successfully ✅")






# # # # import pandas as pd
# # # # import matplotlib.pyplot as plt
# # # # import seaborn as sns
# # # # import os

# # # # # --- Step 0: Load dataset ---
# # # # file_path = r"C:\Users\User\Downloads\fydp\synthetic_ambulance_data_ctgan_sindh_final_time_linked_seq.xlsx"
# # # # df = pd.read_excel(file_path)

# # # # print("✅ Data Loaded Successfully")
# # # # print("Shape:", df.shape)
# # # # print("Columns:", df.columns.tolist())
# # # # print("\nBasic Info:")
# # # # print(df.info())

# # # # # --- Step 1: Basic Overview ---
# # # # print("\n🔹 Missing Values Summary:")
# # # # print(df.isnull().sum())

# # # # print("\n🔹 Descriptive Statistics (Numeric Columns):")
# # # # print(df.describe())

# # # # # --- Step 2: Delay Analysis ---
# # # # if "Delayed_Reason" in df.columns:
# # # #     delay_counts = df["Delayed_Reason"].value_counts().reset_index()
# # # #     delay_counts.columns = ["Delayed_Reason", "Count"]
# # # #     plt.figure(figsize=(10,5))
# # # #     sns.barplot(data=delay_counts, x="Delayed_Reason", y="Count", palette="coolwarm")
# # # #     plt.title("🚑 Frequency of Delays by Reason")
# # # #     plt.xticks(rotation=45)
# # # #     plt.tight_layout()
# # # #     plt.show()

# # # #     zone_delay = df.groupby(["Zone", "Delayed_Reason"]).size().reset_index(name="Count")
# # # #     plt.figure(figsize=(10,6))
# # # #     sns.barplot(data=zone_delay, x="Zone", y="Count", hue="Delayed_Reason")
# # # #     plt.title("⏰ Delay Frequency by Zone and Reason")
# # # #     plt.xticks(rotation=45)
# # # #     plt.tight_layout()
# # # #     plt.show()

# # # #     if "ShiftedTo" in df.columns:
# # # #         shift_delay = df.groupby(["ShiftedTo", "Delayed_Reason"]).size().reset_index(name="Count")
# # # #         plt.figure(figsize=(10,5))
# # # #         sns.barplot(data=shift_delay, x="ShiftedTo", y="Count", hue="Delayed_Reason")
# # # #         plt.title("🕒 Delays by Hospital Shift Type")
# # # #         plt.xticks(rotation=45)
# # # #         plt.tight_layout()
# # # #         plt.show()

# # # # # --- Step 3: Refused Service Analysis ---
# # # # if "Comments" in df.columns:
# # # #     refused_cases = df[df["Comments"].str.contains("refused", case=False, na=False)]
# # # #     refused_count = refused_cases.groupby(["District", "Zone"]).size().reset_index(name="Refused_Count")
# # # #     print("\n📞 Refused Service Counts per District/Zone:")
# # # #     print(refused_count.head())

# # # #     plt.figure(figsize=(10,6))
# # # #     sns.barplot(data=refused_count, x="District", y="Refused_Count", hue="Zone")
# # # #     plt.title("❌ Refused Service Cases per District/Zone")
# # # #     plt.xticks(rotation=45)
# # # #     plt.tight_layout()
# # # #     plt.show()

# # # # # --- Step 4: Caller Type Analysis ---
# # # # if "CallerType" in df.columns:
# # # #     caller_counts = df["CallerType"].value_counts()
# # # #     plt.figure(figsize=(6,6))
# # # #     caller_counts.plot.pie(autopct="%1.1f%%", startangle=90, cmap="coolwarm")
# # # #     plt.title("📱 Caller Type Distribution")
# # # #     plt.ylabel("")
# # # #     plt.show()
# # # # else:
# # # #     print("\n⚠️ 'CallerType' column not found, skipping Caller Type Analysis.")

# # # # # --- Step 5: Chief Complaint Trends ---
# # # # if "Chiefcomplaint" in df.columns:
# # # #     top_complaints = df["Chiefcomplaint"].value_counts().head(10)
# # # #     plt.figure(figsize=(10,5))
# # # #     sns.barplot(x=top_complaints.index, y=top_complaints.values, palette="viridis")
# # # #     plt.title("🔥 Top 10 Chief Complaints")
# # # #     plt.xticks(rotation=45)
# # # #     plt.tight_layout()
# # # #     plt.show()

# # # #     df["Year"] = df["CallDateTime"].dt.year
# # # #     df["Month"] = df["CallDateTime"].dt.month_name()
# # # #     df["Weekday"] = df["CallDateTime"].dt.day_name()

# # # #     # Complaint by day
# # # #     daily_trends = df.groupby("Weekday")["Chiefcomplaint"].count().reindex(
# # # #         ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
# # # #     )
# # # #     daily_trends.plot(kind="bar", figsize=(10,5), color="steelblue")
# # # #     plt.title("🗓️ Complaints Distribution by Day of Week")
# # # #     plt.ylabel("Number of Complaints")
# # # #     plt.tight_layout()
# # # #     plt.show()

# # # #     # Complaint by month
# # # #     monthly_trends = df.groupby("Month")["Chiefcomplaint"].count().reindex(
# # # #         pd.date_range("2021-01-01", "2021-12-01", freq="MS").month_name(), fill_value=0
# # # #     )
# # # #     monthly_trends.plot(kind="bar", figsize=(12,5), color="darkorange")
# # # #     plt.title("📆 Complaints Distribution by Month")
# # # #     plt.ylabel("Number of Complaints")
# # # #     plt.tight_layout()
# # # #     plt.show()

# # # # # --- Step 6: Ambulance Type Analysis ---
# # # # if "AmbulanceTypeId" in df.columns:
# # # #     plt.figure(figsize=(8,5))
# # # #     sns.countplot(data=df, x="AmbulanceTypeId", hue="Priority", palette="coolwarm")
# # # #     plt.title("🚑 Ambulance Type vs Priority Level")
# # # #     plt.tight_layout()
# # # #     plt.show()

# # # # # --- Step 7: Temporal Demand Pattern ---
# # # # df["Hour"] = df["CallDateTime"].dt.hour
# # # # zone_hour = df.groupby(["Zone", "Hour"]).size().reset_index(name="Count")

# # # # plt.figure(figsize=(12,6))
# # # # sns.lineplot(data=zone_hour, x="Hour", y="Count", hue="Zone")
# # # # plt.title("📈 Hourly Ambulance Demand by Zone")
# # # # plt.tight_layout()
# # # # plt.show()

# # # # # --- Step 8: Predictive Analytics Preparation ---
# # # # predictive_features = df[["Zone", "DayOfWeek", "Chiefcomplaint", "Priority", "AmbulanceTypeId"]].copy()
# # # # print("\n🧠 Features prepared for ML modeling preview:")
# # # # print(predictive_features.head())

# # # # # --- Step 9: Save Summary Report ---
# # # # summary_path = "eda_summary_report.xlsx"
# # # # summary_data = {
# # # #     "Total Records": [len(df)],
# # # #     "Unique Zones": [df["Zone"].nunique()],
# # # #     "Unique Districts": [df["District"].nunique()],
# # # #     "Unique Complai




# # # import pandas as pd
# # # import matplotlib.pyplot as plt
# # # import seaborn as sns
# # # import os

# # # # --- Step 0: Load dataset ---
# # # file_path = "final-2-data.xlsx"
# # # df = pd.read_excel(file_path)

# # # print("✅ Data Loaded Successfully")
# # # print("Shape:", df.shape)
# # # print("Columns:", df.columns.tolist())
# # # print("\nBasic Info:")
# # # print(df.info())

# # # # --- Step 1: Basic Overview ---
# # # print("\n🔹 Missing Values Summary:")
# # # print(df.isnull().sum())

# # # print("\n🔹 Descriptive Statistics (Numeric Columns):")
# # # print(df.describe())

# # # # --- Step 2: Delay Analysis ---
# # # if "Delayed_Reason" in df.columns:
# # #     delay_counts = df["Delayed_Reason"].value_counts().reset_index()
# # #     delay_counts.columns = ["Delayed_Reason", "Count"]
# # #     plt.figure(figsize=(10,5))
# # #     sns.barplot(data=delay_counts, x="Delayed_Reason", y="Count", palette="coolwarm")
# # #     plt.title("🚑 Frequency of Delays by Reason")
# # #     plt.xticks(rotation=45)
# # #     plt.tight_layout()
# # #     plt.show()

# # #     zone_delay = df.groupby(["Zone", "Delayed_Reason"]).size().reset_index(name="Count")
# # #     plt.figure(figsize=(10,6))
# # #     sns.barplot(data=zone_delay, x="Zone", y="Count", hue="Delayed_Reason")
# # #     plt.title("⏰ Delay Frequency by Zone and Reason")
# # #     plt.xticks(rotation=45)
# # #     plt.tight_layout()
# # #     plt.show()

# # #     if "ShiftedTo" in df.columns:
# # #         shift_delay = df.groupby(["ShiftedTo", "Delayed_Reason"]).size().reset_index(name="Count")
# # #         plt.figure(figsize=(10,5))
# # #         sns.barplot(data=shift_delay, x="ShiftedTo", y="Count", hue="Delayed_Reason")
# # #         plt.title("🕒 Delays by Hospital Shift Type")
# # #         plt.xticks(rotation=45)
# # #         plt.tight_layout()
# # #         plt.show()

# # # # --- Step 3: Refused Service Analysis ---
# # # if "Comments" in df.columns:
# # #     refused_cases = df[df["Comments"].str.contains("refused", case=False, na=False)]
# # #     refused_count = refused_cases.groupby(["District", "Zone"]).size().reset_index(name="Refused_Count")
# # #     print("\n📞 Refused Service Counts per District/Zone:")
# # #     print(refused_count.head())

# # #     plt.figure(figsize=(10,6))
# # #     sns.barplot(data=refused_count, x="District", y="Refused_Count", hue="Zone")
# # #     plt.title("❌ Refused Service Cases per District/Zone")
# # #     plt.xticks(rotation=45)
# # #     plt.tight_layout()
# # #     plt.show()

# # # # --- Step 4: Caller Type Analysis ---
# # # if "CallerType" in df.columns:
# # #     caller_counts = df["CallerType"].value_counts()
# # #     plt.figure(figsize=(6,6))
# # #     caller_counts.plot.pie(autopct="%1.1f%%", startangle=90, cmap="coolwarm")
# # #     plt.title("📱 Caller Type Distribution")
# # #     plt.ylabel("")
# # #     plt.show()
# # # else:
# # #     print("\n⚠️ 'CallerType' column not found, skipping Caller Type Analysis.")

# # # # --- Step 5: Chief Complaint Trends ---
# # # if "Chiefcomplaint" in df.columns:
# # #     top_complaints = df["Chiefcomplaint"].value_counts().head(10)
# # #     plt.figure(figsize=(10,5))
# # #     sns.barplot(x=top_complaints.index, y=top_complaints.values, palette="viridis")
# # #     plt.title("🔥 Top 10 Chief Complaints")
# # #     plt.xticks(rotation=45)
# # #     plt.tight_layout()
# # #     plt.show()

# # #     df["Year"] = df["CallDateTime"].dt.year
# # #     df["Month"] = df["CallDateTime"].dt.month_name()
# # #     df["Weekday"] = df["CallDateTime"].dt.day_name()

# # #     # Complaint by day
# # #     daily_trends = df.groupby("Weekday")["Chiefcomplaint"].count().reindex(
# # #         ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
# # #     )
# # #     daily_trends.plot(kind="bar", figsize=(10,5), color="steelblue")
# # #     plt.title("🗓️ Complaints Distribution by Day of Week")
# # #     plt.ylabel("Number of Complaints")
# # #     plt.tight_layout()
# # #     plt.show()

# # #     # Complaint by month
# # #     monthly_trends = df.groupby("Month")["Chiefcomplaint"].count().reindex(
# # #         pd.date_range("2021-01-01", "2021-12-01", freq="MS").month_name(), fill_value=0
# # #     )
# # #     monthly_trends.plot(kind="bar", figsize=(12,5), color="darkorange")
# # #     plt.title("📆 Complaints Distribution by Month")
# # #     plt.ylabel("Number of Complaints")
# # #     plt.tight_layout()
# # #     plt.show()

# # # # --- Step 6: Ambulance Type Analysis ---
# # # if "AmbulanceTypeId" in df.columns:
# # #     plt.figure(figsize=(8,5))
# # #     sns.countplot(data=df, x="AmbulanceTypeId", hue="Priority", palette="coolwarm")
# # #     plt.title("🚑 Ambulance Type vs Priority Level")
# # #     plt.tight_layout()
# # #     plt.show()

# # # # --- Step 7: Temporal Demand Pattern ---
# # # df["Hour"] = df["CallDateTime"].dt.hour
# # # zone_hour = df.groupby(["Zone", "Hour"]).size().reset_index(name="Count")

# # # plt.figure(figsize=(12,6))
# # # sns.lineplot(data=zone_hour, x="Hour", y="Count", hue="Zone")
# # # plt.title("📈 Hourly Ambulance Demand by Zone")
# # # plt.tight_layout()
# # # plt.show()

# # # # --- Step 8: Predictive Analytics Preparation ---
# # # predictive_features = df[["Zone", "DayOfWeek", "Chiefcomplaint", "Priority", "AmbulanceTypeId"]].copy()
# # # print("\n🧠 Features prepared for ML modeling preview:")
# # # print(predictive_features.head())

# # # # --- Step 9: Save Summary Report ---
# # # summary_path = "eda_summary_report.xlsx"
# # # summary_data = {
# # #     "Total Records": [len(df)],
# # #     "Unique Zones": [df["Zone"].nunique()],
# # #     "Unique Districts": [df["District"].nunique()],
# # #     "Unique Complaints": [df["Chiefcomplaint"].nunique()],
# # #     "Refused Cases": [len(refused_cases) if 'refused_cases' in locals() else 0],
# # # }
# # # summary_df = pd.DataFrame(summary_data)
# # # summary_df.to_excel(summary_path, index=False)
# # # print("\n✅ EDA Summary Report Saved:", os.path.abspath(summary_path))



# # import pandas as pd
# # import matplotlib.pyplot as plt
# # import seaborn as sns
# # import os
# # from datetime import datetime

# # # -------------------------------
# # # 1. SETUP
# # # -------------------------------
# # input_file = "synthetic_ambulance_data_ctgan_sindh_final_time_linked_seq.xlsx"
# # output_dir = "outofeda"

# # # Create output folder if not exists
# # os.makedirs(output_dir, exist_ok=True)

# # # Load data
# # df = pd.read_excel(input_file)
# # print("✅ Data loaded successfully:", df.shape)

# # # -------------------------------
# # # 2. BASIC CLEANING
# # # -------------------------------
# # # Standardize column names
# # df.columns = df.columns.str.strip().str.replace(" ", "_")

# # # Ensure datetime format
# # time_cols = ["CallDateTime", "AssignCWODate", "AmbulanceDispatchTime",
# #              "ResponseTimeAtttendant", "ResponseTimePatient", "HospitalReachedTime"]

# # for col in time_cols:
# #     df[col] = pd.to_datetime(df[col], errors="coerce")

# # # Add Month and Week columns
# # df["Month"] = df["CallDateTime"].dt.month_name()
# # df["Week"] = df["CallDateTime"].dt.isocalendar().week

# # # -------------------------------
# # # 3. HELPER FUNCTION
# # # -------------------------------
# # def save_plot(fig, filename):
# #     fig.savefig(os.path.join(output_dir, filename), bbox_inches="tight")
# #     plt.close(fig)

# # summary_lines = []  # To store key insights

# # # -------------------------------
# # # 4. DELAYS ANALYSIS
# # # -------------------------------
# # fig, ax = plt.subplots(figsize=(8,5))
# # delay_counts = df["Delayed_Reason"].value_counts().reset_index()
# # delay_counts.columns = ["Reason", "Count"]
# # sns.barplot(data=delay_counts, x="Reason", y="Count", palette="coolwarm", ax=ax)
# # plt.title("Frequency of Delays by Reason")
# # plt.xticks(rotation=45)
# # save_plot(fig, "delays_by_reason.png")
# # summary_lines.append(f"Most common delay reason: {delay_counts.iloc[0,0]} ({delay_counts.iloc[0,1]} cases)")

# # # By Zone
# # fig, ax = plt.subplots(figsize=(8,5))
# # sns.countplot(data=df, x="Zone", hue="Delayed_Reason", palette="Set2", ax=ax)
# # plt.title("Delays by Zone and Reason")
# # plt.xticks(rotation=45)
# # save_plot(fig, "delays_by_zone_reason.png")

# # # By Shift
# # if "ShiftedTo" in df.columns:
# #     fig, ax = plt.subplots(figsize=(8,5))
# #     sns.countplot(data=df, x="ShiftedTo", hue="Delayed_Reason", ax=ax)
# #     plt.title("Delays by Shifted Ward and Reason")
# #     plt.xticks(rotation=45)
# #     save_plot(fig, "delays_by_shift.png")

# # # -------------------------------
# # # 5. REFUSED SERVICE ANALYSIS
# # # -------------------------------
# # refused_df = df[df["Comments"].str.contains("refused", case=False, na=False)]
# # refused_count_zone = refused_df["Zone"].value_counts()
# # refused_count_district = refused_df["District"].value_counts()

# # fig, ax = plt.subplots(figsize=(8,5))
# # sns.barplot(x=refused_count_zone.index, y=refused_count_zone.values, ax=ax, palette="crest")
# # plt.title("Refused Cases per Zone")
# # plt.xticks(rotation=45)
# # save_plot(fig, "refused_cases_by_zone.png")
# # summary_lines.append(f"Highest refused cases zone: {refused_count_zone.index[0]} ({refused_count_zone.values[0]} cases)")

# # # -------------------------------
# # # 6. CALLER TYPE / PRIORITY ANALYSIS
# # # -------------------------------
# # if "Priority" in df.columns:
# #     fig, ax = plt.subplots(figsize=(8,5))
# #     sns.countplot(data=df, x="Priority", palette="viridis", ax=ax)
# #     plt.title("Distribution by Priority Level")
# #     save_plot(fig, "priority_distribution.png")
# #     top_priority = df["Priority"].value_counts().idxmax()
# #     summary_lines.append(f"Most frequent priority level: {top_priority}")

# # # -------------------------------
# # # 7. CHIEF COMPLAINT TRENDS
# # # -------------------------------
# # fig, ax = plt.subplots(figsize=(8,5))
# # top_complaints = df["Chiefcomplaint"].value_counts().nlargest(10)
# # sns.barplot(x=top_complaints.values, y=top_complaints.index, palette="mako", ax=ax)
# # plt.title("Top 10 Chief Complaints Overall")
# # save_plot(fig, "top_chief_complaints.png")
# # summary_lines.append(f"Most common complaint: {top_complaints.index[0]} ({top_complaints.values[0]} cases)")

# # # Complaint trend by day of week
# # fig, ax = plt.subplots(figsize=(8,5))
# # sns.countplot(data=df, x="DayOfWeek", order=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], palette="cool", ax=ax)
# # plt.title("Chief Complaint Calls by Day of Week")
# # save_plot(fig, "complaints_by_dayofweek.png")

# # # Complaint trend by month
# # fig, ax = plt.subplots(figsize=(8,5))
# # sns.countplot(data=df, x="Month", order=pd.date_range("2021-01", periods=12, freq="M").month_name(), palette="rocket", ax=ax)
# # plt.title("Chief Complaint Calls by Month")
# # plt.xticks(rotation=45)
# # save_plot(fig, "complaints_by_month.png")

# # # -------------------------------
# # # 8. AMBULANCE TYPE ANALYSIS
# # # -------------------------------
# # fig, ax = plt.subplots(figsize=(6,4))
# # sns.countplot(data=df, x="AmbulanceTypeId", palette="cubehelix", ax=ax)
# # plt.title("Distribution of Ambulance Types (BLS/ALS)")
# # save_plot(fig, "ambulance_type_distribution.png")
# # summary_lines.append(f"Most used ambulance type: {df['AmbulanceTypeId'].value_counts().idxmax()}")

# # # -------------------------------
# # # 9. SAVE INSIGHT SUMMARY
# # # -------------------------------
# # summary_path = os.path.join(output_dir, "eda_summary.txt")
# # with open(summary_path, "w", encoding="utf-8") as f:
# #     f.write("📊 EDA SUMMARY REPORT\n")
# #     f.write("="*40 + "\n\n")
# #     for line in summary_lines:
# #         f.write("• " + line + "\n")

# # print(f"\n✅ All plots saved to folder: {output_dir}/")
# # print(f"📄 Summary insights written to: {summary_path}")





# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns
# import os

# # ==========================================
# # 1️⃣  File Paths
# # ==========================================
# input_file = r"data/final-data.xlsx"  # Ensure correct file name
# output_folder = r"outofeda"
# os.makedirs(output_folder, exist_ok=True)

# # ==========================================
# # 2️⃣  Load Dataset
# # ==========================================
# try:
#     df = pd.read_excel(input_file, engine="openpyxl")
#     print("✅ File loaded successfully!")
# except Exception as e:
#     print("❌ Error loading file:", e)
#     exit()

# # ==========================================
# # 3️⃣  Basic Cleaning
# # ==========================================
# # Convert date/time columns to datetime
# date_cols = [
#     "CallDateTime", "AssignCWODate", "AmbulanceDispatchTime",
#     "ResponseTimeAtttendant", "ResponseTimePatient", "HospitalReachedTime"
# ]

# for col in date_cols:
#     if col in df.columns:
#         df[col] = pd.to_datetime(df[col], errors="coerce")

# # Add useful time-based features
# df["DayOfWeek"] = df["CallDateTime"].dt.day_name()
# df["Hour"] = df["CallDateTime"].dt.hour
# df["Month"] = df["CallDateTime"].dt.month_name()

# # Save cleaned dataset
# df.to_excel(os.path.join(output_folder, "cleaned_data.xlsx"), index=False)

# # ==========================================
# # 4️⃣  Basic Overview
# # ==========================================
# overview_file = os.path.join(output_folder, "data_overview.txt")
# with open(overview_file, "w", encoding="utf-8") as f:
#     f.write("=== DATA OVERVIEW ===\n")
#     f.write(str(df.info()) + "\n\n")
#     f.write("=== SUMMARY STATISTICS ===\n")
#     f.write(str(df.describe(include='all')) + "\n\n")
#     f.write("=== NULL VALUES ===\n")
#     f.write(str(df.isnull().sum()) + "\n\n")

# print("📊 Basic data overview saved to:", overview_file)

# # ==========================================
# # 5️⃣  Descriptive Analysis & Visualization
# # ==========================================
# sns.set(style="whitegrid")

# ## 🚑 Delays Analysis
# if "Delayed_Reason" in df.columns and "Zone" in df.columns:
#     delay_counts = df.groupby(["Zone", "Delayed_Reason"]).size().reset_index(name="Count")
#     plt.figure(figsize=(10,6))
#     sns.barplot(data=delay_counts, x="Zone", y="Count", hue="Delayed_Reason")
#     plt.title("Delay Frequency by Zone & Reason 🚑")
#     plt.xticks(rotation=45)
#     plt.tight_layout()
#     plt.savefig(os.path.join(output_folder, "delay_analysis.png"))
#     plt.close()
#     print("📈 Delay analysis chart saved.")

# ## 🚫 Refused Service Analysis
# if "Chiefcomplaint" in df.columns and "District" in df.columns:
#     refused_cases = df[df["Chiefcomplaint"].str.contains("refused", case=False, na=False)]
#     refused_count = refused_cases.groupby(["District", "Zone"]).size().reset_index(name="Refused_Count")
#     refused_count.to_excel(os.path.join(output_folder, "refused_service_analysis.xlsx"), index=False)
#     print("📊 Refused service analysis saved.")

# ## 📞 Priority / Caller Type Distribution
# if "Priority" in df.columns:
#     plt.figure(figsize=(6,6))
#     df["Priority"].value_counts().plot.pie(autopct="%1.1f%%")
#     plt.title("Priority Distribution 📞")
#     plt.ylabel("")
#     plt.tight_layout()
#     plt.savefig(os.path.join(output_folder, "priority_distribution.png"))
#     plt.close()
#     print("📞 Priority distribution chart saved.")

# ## 💬 Chief Complaint Trends by Day
# if "Chiefcomplaint" in df.columns:
#     trend = df.groupby(["DayOfWeek", "Chiefcomplaint"]).size().reset_index(name="Count")
#     plt.figure(figsize=(12,6))
#     sns.barplot(data=trend, x="DayOfWeek", y="Count", hue="Chiefcomplaint")
#     plt.title("Chief Complaint Trends by Day of Week 💬")
#     plt.xticks(rotation=45)
#     plt.tight_layout()
#     plt.savefig(os.path.join(output_folder, "chief_complaint_trends.png"))
#     plt.close()
#     print("📅 Chief complaint trend chart saved.")

# ## 🕒 Calls by Hour of the Day
# plt.figure(figsize=(8,5))
# sns.countplot(x="Hour", data=df, palette="coolwarm")
# plt.title("Calls Distribution by Hour 🕒")
# plt.tight_layout()
# plt.savefig(os.path.join(output_folder, "calls_by_hour.png"))
# plt.close()
# print("🕒 Calls by hour chart saved.")

# ## 📆 Calls by Month
# plt.figure(figsize=(10,5))
# sns.countplot(x="Month", data=df, order=pd.date_range("2021-01-01", periods=12, freq="MS").month_name(), palette="viridis")
# plt.title("Monthly Call Distribution 📆")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig(os.path.join(output_folder, "calls_by_month.png"))
# plt.close()
# print("📆 Calls by month chart saved.")

# # ==========================================
# # 6️⃣  Prepare Data for Modeling
# # ==========================================
# # Calculate number of complaints per day per zone
# if "CallDateTime" in df.columns and "Zone" in df.columns:
#     df["Date"] = df["CallDateTime"].dt.date
#     daily_demand = df.groupby(["Date", "Zone"]).size().reset_index(name="Complaint_Frequency")
#     daily_demand.to_excel(os.path.join(output_folder, "daily_demand_data.xlsx"), index=False)
#     print("📘 Daily demand data prepared for forecasting.")

# # ==========================================
# # 7️⃣  Save Processed Data
# # ==========================================
# df.to_excel(os.path.join(output_folder, "eda_ready_data.xlsx"), index=False)
# print("✅ All EDA outputs successfully saved to 'outofeda/' folder.")




# -----------------------------
# 🚑 Ambulance Dispatch EDA Script
# -----------------------------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# 1. LOAD DATA
# -----------------------------
df = pd.read_excel("final-2-data_v6.xlsx")

print("Shape of dataset:", df.shape)
print("\nColumn Names:\n", df.columns)
print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# -----------------------------
# 2. CONVERT DATE COLUMNS
# -----------------------------
date_cols = [
    'CallDateTime','AssignCWODate','AmbulanceDispatchTime',
    'ResponseTimeAtttendant','ResponseTimePatient','HospitalReachedTime'
]

for col in date_cols:
    df[col] = pd.to_datetime(df[col], errors='coerce')

print("\nConverted Date Columns Successfully.\n")

# -----------------------------
# 3. FEATURE ENGINEERING
# -----------------------------
df['hour'] = df['CallDateTime'].dt.hour
df['day'] = df['CallDateTime'].dt.day
df['month'] = df['CallDateTime'].dt.month
df['year'] = df['CallDateTime'].dt.year
df['week'] = df['CallDateTime'].dt.isocalendar().week
df['weekday'] = df['CallDateTime'].dt.day_name()
df['is_weekend'] = df['weekday'].isin(['Saturday','Sunday']).astype(int)

# -----------------------------
# 4. RESPONSE TIME FEATURES
# -----------------------------
df['dispatch_delay_minutes'] = (
    df['AmbulanceDispatchTime'] - df['CallDateTime']
).dt.total_seconds() / 60

df['attendant_response_minutes'] = (
    df['ResponseTimeAtttendant'] - df['AmbulanceDispatchTime']
).dt.total_seconds() / 60

df['patient_reach_minutes'] = (
    df['ResponseTimePatient'] - df['ResponseTimeAtttendant']
).dt.total_seconds() / 60

df['hospital_reach_minutes'] = (
    df['HospitalReachedTime'] - df['ResponseTimePatient']
).dt.total_seconds() / 60

print("\nResponse Time Features Added.\n")

# -----------------------------
# 5. SUMMARY STATISTICS
# -----------------------------
print("\nSummary Statistics:")
print(df.describe().T)

# -----------------------------
# 6. MISSING VALUE HEATMAP
# -----------------------------
plt.figure(figsize=(12,6))
sns.heatmap(df.isnull(), cbar=False)
plt.title("Missing Value Heatmap")
plt.show()

# -----------------------------
# 7. DELAY REASON DISTRIBUTION
# -----------------------------
plt.figure(figsize=(10,6))
df['Delayed_Reason'].value_counts().plot(kind='bar', color='orange')
plt.title("Delayed Reason Distribution")
plt.xlabel("Reason")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# -----------------------------
# 8. ZONE DISTRIBUTION
# -----------------------------
plt.figure(figsize=(12,5))
df['Zone'].value_counts().plot(kind='bar')
plt.title("Dispatch Count by Zone")
plt.xlabel("Zone")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# -----------------------------
# 9. HOURLY DISPATCH TREND
# -----------------------------
plt.figure(figsize=(12,5))
df['hour'].value_counts().sort_index().plot(kind='line')
plt.title("Dispatches by Hour of Day")
plt.xlabel("Hour")
plt.ylabel("Count")
plt.grid(True)
plt.show()

# -----------------------------
# 10. DELAY DISTRIBUTION
# -----------------------------
plt.figure(figsize=(10,5))
sns.histplot(df['dispatch_delay_minutes'], kde=True)
plt.title("Dispatch Delay (Minutes) Distribution")
plt.xlabel("Minutes")
plt.show()

# -----------------------------
# 11. OUTLIER CHECK
# -----------------------------
plt.figure(figsize=(8,5))
sns.boxplot(x=df['dispatch_delay_minutes'], color='red')
plt.title("Dispatch Delay Outliers")
plt.show()

# -----------------------------
# 12. WEEKDAY ANALYSIS
# -----------------------------
plt.figure(figsize=(10,5))
df['weekday'].value_counts().reindex([
    'Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'
]).plot(kind='bar')

plt.title("Dispatches by Weekday")
plt.xlabel("Weekday")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# -----------------------------
# 13. PRIORITY LEVEL ANALYSIS
# -----------------------------
plt.figure(figsize=(10,5))
df['Priority'].value_counts().plot(kind='bar', color='green')
plt.title("Dispatch Count by Priority Level")
plt.xlabel("Priority")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# -----------------------------
# 14. SAVE CLEAN CSV (optional)
# -----------------------------
df.to_csv("cleaned_ambulance_data.csv", index=False)
print("\nSaved Cleaned Dataset: cleaned_ambulance_data.csv")

print("\n🚑 EDA Completed Successfully!")
