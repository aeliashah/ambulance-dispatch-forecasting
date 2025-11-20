# adjust_delays.py
import pandas as pd
import numpy as np

# ========== USER CONFIG ==========
sample_file = "EC_Data_Sample.xlsx"        # your real sample data (used to learn distributions)
synthetic_file = "final-2-data_v6.xlsx"  # your synthetic data to adjust
output_file = "synthetic_adjusted.xlsx"

# Target: proportion of NOT delayed rows (between 0.60 and 0.70 per your request)
target_not_delayed = 0.65   # change to 0.60 or 0.70 as needed

# Seed for reproducibility
RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)
# ===================================

# Helper: compute delay minutes from two datetime columns
def compute_delay_minutes(df, dispatch_col='AmbulanceDispatchTime', reach_col='HospitalReachedTime'):
    d1 = pd.to_datetime(df[dispatch_col], errors='coerce')
    d2 = pd.to_datetime(df[reach_col], errors='coerce')
    return (d2 - d1).dt.total_seconds() / 60.0

# 1) Load datasets
df_sample = pd.read_excel(sample_file)
df_synth = pd.read_excel(synthetic_file)

# 2) Ensure datetime columns
for col in ['AmbulanceDispatchTime', 'HospitalReachedTime', 'AssignCWODate', 'ResponseTimeAtttendant', 'ResponseTimePatient']:
    if col in df_sample.columns:
        df_sample[col] = pd.to_datetime(df_sample[col], errors='coerce')
    if col in df_synth.columns:
        df_synth[col] = pd.to_datetime(df_synth[col], errors='coerce')

# 3) Learn delay distribution & reasons from sample
# Compute DelayMinutes in sample (clip negatives to 0)
if 'AmbulanceDispatchTime' not in df_sample.columns or 'HospitalReachedTime' not in df_sample.columns:
    raise ValueError("Sample file must include AmbulanceDispatchTime and HospitalReachedTime columns.")

df_sample['SampleDelayMinutes'] = compute_delay_minutes(df_sample).clip(lower=0)
# Filter to rows considered 'delayed' in the sample (delay > 0)
sample_delays = df_sample[df_sample['SampleDelayMinutes'] > 0]['SampleDelayMinutes'].dropna()
if len(sample_delays) < 10:
    # fallback: use a generic distribution if sample has too few positive delays
    sample_delays = pd.Series(np.random.randint(5, 36, size=1000))

# Reason distribution (if available)
if 'Delayed_Reason' in df_sample.columns:
    reason_probs = df_sample['Delayed_Reason'].fillna('Unknown').value_counts(normalize=True)
    reasons = reason_probs.index.tolist()
    reason_weights = reason_probs.values
else:
    # default set of reasons (you can expand)
    reasons = ['Not Delayed', 'Closest ambulance busy', 'Traffic', 'Ambulance diverted', 'Patient stabilized']
    reason_weights = np.array([0.20, 0.40, 0.15, 0.15, 0.10])  # just defaults; will be normalized
    reason_weights = reason_weights / reason_weights.sum()

# 4) Inspect current synthetic stats (before change)
def print_stats(df, label):
    # Ensure DelayMinutes column exists or compute it
    if 'DelayMinutes' not in df.columns:
        if 'AmbulanceDispatchTime' in df.columns and 'HospitalReachedTime' in df.columns:
            df['DelayMinutes'] = compute_delay_minutes(df).clip(lower=0)
        else:
            df['DelayMinutes'] = 0
    total = len(df)
    delayed_count = (df['DelayMinutes'] > 0).sum()
    not_delayed_count = total - delayed_count
    print(f"\n{label} stats:")
    print(f"  Total rows: {total}")
    print(f"  Delayed rows (>0 min): {delayed_count} ({delayed_count/total*100:.2f}%)")
    print(f"  Not delayed rows: {not_delayed_count} ({not_delayed_count/total*100:.2f}%)")
    print(f"  Average delay (all rows): {df['DelayMinutes'].mean():.2f} minutes")
    print(f"  Average delay (only delayed rows): {df.loc[df['DelayMinutes']>0, 'DelayMinutes'].mean():.2f} minutes")
    print(f"  Max delay: {df['DelayMinutes'].max():.2f} minutes")

