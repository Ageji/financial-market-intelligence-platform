import os
from pathlib import Path

import pandas as pd
import psycopg2
from dotenv import load_dotenv
from psycopg2.extras import execute_values

load_dotenv()

SQL = """
INSERT INTO raw.stock_prices
    (ticker, price_date, open, high, low, close, volume)
VALUES %s
ON CONFLICT (ticker, price_date) DO UPDATE SET
    open = EXCLUDED.open, high = EXCLUDED.high, low = EXCLUDED.low,
    close = EXCLUDED.close, volume = EXCLUDED.volume, loaded_at = now()
"""

latest = sorted(Path("data/raw").glob("prices_*.csv"))[-1]
df = pd.read_csv(latest)
df["Date"] = df["Date"].str[:10]
columns = ["ticker", "Date", "Open", "High", "Low", "Close", "Volume"]
rows = df[columns].astype(object).values.tolist()

conn = psycopg2.connect(
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "5440")),
    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD")
)
with conn, conn.cursor() as cur:
    execute_values(cur, SQL, rows)
conn.close()

print(f"Loaded {len(rows)} rows from {latest.name}")