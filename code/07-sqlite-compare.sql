SELECT 1 AS 값;
SELECT '' IS NULL AS 빈문자열은_NULL이다, NULL IS NULL AS NULL은_NULL이다;
SELECT 'a' || NULL AS 문자_연결_NULL, 'a' || '' AS 문자_연결_빈문자열;
SELECT IFNULL(NULL, '대체') AS ifnull, COALESCE(NULL, NULL, '세번째') AS coalesce;
SELECT name, price FROM products ORDER BY price DESC LIMIT 2;
SELECT order_id, strftime('%d-%m-%Y', order_date) AS 날짜 FROM orders WHERE order_id = 101;
SELECT status, CASE status WHEN '완료' THEN 1 ELSE 0 END AS 완료여부 FROM orders WHERE order_id IN (101, 103) ORDER BY order_id;
