SELECT product_id, SUM(qty) AS 총수량 FROM order_items GROUP BY product_id ORDER BY product_id;
