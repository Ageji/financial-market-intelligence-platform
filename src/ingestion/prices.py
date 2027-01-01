from datetime import date
from pathlib import Path

import pandas as pd
import yfinance as yf

TICKERS = ["AAPL", "MSFT", "NVDA", "AMZN", "GOOGL",
           "JPM", "GS", "V", "KO", "TSLA"]
OUTPUT_DIR = Path("data/raw")


def fetch_prices(ticker):
    df = yf.Ticker(ticker).history(period="1mo")
    if df.empty:
        raise ValueError("no data returned")
    df = df.reset_index()
    df["ticker"] = ticker
    return df


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    frames = []
    for ticker in TICKERS:
        try:
            frames.append(fetch_prices(ticker))
            print(f"OK      {ticker}")
        except Exception as error:
            print(f"FAILED  {ticker}: {error}")

    if not frames:
        print("Nothing downloaded.")
        return

    path = OUTPUT_DIR / f"prices_{date.today()}.csv"
    pd.concat(frames).to_csv(path, index=False)
    print(f"Saved to {path}")


if __name__ == "__main__":
    main()