SELECT c.name, t.주문수
FROM customers c
JOIN (SELECT customer_id, COUNT(*) AS 주문수 FROM orders GROUP BY customer_id) t
  ON t.customer_id = c.customer_id
ORDER BY c.customer_id;
