WITH 주문금액 AS (
  SELECT i.order_id, SUM(p.price * i.qty) AS 금액
  FROM order_items i JOIN products p ON p.product_id = i.product_id
  GROUP BY i.order_id
),
고객합계 AS (
  SELECT o.customer_id, SUM(a.금액) AS 총금액
  FROM orders o JOIN 주문금액 a ON a.order_id = o.order_id
  WHERE o.status = '완료' AND o.customer_id IS NOT NULL
  GROUP BY o.customer_id
)
SELECT c.name, g.총금액 FROM 고객합계 g JOIN customers c ON c.customer_id = g.customer_id ORDER BY g.총금액 DESC;
