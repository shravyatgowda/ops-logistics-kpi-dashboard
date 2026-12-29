-- check: duplicate_orders
SELECT order_id, COUNT(*) AS copies FROM orders GROUP BY order_id HAVING COUNT(*) > 1;
-- check: missing_value
SELECT * FROM orders WHERE value_inr IS NULL;
-- check: zone_on_time
SELECT zone, ROUND(AVG(on_time = 'yes') * 100, 1) AS on_time_pct FROM (SELECT DISTINCT * FROM orders) GROUP BY zone ORDER BY on_time_pct;
