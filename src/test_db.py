from sqlalchemy import create_engine
import pandas as pd

engine = create_engine(
    "postgresql://admin:admin123@localhost:5432/jobs_db"
)

query = """
SELECT *
FROM jobs
LIMIT 10;
"""

df = pd.read_sql(query, engine)

print(df)