SELECT o.order_id, c.name
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.customer_id AND c.city = '서울'
ORDER BY o.order_id;
