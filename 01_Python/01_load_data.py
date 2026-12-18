import pandas as pd

print("AIRPULSE AIRLINE ANALYTICS")
print("Loading dataset...")

file_path = r"C:\Users\VICTUS\OneDrive\Desktop\AIRPULSE_AIRLINE_ANALYTICS\01_Dataset\Raw\airline_2025_01.csv.csv"

df = pd.read_csv(file_path)

print("\nDataset loaded successfully!")
print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()