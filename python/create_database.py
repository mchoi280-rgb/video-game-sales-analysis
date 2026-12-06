import pandas as pd
import sqlite3
from pathlib import Path

# Locate the project folders
project_folder = Path(__file__).resolve().parents[1]
data_folder = project_folder / "data"

# Load the cleaned datasets
games = pd.read_csv(data_folder / "cleaned_games.csv")
sales = pd.read_csv(data_folder / "cleaned_sales.csv")

# Create a SQLite database
db_path = data_folder / "video_game_sales.db"
conn = sqlite3.connect(db_path)

# Import the datasets into SQL tables
games.to_sql("games", conn, if_exists="replace", index=False)
sales.to_sql("sales", conn, if_exists="replace", index=False)

# Verify that the data was imported
print("Database created successfully!")

print("\nTotal game records:")
print(pd.read_sql_query("SELECT COUNT(*) FROM games", conn))

print("\nRecords with reported sales:")
print(pd.read_sql_query("SELECT COUNT(*) FROM sales", conn))

conn.close()
