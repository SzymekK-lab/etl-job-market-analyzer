# ETL Job Market Analyzer

End-to-End Data Engineering project built with Python, PostgreSQL, Docker and Streamlit.

## Project Overview

This project simulates a real-world ETL pipeline for job market analysis.

The pipeline:

- Generates job offers data
- Cleans and transforms data
- Loads data into PostgreSQL
- Performs SQL analysis
- Visualizes results in Streamlit Dashboard

---

## Architecture

```text
Generated Data (CSV)
        │
        ▼
generate_data.py
        │
        ▼
transform.py
        │
        ▼
jobs_cleaned.csv
        │
        ▼
load.py
        │
        ▼
PostgreSQL (Docker)
        │
        ▼
Streamlit Dashboard
```

---

## Technologies

- Python
- Pandas
- PostgreSQL
- SQLAlchemy
- Docker
- Streamlit
- SQL

---

## Data Transformations

- Removed duplicate records
- Handled missing locations
- Standardized technology names
- Removed records with missing salary data
- Calculated average salary metric

---

## Dashboard Features

- Total job offers
- Average salary
- Jobs by role
- Top technologies
- Jobs by city
- Salary by role
- City filter

---

## Dashboard Preview

![img.png](img.png)

![img_1.png](img_1.png)

![img_2.png](img_2.png)
---

## How to Run

```bash
docker compose up -d

python src/main.py

streamlit run dashboard/app.py
```