from pathlib import Path
import pandas as pd

# 1. Find the main project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# 2. Locate the original CSV dataset
RAW_DIR = PROJECT_DIR / "01_Dataset" / "Raw"
csv_files = list(RAW_DIR.glob("*.csv"))

if len(csv_files) == 0:
    raise FileNotFoundError(
        f"No CSV file found inside: {RAW_DIR}"
    )

if len(csv_files) > 1:
    raise RuntimeError(
        f"Multiple CSV files found: {csv_files}. "
        "Keep the correct dataset in the Raw folder."
    )

file_path = csv_files[0]

print("AIRPULSE DATA CLEANING STARTED")
print("Loading:", file_path.name)

# 3. Load the original dataset
df = pd.read_csv(file_path, low_memory=False)

print("\nOriginal dataset shape:", df.shape)

# 4. Standardise column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_", regex=False)
    .str.replace(r"[^a-zA-Z0-9_]", "", regex=True)
)

# 5. Check missing values
missing_report = pd.DataFrame({
    "column": df.columns,
    "missing_values": df.isnull().sum().values,
    "missing_percentage": (
        df.isnull().mean().values * 100
    ).round(2)
})

# 6. Count and remove exact duplicate rows
duplicate_count = df.duplicated().sum()
df = df.drop_duplicates()

# 7. Create output folders
processed_dir = PROJECT_DIR / "01_Dataset" / "Processed"
reports_dir = PROJECT_DIR / "07_Reports"

processed_dir.mkdir(parents=True, exist_ok=True)
reports_dir.mkdir(parents=True, exist_ok=True)

# 8. Save cleaned dataset
output_file = processed_dir / "airpulse_cleaned.csv"
df.to_csv(output_file, index=False)

# 9. Save missing-value report
missing_file = reports_dir / "missing_values_report.csv"
missing_report.to_csv(missing_file, index=False)

# 10. Display final results
print("\n========== CLEANING SUMMARY ==========")
print("Original rows:", len(df) + duplicate_count)
print("Final dataset shape:", df.shape)
print("Duplicate rows removed:", duplicate_count)
print("Columns:", len(df.columns))
print("Missing values:", int(df.isnull().sum().sum()))

print("\nCleaned dataset saved at:")
print(output_file)

print("\nMissing-value report saved at:")
print(missing_file)

print("\nAIRPULSE DATA CLEANING COMPLETED!")