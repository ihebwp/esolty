import requests
import pandas as pd
import json
from pathlib import Path

# ==================================
# ESOLTY - PVGIS DATA COLLECTION
# ==================================

LATITUDE = 36.86
LONGITUDE = 10.16

START_YEAR = 2020
END_YEAR = 2023

PEAK_POWER = 5
SYSTEM_LOSS = 14

BASE_DIR = Path(__file__).resolve().parents[2]

RAW_DIR = BASE_DIR / "data" / "raw"

RAW_DIR.mkdir(parents=True, exist_ok=True)

# PVGIS API endpoint

URL = (
    "https://re.jrc.ec.europa.eu/api/v5_3/seriescalc"
)

# API parameters

params = {
    "lat": LATITUDE,
    "lon": LONGITUDE,
    "startyear": START_YEAR,
    "endyear": END_YEAR,
    "pvcalculation": 1,
    "peakpower": PEAK_POWER,
    "loss": SYSTEM_LOSS,
    "angle": 30,
    "aspect": 0,
    "outputformat": "json"
}

print("Connecting to PVGIS...")

response = requests.get(
    URL,
    params=params,
    timeout=120
)

response.raise_for_status()

data = response.json()

# Save original JSON response

json_path = RAW_DIR / "pvgis_ariana_raw.json"

with open(json_path, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

print("Original JSON saved.")

# Extract hourly information

hourly_data = data["outputs"]["hourly"]

df = pd.DataFrame(hourly_data)

# Preserve original timestamp

df["timestamp_original"] = df["time"]

# Convert timestamp

df["timestamp"] = pd.to_datetime(
    df["time"],
    format="%Y%m%d:%H%M",
    errors="coerce"
)

# Sort chronologically

df = df.sort_values("timestamp")

# Save CSV

csv_path = RAW_DIR / "pvgis_ariana_2020_2023.csv"

df.to_csv(csv_path, index=False)

# Display information

print("\nDATA COLLECTION SUCCESSFUL")

print("\nDataset dimensions:")
print(df.shape)

print("\nAvailable columns:")
print(df.columns.tolist())

print("\nFirst observations:")
print(df.head())

print("\nDataset information:")
print(df.info())

print("\nSaved to:")
print(csv_path)