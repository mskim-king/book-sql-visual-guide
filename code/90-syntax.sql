SELECT name, city FROM customers WHERE city = '서울' ORDER BY customer_id;
SELECT city, COUNT(*) AS 인원 FROM customers GROUP BY city HAVING COUNT(*) >= 2;
SELECT c.name, o.order_id FROM customers c INNER JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id <= 102 ORDER BY o.order_id;
SELECT c.name, o.order_id FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id WHERE c.customer_id >= 4 ORDER BY c.customer_id;
SELECT name FROM customers WHERE customer_id IN (SELECT customer_id FROM orders WHERE status = '취소');
SELECT name, price FROM products WHERE price BETWEEN 2000 AND 10000 ORDER BY price;
SELECT name FROM products WHERE name LIKE '머%';
SELECT name, price FROM products ORDER BY price DESC LIMIT 1;
