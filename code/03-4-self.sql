SELECT a.name AS 고객1, b.name AS 고객2, a.city
FROM customers a
JOIN customers b ON a.city = b.city AND a.customer_id < b.customer_id
ORDER BY a.customer_id;
