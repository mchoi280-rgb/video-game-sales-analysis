import pandas as pd
from pathlib import Path

# Load the original dataset
data_folder = Path(__file__).resolve().parents[1] / "data"
df = pd.read_csv(data_folder / "vgchartz-2024.csv")

print("Original dataset size:", df.shape)

# Remove the image column since it isn't needed
df = df.drop(columns=["img"])

# Remove exact duplicate records
df = df.drop_duplicates()

# Clean extra spaces from text columns
text_columns = ["title", "console", "genre", "publisher", "developer"]

for column in text_columns:
    df[column] = df[column].str.strip()

# Convert date columns to datetime
df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
df["last_update"] = pd.to_datetime(df["last_update"], errors="coerce")

# Create a release year column for trend analysis
df["release_year"] = df["release_date"].dt.year.astype("Int64")

# Keep missing sales values instead of treating them as zero
sales_df = df.dropna(subset=["total_sales"]).copy()

# Check the results after cleaning
print("\nCleaned dataset size:", df.shape)
print("Records with reported sales:", len(sales_df))

print("\nRemaining missing values:")
print(df.isnull().sum())

# Save both datasets for later analysis
df.to_csv(data_folder / "cleaned_games.csv", index=False)
sales_df.to_csv(data_folder / "cleaned_sales.csv", index=False)

print("\nData cleaning complete!")
