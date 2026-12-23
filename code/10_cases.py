"""10장: 실전 사례 3개. 가상 연습 DB(메모리). 실행: python 10_cases.py"""
import sqlite3
from pathlib import Path

con = sqlite3.connect(":memory:")
con.executescript((Path(__file__).parent / "lab_data.sql").read_text(encoding="utf-8"))
# 재고 표는 10-3 용으로 이 파일에서만 추가하는 가상 데이터입니다.
con.executescript("""
CREATE TABLE stock (product_id INTEGER PRIMARY KEY, qty_on_hand INTEGER NOT NULL);
INSERT INTO stock VALUES (1, 10), (2, 3), (3, 0);
""")


def run(tag, sql):
    cur = con.execute(sql)
    rows = cur.fetchall()
    print(f"[{tag}]")
    print(" ", " | ".join(d[0] for d in cur.description))
    for r in rows:
        print(" ", " | ".join("NULL" if v is None else str(v) for v in r))
    print(f"  ({len(rows)}행)")


run("S1 주문별 금액(완료만)", """
SELECT o.order_id, SUM(p.price * i.qty) AS 금액
FROM orders o JOIN order_items i ON i.order_id = o.order_id
JOIN products p ON p.product_id = i.product_id
WHERE o.status = '완료' GROUP BY o.order_id ORDER BY o.order_id""")
run("S2 월별 매출(완료만)", """
SELECT substr(o.order_date, 1, 7) AS 월, SUM(p.price * i.qty) AS 매출
FROM orders o JOIN order_items i ON i.order_id = o.order_id
JOIN products p ON p.product_id = i.product_id
WHERE o.status = '완료' GROUP BY 월 ORDER BY 월""")
run("S3 분류별 매출(완료만)", """
SELECT p.category AS 분류, SUM(p.price * i.qty) AS 매출
FROM orders o JOIN order_items i ON i.order_id = o.order_id
JOIN products p ON p.product_id = i.product_id
WHERE o.status = '완료' GROUP BY p.category ORDER BY 매출 DESC""")
run("S4 검산: 주문 금액 합 (S1의 합과 같아야 함)", """
SELECT SUM(p.price * i.qty) AS 총매출
FROM orders o JOIN order_items i ON i.order_id = o.order_id
JOIN products p ON p.product_id = i.product_id WHERE o.status = '완료'""")
run("C1 고객별 완료 주문 건수(주문 없는 고객은 0)", """
SELECT c.name AS 이름, COUNT(o.order_id) AS 주문수
FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = '완료'
GROUP BY c.customer_id, c.name ORDER BY 주문수 DESC, c.customer_id""")
run("C1w 같은 쿼리인데 완료 조건을 WHERE 에 쓴 경우", """
SELECT c.name AS 이름, COUNT(o.order_id) AS 주문수
FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE o.status = '완료'
GROUP BY c.customer_id, c.name ORDER BY 주문수 DESC, c.customer_id""")
run("C2 도시별 고객 수와 완료 주문 수", """
SELECT c.city AS 도시, COUNT(DISTINCT c.customer_id) AS 고객수, COUNT(o.order_id) AS 주문수
FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = '완료'
GROUP BY c.city ORDER BY c.city""")
run("C3 완료 주문이 한 번도 없는 고객", """
SELECT c.name AS 이름 FROM customers c
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id AND o.status = '완료')
ORDER BY c.customer_id""")
run("T1 상품별 재고(재고 행이 없는 상품도 보기)", """
SELECT p.name AS 상품, COALESCE(s.qty_on_hand, -1) AS 재고
FROM products p LEFT JOIN stock s ON s.product_id = p.product_id ORDER BY p.product_id""")
run("T2 상품별 판매 수량(완료만)", """
SELECT p.name AS 상품, COALESCE(SUM(i.qty), 0) AS 판매수량
FROM products p LEFT JOIN order_items i ON i.product_id = p.product_id
LEFT JOIN orders o ON o.order_id = i.order_id AND o.status = '완료'
GROUP BY p.product_id, p.name ORDER BY p.product_id""")
run("T3 재고가 판매 수량보다 적거나 없는 상품(점검 대상)", """
SELECT p.name AS 상품, s.qty_on_hand AS 재고, x.판매 AS 판매수량
FROM products p
LEFT JOIN stock s ON s.product_id = p.product_id
JOIN (SELECT i.product_id, SUM(i.qty) AS 판매 FROM order_items i
      JOIN orders o ON o.order_id = i.order_id WHERE o.status = '완료' GROUP BY i.product_id) x
  ON x.product_id = p.product_id
WHERE s.qty_on_hand IS NULL OR s.qty_on_hand < x.판매 ORDER BY p.product_id""")
