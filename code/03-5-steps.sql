SELECT COUNT(*) AS 주문 FROM orders;
SELECT COUNT(*) AS 주문_상품 FROM orders o JOIN order_items i ON i.order_id = o.order_id;
SELECT COUNT(*) AS 상품까지 FROM orders o JOIN order_items i ON i.order_id = o.order_id JOIN products p ON p.product_id = i.product_id;
SELECT COUNT(*) AS 고객까지_INNER FROM orders o JOIN order_items i ON i.order_id = o.order_id JOIN products p ON p.product_id = i.product_id JOIN customers c ON c.customer_id = o.customer_id;
SELECT COUNT(*) AS 고객까지_LEFT FROM orders o JOIN order_items i ON i.order_id = o.order_id JOIN products p ON p.product_id = i.product_id LEFT JOIN customers c ON c.customer_id = o.customer_id;
