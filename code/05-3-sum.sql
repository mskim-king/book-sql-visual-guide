SELECT order_id, product_id, qty,
       SUM(qty) OVER (PARTITION BY order_id) AS 주문합계,
       SUM(qty) OVER (ORDER BY order_id, product_id) AS 누적
FROM order_items
ORDER BY order_id, product_id;
