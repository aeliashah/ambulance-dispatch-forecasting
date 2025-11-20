import pandas as pd

# Load your datasets
sample_file = "EC_Data_Sample.xlsx"      # Replace with your sample dataset file
synthetic_file = "final-2-data_v6.xlsx"  # Replace with your synthetic dataset file

# Read Excel files
df_sample = pd.read_excel(sample_file)
df_synth = pd.read_excel(synthetic_file)

# Ensure datetime columns are in datetime format
for col in ['AmbulanceDispatchTime', 'HospitalReachedTime']:
    df_sample[col] = pd.to_datetime(df_sample[col])
    df_synth[col] = pd.to_datetime(df_synth[col])

# Calculate delay in minutes
df_sample['DelayMinutes'] = (df_sample['HospitalReachedTime'] - df_sample['AmbulanceDispatchTime']).dt.total_seconds() / 60
df_synth['DelayMinutes'] = (df_synth['HospitalReachedTime'] - df_synth['AmbulanceDispatchTime']).dt.total_seconds() / 60

# Calculate statistics
def delay_stats(df, name):
    total = len(df)
    delayed_count = (df['DelayMinutes'] > 0).sum()
    delayed_percent = delayed_count / total * 100
    avg_delay = df['DelayMinutes'].mean()
    max_delay = df['DelayMinutes'].max()
    print(f"\n{name} Dataset:")
    print(f"Total rows: {total}")
    print(f"Delayed rows (>0 min): {delayed_count} ({delayed_percent:.2f}%)")
    print(f"Average delay: {avg_delay:.2f} minutes")
    print(f"Maximum delay: {max_delay:.2f} minutes")

# Print stats
delay_stats(df_sample, "Sample")
delay_stats(df_synth, "Synthetic")

# Optional: Compare distributions
import matplotlib.pyplot as plt

plt.figure(figsize=(10,5))
plt.hist(df_sample['DelayMinutes'], bins=20, alpha=0.5, label='Sample')
plt.hist(df_synth['DelayMinutes'], bins=20, alpha=0.5, label='Synthetic')
plt.xlabel("Delay (minutes)")
plt.ylabel("Number of calls")
plt.title("Ambulance Dispatch → HospitalReached Delay Comparison")
plt.legend()
plt.show()
