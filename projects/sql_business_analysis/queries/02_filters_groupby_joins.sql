-- WHERE and ORDER BY
SELECT * FROM products WHERE unit_price > 50 ORDER BY unit_price DESC LIMIT 20;
-- GROUP BY customer activity
SELECT customer_id, COUNT(*) AS orders, SUM(revenue) AS revenue FROM orders WHERE customer_id IS NOT NULL GROUP BY customer_id ORDER BY revenue DESC LIMIT 20;
-- JOIN order and customer tables
SELECT c.customer_id, c.country, o.invoice, o.invoice_date, o.revenue FROM customers c JOIN orders o ON c.customer_id=o.customer_id ORDER BY o.revenue DESC LIMIT 25;
