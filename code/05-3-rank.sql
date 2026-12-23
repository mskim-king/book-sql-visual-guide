SELECT name, category, price,
       RANK() OVER (PARTITION BY category ORDER BY price DESC) AS 순위
FROM products
ORDER BY category, 순위;
