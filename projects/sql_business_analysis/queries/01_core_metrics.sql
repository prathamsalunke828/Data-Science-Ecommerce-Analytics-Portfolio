-- Core KPIs from the sample relational database
SELECT SUM(revenue) AS total_revenue, COUNT(*) AS order_count FROM orders;
SELECT p.description, SUM(oi.revenue) AS revenue FROM order_items oi JOIN products p ON oi.stock_code=p.stock_code GROUP BY p.stock_code, p.description ORDER BY revenue DESC LIMIT 10;
SELECT c.country, SUM(o.revenue) AS revenue, COUNT(*) AS orders FROM orders o JOIN customers c ON o.customer_id=c.customer_id GROUP BY c.country ORDER BY revenue DESC;
