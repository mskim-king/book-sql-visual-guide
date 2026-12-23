-- 오라클 예제 모음 (공식 문서 기준으로 적은 것입니다. 이 책에서는 오라클을 직접 실행하지 못했습니다.)
-- 오라클에 직접 연결해 확인한 뒤에만 믿으세요. 표 이름·열 이름은 이 책의 가상 연습 데이터(orders 등)를 오라클에 옮겨 만들었다고 가정합니다.

-- 07-2 DUAL (오라클 23 이후에는 FROM DUAL 이 선택 사항이라고 문서가 설명)
SELECT 1 FROM DUAL;

-- 07-3 NVL, TO_CHAR, SYSDATE, DECODE, ||
SELECT order_id, NVL(customer_id, 0) FROM orders;
SELECT TO_CHAR(order_date, 'dd-mm-yyyy') FROM orders;   -- order_date 가 DATE 형일 때
SELECT SYSDATE FROM DUAL;
SELECT order_id, DECODE(status, '완료', 1, 0) FROM orders;
SELECT name || ' 님' FROM customers;

-- 07-4 상위 N건
SELECT * FROM (SELECT name, price FROM products ORDER BY price DESC) WHERE ROWNUM <= 2;
SELECT name, price FROM products ORDER BY price DESC FETCH FIRST 2 ROWS ONLY;

-- 07-5 실행 계획
EXPLAIN PLAN FOR SELECT * FROM orders WHERE customer_id = 7;
SELECT * FROM TABLE(DBMS_XPLAN.DISPLAY);
