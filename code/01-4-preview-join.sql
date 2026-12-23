SELECT o.order_id, i.product_id, i.qty
FROM orders o
JOIN order_items i ON o.order_id = i.order_id
ORDER BY o.order_id, i.product_id;
