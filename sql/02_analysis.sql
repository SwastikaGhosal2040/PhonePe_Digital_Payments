-- Analysis queries. Tested on SQLite. Standard SQL with window functions.
-- Load the tables first: python scripts/load_to_db.py
-- 1 lakh crore = 1e12 rupees

-- Q1. Yearly value, count, average transaction value and value growth (2026 is Q1-Q2 only)
WITH yearly AS (
    SELECT year, SUM(amount) AS amount, SUM(txn_count) AS txns
    FROM map_trans
    GROUP BY year
)
SELECT year,
       amount / 1e12 AS value_lakh_crore,
       txns / 1e9 AS txns_billion,
       amount / txns AS avg_txn_value,
       CASE WHEN year <= 2025
            THEN 100.0 * (amount / LAG(amount) OVER (ORDER BY year) - 1) END AS yoy_pct
FROM yearly
ORDER BY year;

-- Q2. Share of transaction count by type
SELECT year,
       transaction_type,
       100.0 * SUM(txn_count) / SUM(SUM(txn_count)) OVER (PARTITION BY year) AS share_pct
FROM agg_trans
GROUP BY year, transaction_type
ORDER BY year, transaction_type;

-- Q3. Top 10 states by 2025 value
SELECT state,
       SUM(amount) / 1e12 AS value_lakh_crore,
       100.0 * SUM(amount) / SUM(SUM(amount)) OVER () AS share_pct
FROM map_trans
WHERE year = 2025
GROUP BY state
ORDER BY value_lakh_crore DESC
LIMIT 10;

-- Q4. Top 10 districts by 2025 value
SELECT district, state, SUM(amount) / 1e12 AS value_lakh_crore
FROM map_trans
WHERE year = 2025
GROUP BY state, district
ORDER BY value_lakh_crore DESC
LIMIT 10;

-- Q5. State value growth, 2024 to 2025
SELECT state,
       100.0 * (SUM(CASE WHEN year = 2025 THEN amount END)
              / SUM(CASE WHEN year = 2024 THEN amount END) - 1) AS yoy_pct
FROM map_trans
WHERE year IN (2024, 2025)
GROUP BY state
ORDER BY yoy_pct DESC;

-- Q6. Users per merchant, latest quarter (high = merchant onboarding gap)
SELECT u.state,
       u.registered_count AS users,
       m.registered_count AS merchants,
       1.0 * u.registered_count / m.registered_count AS users_per_merchant
FROM agg_user u
JOIN agg_merchant m
  ON m.state = u.state AND m.year = u.year AND m.quarter = u.quarter
WHERE u.year = 2026 AND u.quarter = 2
ORDER BY users_per_merchant DESC;

-- Q7. Check: state-quarters where district counts do not add up to the state total (expect 0 rows)
WITH d AS (
    SELECT state, year, quarter, SUM(txn_count) AS n FROM map_trans GROUP BY state, year, quarter
), s AS (
    SELECT state, year, quarter, SUM(txn_count) AS n FROM agg_trans GROUP BY state, year, quarter
)
SELECT s.state, s.year, s.quarter, s.n AS state_total, d.n AS district_total
FROM s
LEFT JOIN d ON d.state = s.state AND d.year = s.year AND d.quarter = s.quarter
WHERE d.n IS NULL OR d.n <> s.n;
