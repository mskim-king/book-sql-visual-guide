SELECT o.order_id, c.name AS 고객, SUM(p.price * i.qty) AS 주문금액
FROM orders o
LEFT JOIN customers c ON c.customer_id = o.customer_id
JOIN order_items i ON i.order_id = o.order_id
JOIN products p ON p.product_id = i.product_id
WHERE o.status = '완료'
GROUP BY o.order_id, c.name
ORDER BY o.order_id;
