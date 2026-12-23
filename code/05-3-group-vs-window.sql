SELECT order_id, SUM(qty) AS 주문합계 FROM order_items GROUP BY order_id ORDER BY order_id;
