SELECT c.name, p.name AS 상품
FROM customers c
CROSS JOIN products p
WHERE c.customer_id = 1
ORDER BY p.product_id;
