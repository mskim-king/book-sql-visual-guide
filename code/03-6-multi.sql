SELECT o.order_id, c.name AS 고객, p.name AS 상품, i.qty, p.price * i.qty AS 금액
FROM orders o
LEFT JOIN customers c ON c.customer_id = o.customer_id
JOIN order_items i ON i.order_id = o.order_id
JOIN products p ON p.product_id = i.product_id
ORDER BY o.order_id, p.product_id;
