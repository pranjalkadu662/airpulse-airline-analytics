# ==========================================
# AIRPULSE AIRLINE ANALYTICS
# EXPLORATORY DATA ANALYSIS
# ==========================================

import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_FILE = BASE_DIR / "01_Dataset" / "Processed" / "airpulse_cleaned.csv"
REPORTS_DIR = BASE_DIR / "07_Reports"
CHARTS_DIR = REPORTS_DIR / "Charts"

CHARTS_DIR.mkdir(parents=True, exist_ok=True)

print("AIRPULSE DATA ANALYSIS STARTED")

# Load dataset
df = pd.read_csv(DATA_FILE, low_memory=False)

print("\nDataset shape:", df.shape)

# Convert available date columns
for col in ["flight_date", "fl_date", "date"]:
    if col in df.columns:
        df[col] = pd.to_datetime(df[col], errors="coerce")
        print("Date column found:", col)
        break

# 1. Numeric summary
df.describe().T.to_csv(
    REPORTS_DIR / "analysis_summary.csv"
)

# 2. Missing values analysis
df.isnull().sum().sort_values(
    ascending=False
).to_csv(REPORTS_DIR / "analysis_missing_values.csv")

# 3. Analyze airline/carrier information
carrier_col = next(
    (c for c in ["carrier", "airline", "op_unique_carrier",
                 "op_carrier", "unique_carrier"]
     if c in df.columns),
    None
)

if carrier_col:
    carrier_counts = df[carrier_col].value_counts().head(15)
    carrier_counts.to_csv(
        REPORTS_DIR / "airline_flight_counts.csv"
    )

    carrier_counts.plot(kind="bar", figsize=(12, 6))
    plt.title("Top 15 Airlines by Flight Count")
    plt.xlabel("Airline")
    plt.ylabel("Number of Flights")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "airline_flight_counts.png")
    plt.close()

# 4. Analyze cancellation data
cancel_col = next(
    (c for c in ["cancelled", "canceled", "cancellation"]
     if c in df.columns),
    None
)

if cancel_col:
    print("\nCancellation summary:")
    print(df[cancel_col].value_counts(dropna=False))

# 5. Analyze arrival delays
delay_col = next(
    (c for c in ["arr_delay", "arrival_delay",
                 "arr_delay_minutes"]
     if c in df.columns),
    None
)

if delay_col:
    delays = pd.to_numeric(df[delay_col], errors="coerce")

    print("\nAverage arrival delay:", round(delays.mean(), 2))

    delays.describe().to_csv(
        REPORTS_DIR / "arrival_delay_summary.csv"
    )

    delays.dropna().clip(lower=-120, upper=300).hist(
        bins=50, figsize=(10, 6)
    )
    plt.title("Arrival Delay Distribution")
    plt.xlabel("Arrival delay (minutes)")
    plt.ylabel("Number of flights")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "arrival_delay_distribution.png")
    plt.close()

# 6. Analyze airport performance
airport_col = next(
    (c for c in ["origin", "origin_airport", "origin_airport_id"]
     if c in df.columns),
    None
)

if airport_col:
    airport_counts = df[airport_col].value_counts().head(15)
    airport_counts.to_csv(
        REPORTS_DIR / "top_airports.csv"
    )

# 7. Final results
print("\n========== ANALYSIS COMPLETED ==========")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Carrier column:", carrier_col)
print("Cancellation column:", cancel_col)
print("Delay column:", delay_col)
print("Airport column:", airport_col)
print("\nReports saved in:", REPORTS_DIR)
print("Charts saved in:", CHARTS_DIR)

print("\nAIRPULSE PYTHON ANALYSIS SUCCESSFUL!")