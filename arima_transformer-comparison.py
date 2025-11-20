# import pandas as pd
# import matplotlib.pyplot as plt
# import os

# # Paths
# output_folder = "output"
# arima_folder = output_folder
# transformer_folder = "plots"  # adjust if transformer CSVs are elsewhere

# # Ensure output folder exists
# os.makedirs(output_folder, exist_ok=True)

# # List of zones (use exact zone names used in your CSV files)
# zones = ['Jacobabad Zone', 'Dadu Zone', 'Nawabshah Zone', 'Karachi Zone',
#          'Thatta Zone', 'Mirpurkhas Zone', 'Khairpur Zone', 'Sukkur Zone',
#          'Larkana Zone', 'Hyderabad Zone']

# for zone in zones:
#     # File paths
#     arima_file = os.path.join(arima_folder, f"arima_results_{zone}.csv")
#     transformer_file = os.path.join(transformer_folder, f"transformer_results_{zone}.csv")  # replace if name differs

#     # Load datasets
#     try:
#         df_arima = pd.read_csv(arima_file, parse_dates=['CallDateTime'])
#         df_transformer = pd.read_csv(transformer_file, parse_dates=['CallDateTime'])
#     except FileNotFoundError as e:
#         print(f"[WARN] Missing file for {zone}: {e}")
#         continue

#     # Plotting
#     plt.figure(figsize=(12, 6))
#     plt.plot(df_arima['CallDateTime'], df_arima['Actual'], label='Actual', color='black')
#     plt.plot(df_arima['CallDateTime'], df_arima['Forecast'], label='ARIMA Forecast', color='blue', alpha=0.7)
#     plt.plot(df_transformer['CallDateTime'], df_transformer['Forecast'], label='Transformer Forecast', color='red', alpha=0.7)

#     plt.title(f"Zone: {zone} - Actual vs ARIMA vs Transformer Forecast")
#     plt.xlabel("Time")
#     plt.ylabel("Call Count")
#     plt.legend()
#     plt.tight_layout()

#     # Save plot
#     plot_path = os.path.join(output_folder, f"comparison_plot_{zone}.png")
#     plt.savefig(plot_path)
#     plt.close()
#     print(f"[INFO] Comparison plot saved: {plot_path}")

# print("[INFO] All comparison plots generated successfully!")



import pandas as pd
import matplotlib.pyplot as plt
import os

# Folders
arima_folder = "output"
transformer_folder = "output_transformer"  # adjust if needed
comparison_folder = "output/comparison"
os.makedirs(comparison_folder, exist_ok=True)

# Zones list
zones = ['Jacobabad Zone','Dadu Zone','Nawabshah Zone','Karachi Zone',
         'Thatta Zone','Mirpurkhas Zone','Khairpur Zone','Sukkur Zone',
         'Larkana Zone','Hyderabad Zone']

for zone in zones:
    print(f"[INFO] Comparing zone: {zone}")
    
    arima_file = os.path.join(arima_folder, f"arima_results_{zone}.csv")
    transformer_file = os.path.join(transformer_folder, f"transformer_results_{zone}.csv")
    
    # Load CSVs
    df_arima = pd.read_csv(arima_file, parse_dates=['datetime'])
    df_transformer = pd.read_csv(transformer_file, parse_dates=['datetime'])
    
    # Merge on datetime
    df_merged = pd.merge(df_arima, df_transformer, on='datetime', suffixes=('_arima', '_transformer'))
    
    # Plot comparison
    plt.figure(figsize=(14,6))
    plt.plot(df_merged['datetime'], df_merged['actual'], label='Actual', color='black')
    plt.plot(df_merged['datetime'], df_merged['predicted_arima'], label='ARIMA', color='blue')
    plt.plot(df_merged['datetime'], df_merged['predicted_transformer'], label='Transformer', color='red')
    plt.title(f"{zone} - ARIMA vs Transformer")
    plt.xlabel("Datetime")
    plt.ylabel("Call Counts")
    plt.legend()
    plt.tight_layout()
    
    # Save plot
    plot_file = os.path.join(comparison_folder, f"comparison_{zone}.png")
    plt.savefig(plot_file)
    plt.close()
    print(f"[INFO] Comparison plot saved: {plot_file}")

print("[INFO] All zones comparison done!")
