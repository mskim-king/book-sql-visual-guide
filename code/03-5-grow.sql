SELECT c.name, COUNT(*) AS 행수, COUNT(DISTINCT o.order_id) AS 주문수
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
JOIN order_items i ON i.order_id = o.order_id
GROUP BY c.customer_id, c.name
ORDER BY c.customer_id;
