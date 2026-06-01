import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql://admin:admin123@localhost:5432/jobs_db"
)

df = pd.read_sql("SELECT * FROM jobs", engine)

st.title("📊 ETL Job Market Analyzer")

st.metric("Liczba ofert", len(df))

st.metric(
    "Średnia pensja",
    f"{round(df['avg_salary'].mean(), 0):,.0f} PLN"
)

st.subheader("Oferty wg stanowiska")

jobs_count = (
    df["title"]
    .value_counts()
    .reset_index()
)

st.bar_chart(
    jobs_count.set_index("title")
)

st.subheader("🔥 Najpopularniejsze technologie")

tech_series = (
    df["technologies"]
    .str.split(",")
    .explode()
)

tech_count = (
    tech_series
    .value_counts()
    .sort_values(ascending=False)
)

st.bar_chart(tech_count)

st.subheader("🏙️ Oferty wg miasta")

city_count = df["location"].value_counts()

st.bar_chart(city_count)

st.subheader("💰 Średnie wynagrodzenie wg stanowiska")

salary_by_role = (
    df.groupby("title")["avg_salary"]
    .mean()
    .sort_values(ascending=False)
)

st.bar_chart(salary_by_role)

cities = ["Wszystkie"] + sorted(df["location"].unique())

selected_city = st.sidebar.selectbox(
    "Miasto",
    cities
)

if selected_city != "Wszystkie":
    df = df[df["location"] == selected_city]