WITH 주문금액 AS (
  SELECT i.order_id, SUM(p.price * i.qty) AS 금액
  FROM order_items i JOIN products p ON p.product_id = i.product_id
  GROUP BY i.order_id
)
SELECT o.order_id, c.name, a.금액
FROM orders o
JOIN 주문금액 a ON a.order_id = o.order_id
LEFT JOIN customers c ON c.customer_id = o.customer_id
WHERE o.status = '완료'
ORDER BY o.order_id;
