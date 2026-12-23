SELECT COUNT(*) AS 행수, COUNT(DISTINCT o.order_id) AS 주문수
FROM orders o
JOIN order_items i ON o.order_id = i.order_id;
