-- Product Analytics KPIs
-- Table assumed: orders
-- Columns: order_id, customer_id, order_date, amount

-- Total Orders
-- SELECT COUNT(DISTINCT order_id) AS total_orders
-- FROM orders;

-- Total Revenue
-- SELECT SUM(amount) AS total_revenue
-- FROM orders;

-- Active Customers
-- SELECT COUNT(DISTINCT customer_id) AS active_customers
-- FROM orders;

-- Average Order Value (AOV)
-- SELECT
--   SUM(amount) * 1.0 / COUNT(DISTINCT order_id) AS aov
-- FROM orders;

-- Example validation query (SQLite-compatible)
SELECT COUNT(DISTINCT order_id) AS total_orders
FROM orders;
