import os
import sys
from pathlib import Path

import psycopg2
from dotenv import load_dotenv

load_dotenv(".env")

query = Path("sql/checks/quality_checks.sql").read_text(encoding="utf-8")

conn = psycopg2.connect(
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "5440")),
    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD"),
)
with conn, conn.cursor() as cur:
    cur.execute(query)
    results = cur.fetchall()
conn.close()

failed = False
for check_name, failed_rows in results:
    status = "PASS" if failed_rows == 0 else "FAIL"
    print(f"{status}  {check_name}: {failed_rows}")
    if failed_rows:
        failed = True

if failed:
    sys.exit(1)