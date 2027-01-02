SELECT 'missing values' AS check_name, COUNT(*) AS failed_rows
FROM raw.stock_prices
WHERE open IS NULL OR high IS NULL OR low IS NULL
   OR close IS NULL OR volume IS NULL

UNION ALL
SELECT 'price not positive', COUNT(*)
FROM raw.stock_prices
WHERE LEAST(open, high, low, close) <= 0

UNION ALL
SELECT 'high or low inconsistent', COUNT(*)
FROM raw.stock_prices
WHERE high < GREATEST(open, close, low)
   OR low > LEAST(open, close, high)

UNION ALL
SELECT 'negative volume', COUNT(*)
FROM raw.stock_prices
WHERE volume < 0;