"""09장: AI(또는 동료)가 써 준 쿼리를 검증하는 연습. 후보 쿼리는 'AI가 쓸 법한' 예로 저자가 만든 것입니다.
기준 쿼리(손으로 확인한 정답)와 후보의 행 수·값을 비교합니다. 실행: python 09_verify.py"""
import sqlite3
from pathlib import Path

con = sqlite3.connect(":memory:")
con.executescript((Path(__file__).parent / "lab_data.sql").read_text(encoding="utf-8"))


def rows(sql):
    return sorted(con.execute(sql).fetchall(), key=repr)


CASES = [
    ("A. 고객별 주문 수",
     "SELECT c.name, COUNT(*) FROM customers c JOIN orders o ON o.customer_id = c.customer_id "
     "JOIN order_items i ON i.order_id = o.order_id GROUP BY c.customer_id, c.name",
     "SELECT c.name, COUNT(*) FROM customers c JOIN orders o ON o.customer_id = c.customer_id "
     "GROUP BY c.customer_id, c.name"),
    ("B. 주문이 없는 고객",
     "SELECT name FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM orders)",
     "SELECT name FROM customers c WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id)"),
    ("C. 서울 고객의 완료된 주문",
     "SELECT o.order_id FROM orders o JOIN customers c ON c.customer_id = o.customer_id "
     "WHERE c.city = '서울' AND o.status = '완료'",
     "SELECT order_id FROM orders WHERE status = '완료' AND customer_id IN (SELECT customer_id FROM customers WHERE city = '서울')"),
    ("D. 모든 주문의 상품 줄 수 (고객 없는 주문 포함)",
     "SELECT o.order_id, COUNT(*) FROM orders o JOIN customers c ON c.customer_id = o.customer_id "
     "JOIN order_items i ON i.order_id = o.order_id GROUP BY o.order_id",
     "SELECT o.order_id, COUNT(*) FROM orders o JOIN order_items i ON i.order_id = o.order_id GROUP BY o.order_id"),
]
for title, cand, ref in CASES:
    a, b = rows(cand), rows(ref)
    print(f"[{title}]")
    print(f"  후보 {len(a)}행 / 기준 {len(b)}행 / {'같음' if a == b else '다름'}")
    if a != b:
        print("  후보:", a)
        print("  기준:", b)
