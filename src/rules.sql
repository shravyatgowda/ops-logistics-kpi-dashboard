SELECT 'missing_value' rule, order_id, zone FROM orders WHERE value IS NULL;
SELECT 'duplicate_order' rule, order_id, zone FROM orders GROUP BY order_id HAVING COUNT(*)>1;
