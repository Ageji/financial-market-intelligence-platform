# Financial Market Intelligence Platform

A data pipeline that collects daily stock prices for 10 US companies, stores them in PostgreSQL and checks their quality.

**Tickers:** AAPL, MSFT, NVDA, AMZN, GOOGL, JPM, GS, V, KO, TSLA

## How it works

Yahoo Finance → CSV file → PostgreSQL (`raw` schema) → quality checks

## Tools

Python, pandas, yfinance (unofficial Yahoo Finance library), PostgreSQL 16, Docker

## How to run (Windows PowerShell)

1. Create a `.env` file in the project folder:

   ```
   POSTGRES_USER=your_user
   POSTGRES_PASSWORD=your_password
   POSTGRES_DB=market_intel
   ```

2. Install the packages and start the database:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   docker compose up -d
   ```

3. Once the database is healthy, run the pipeline:

   ```powershell
   python src\ingestion\prices.py
   python src\ingestion\load_prices.py
   python src\ingestion\run_checks.py
   ```

## Data quality checks

- No missing values
- Prices are greater than zero
- High and low are consistent with open and close
- Volume is not negative

## Orchestration with Airflow (in progress)

The DAG `stock_pipeline` runs three tasks in order:

extract → load → check

It is scheduled for 23:00 UTC on weekdays. If one task fails, the tasks after it do not run.

### Networking note

- From my laptop, the scripts connect to PostgreSQL at `localhost:5440`.
- From inside Docker, Airflow connects at `postgres:5432`.

The scripts read `DB_HOST` and `DB_PORT`, so the same code works in both places.

## Next steps

- Test the Airflow pipeline
- Build a star schema with dbt
- Create Power BI and Streamlit dashboards
- Add news ingestion with Kafka and Spark