print_stats(df_sample, "Sample (reference)")
print_stats(df_synth, "Synthetic BEFORE adjustment")

# 5) Decide which synthetic rows will be NOT delayed
n_total = len(df_synth)
target_not_delayed_count = int(round(n_total * target_not_delayed))
# Randomly select indexes to be NOT delayed
all_idx = np.array(df_synth.index)
not_delayed_idx = np.random.choice(all_idx, size=target_not_delayed_count, replace=False)

# 6) Initialize DelayMinutes and Delayed flag
df_synth['DelayMinutes'] = 0.0
df_synth['Delayed'] = False
df_synth['Delayed_Reason'] = df_synth.get('Delayed_Reason', pd.Series(index=df_synth.index, dtype=object)).fillna('Not Delayed')

# 7) For remaining rows (to be delayed), sample realistic delay minutes from sample_delays
delayed_idx = np.setdiff1d(all_idx, not_delayed_idx)
n_delayed = len(delayed_idx)
# Sample delays from the empirical sample distribution (with replacement)
sample_delay_values = sample_delays.values
assigned_delays = np.random.choice(sample_delay_values, size=n_delayed, replace=True)

# Optionally clip or enforce delays within certain bounds to avoid extreme outliers — choose strategy:
# Here we will keep the sample distribution but clip to a reasonable upper bound (e.g., 1275 in your sample).
# You can adjust clip_upper if you want to remove huge outliers.
clip_lower = 1.0   # minimal positive delay (minutes)
clip_upper = sample_delays.max()  # keep the sample's maximum; change if you want to reduce outliers
assigned_delays = np.clip(assigned_delays, clip_lower, clip_upper)

# Assign
df_synth.loc[delayed_idx, 'DelayMinutes'] = assigned_delays
df_synth.loc[delayed_idx, 'Delayed'] = True

# 8) Assign Delayed_Reason for delayed rows using sample's reason distribution
if 'Delayed_Reason' in df_sample.columns:
    # use reason_probs from real sample
    sample_reasons = df_sample['Delayed_Reason'].fillna('Unknown')
    # build probability vector from sample
    reason_probs = sample_reasons.value_counts(normalize=True)
    reasons = reason_probs.index.tolist()
    reason_weights = reason_probs.values
else:
    # reasons & weights already set above in defaults
    pass

# Sample reasons for delayed rows
chosen_reasons = np.random.choice(reasons, size=n_delayed, p=reason_weights, replace=True)
df_synth.loc[delayed_idx, 'Delayed_Reason'] = chosen_reasons
df_synth.loc[not_delayed_idx, 'Delayed_Reason'] = 'Not Delayed'

# 9) Update HospitalReachedTime based on AmbulanceDispatchTime + DelayMinutes
if 'AmbulanceDispatchTime' not in df_synth.columns:
    raise ValueError("Synthetic file must include AmbulanceDispatchTime column.")
# Ensure datetime
df_synth['AmbulanceDispatchTime'] = pd.to_datetime(df_synth['AmbulanceDispatchTime'], errors='coerce')
# If HospitalReachedTime exists, we will overwrite with adjusted values
df_synth['HospitalReachedTime'] = df_synth['AmbulanceDispatchTime'] + pd.to_timedelta(df_synth['DelayMinutes'], unit='m')

# 10) Save adjusted dataset
df_synth.to_excel(output_file, index=False)
print(f"\nAdjusted synthetic dataset saved to: {output_file}")

# 11) Print stats after change
print_stats(df_synth, "Synthetic AFTER adjustment")

# 12) Additional summary (counts of reasons)
print("\nDelayed_Reason counts in adjusted synthetic dataset (top 10):")
print(df_synth['Delayed_Reason'].value_counts().head(10))
