SELECT customer_id, name FROM customers WHERE (city = '서울' OR city = '부산') AND customer_id > 2 ORDER BY customer_id;
