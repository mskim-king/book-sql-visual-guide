SELECT customer_id, COUNT(*) AS 주문수 FROM orders WHERE status = '완료' GROUP BY customer_id HAVING COUNT(*) >= 2 ORDER BY customer_id;
