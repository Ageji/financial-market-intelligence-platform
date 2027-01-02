CREATE TABLE IF NOT EXISTS raw.stock_prices (
    ticker      TEXT NOT NULL,
    price_date  DATE NOT NULL,
    open        NUMERIC,
    high        NUMERIC,
    low         NUMERIC,
    close       NUMERIC,
    volume      BIGINT,
    loaded_at   TIMESTAMPTZ DEFAULT now(),
    PRIMARY KEY (ticker, price_date)
);