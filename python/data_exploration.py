import pandas as pd
from pathlib import Path

# Load the video game sales data
data_path = Path(__file__).resolve().parents[1] / "data" / "vgchartz-2024.csv"
df = pd.read_csv(data_path)

# Preview the first five rows
print("First five rows:")
print(df.head())

# Check the size of the dataset
print("\nDataset size:")
print(df.shape)

# Check column names and data types
print("\nDataset information:")
df.info()

# Check for missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check for duplicate rows
print("\nDuplicate rows:")
print(df.duplicated().sum())

# Summarize numerical data
print("\nSummary statistics:")
print(df.describe())
