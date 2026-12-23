SELECT a.order_id FROM orders a JOIN orders b ON a.customer_id = b.customer_id AND a.order_id = b.order_id ORDER BY a.order_id;
