import pandas as pd
from sqlalchemy import create_engine

DB_URL = "postgresql+psycopg2://admin:admin@localhost:5432/ksefdb"
CSV_PATH = "data/processed/invoices.csv"

engine = create_engine(DB_URL)

print("Loading parsed invoices...")

df = pd.read_csv(CSV_PATH)

df.to_sql(
    "invoices",
    engine,
    if_exists="replace",
    index=False
)

print("Loaded invoices to PostgreSQL:", len(df))
