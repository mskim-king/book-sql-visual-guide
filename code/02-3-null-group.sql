SELECT customer_id, COUNT(*) AS 주문수 FROM orders GROUP BY customer_id ORDER BY customer_id;
