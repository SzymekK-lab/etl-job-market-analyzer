import pandas as pd
from pathlib import Path

csv_path = Path(__file__).parent.parent / "data" / "jobs.csv"

df = pd.read_csv(csv_path)

initial_rows = len(df)

df = df.drop_duplicates()

df["location"] = df["location"].fillna("Remote / Unknown")

df["technologies"] = (
    df["technologies"]
    .str.replace("python", "Python", regex=False)
    .str.replace("PYTHON", "Python", regex=False)
    .str.replace("sql", "SQL", regex=False)
    .str.replace("Sql", "SQL", regex=False)
)

df["title"] = df["title"].str.strip()

df = df.dropna(
    subset=["salary_from", "salary_to"]
)

df["avg_salary"] = (
    df["salary_from"] + df["salary_to"]
) / 2

output_path = (
    Path(__file__).parent.parent
    / "data"
    / "jobs_cleaned.csv"
)

df.to_csv(output_path, index=False)

final_rows = len(df)

print(f"Rows before cleaning: {initial_rows}")
print(f"Rows after cleaning: {final_rows}")
print(f"Removed rows: {initial_rows - final_rows}")