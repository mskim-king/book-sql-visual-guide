SELECT product_id, SUM(qty) AS 총수량 FROM order_items GROUP BY product_id HAVING SUM(qty) >= 4 ORDER BY product_id;
