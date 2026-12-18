# ==========================================
# AIRPULSE AIRLINE ANALYTICS
# DATA PROFILING
# ==========================================

import pandas as pd
from pathlib import Path

# 1. Set project folders
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_FILE = BASE_DIR / "01_Dataset" / "Processed" / "airpulse_cleaned.csv"

REPORTS_DIR = BASE_DIR / "07_Reports"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

# 2. Load cleaned dataset
print("AIRPULSE AIRLINE ANALYTICS")
print("Loading cleaned dataset...")

df = pd.read_csv(DATA_FILE, low_memory=False)

# 3. Basic dataset information
print("\n========== DATASET OVERVIEW ==========")
print("Dataset shape:", df.shape)
print("Total rows:", len(df))
print("Total columns:", len(df.columns))
print("Duplicate rows:", df.duplicated().sum())

# 4. Create column profiling report
profile = pd.DataFrame({
    "Column": df.columns,
    "Data_Type": df.dtypes.astype(str).values,
    "Non_Null_Count": df.notna().sum().values,
    "Missing_Count": df.isna().sum().values,
    "Missing_Percentage": (
        df.isna().mean().values * 100
    ).round(2),
    "Unique_Values": df.nunique().values
})

profile_file = REPORTS_DIR / "column_profile.csv"
profile.to_csv(profile_file, index=False)

# 5. Create missing values report
missing_report = profile[
    profile["Missing_Count"] > 0
].sort_values(
    "Missing_Percentage",
    ascending=False
)

missing_file = REPORTS_DIR / "profiling_missing_values.csv"
missing_report.to_csv(missing_file, index=False)

# 6. Create numerical summary
numeric_summary = df.describe(
    include="number"
).transpose()

numeric_file = REPORTS_DIR / "numeric_summary.csv"
numeric_summary.to_csv(numeric_file)

# 7. Display final results
print("\n========== DATA PROFILING SUMMARY ==========")

print("Dataset shape:", df.shape)
print("Duplicate rows:", df.duplicated().sum())
print("Total missing values:", df.isna().sum().sum())

print("\nTop 15 columns with missing values:")
print(
    missing_report.head(15).to_string(index=False)
)

# 8. Display saved reports
print("\nReports saved successfully!")

print("Column profile:", profile_file)
print("Missing values report:", missing_file)
print("Numeric summary:", numeric_file)

print("\nAIRPULSE DATA PROFILING COMPLETED!")