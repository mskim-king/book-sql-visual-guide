SELECT o.order_id, c.name
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE c.city = '서울' AND o.status = '완료'
ORDER BY o.order_id;
