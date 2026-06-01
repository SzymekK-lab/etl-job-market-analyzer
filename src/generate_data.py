from faker import Faker
import pandas as pd
import random
from pathlib import Path

fake = Faker()

jobs = [
    "Data Engineer",
    "Backend Developer",
    "Python Developer",
    "Data Analyst",
    "BI Developer"
]

tech_stack = [
    "Python",
    "python",
    "PYTHON",
    "Sql",
    "SQL",
    "sql",
    "Docker",
    "docker",
    "PostgreSQL"
]

data = []

for _ in range(1000):

    if random.random() < 0.15:
        salary_from = None
        salary_to = None
    else:
        salary_from = random.randint(8000, 18000)
        salary_to = salary_from + random.randint(2000, 12000)

    location = random.choice(
        ["Warszawa", "Kraków", "Wrocław", "Poznań", "Gdańsk", None]
    )

    data.append({
        "title": random.choice(jobs),
        "company": fake.company(),
        "location": location,
        "salary_from": salary_from,
        "salary_to": salary_to,
        "technologies": ",".join(
            random.sample(tech_stack, random.randint(2, 5))
        )
    })

duplicates = random.sample(data, 50)
data.extend(duplicates)

df = pd.DataFrame(data)

output_path = Path(__file__).parent.parent / "data" / "jobs.csv"

df.to_csv(output_path, index=False)

print(f"Generated {len(df)} jobs")