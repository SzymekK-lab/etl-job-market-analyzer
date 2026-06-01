import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

DATABASE_URL = (
    "postgresql://admin:admin123@localhost:5432/jobs_db"
)

engine = create_engine(DATABASE_URL)

csv_path = Path(__file__).parent.parent / "data" / "jobs_cleaned.csv"

df = pd.read_csv(csv_path)

df.to_sql(
    "jobs",
    engine,
    if_exists="replace",
    index=False
)

print(f"Loaded {len(df)} rows to PostgreSQL")