-- Average order value and repeat customer rate
SELECT AVG(revenue) AS average_order_value, MAX(revenue) AS largest_order FROM orders;
SELECT AVG(order_count) AS average_orders_per_customer FROM (SELECT customer_id, COUNT(*) AS order_count FROM orders WHERE customer_id IS NOT NULL GROUP BY customer_id);
