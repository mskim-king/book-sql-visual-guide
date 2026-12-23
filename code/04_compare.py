"""ANSI 방식과 예전 방식(FROM A, B WHERE)을 같은 데이터로 실행해 결과가 같은지 확인합니다.
실행: python 04_compare.py
(오라클 (+) 는 SQLite 에서 쓸 수 없어 여기에 넣지 않았습니다. 04-2 참고)"""
import sqlite3
from pathlib import Path

db = sqlite3.connect(":memory:")
db.executescript((Path(__file__).parent / "lab_data.sql").read_text(encoding="utf-8"))

PAIRS = [
    ("① 표 두 개 (고객·주문)",
     "SELECT o.order_id, c.name FROM orders o, customers c WHERE o.customer_id = c.customer_id",
     "SELECT o.order_id, c.name FROM orders o JOIN customers c ON o.customer_id = c.customer_id"),
    ("② 표 세 개 + 조건 (완료된 주문의 상품 줄)",
     "SELECT c.name, o.order_id, i.product_id FROM customers c, orders o, order_items i "
     "WHERE c.customer_id = o.customer_id AND o.order_id = i.order_id AND o.status = '완료'",
     "SELECT c.name, o.order_id, i.product_id FROM customers c "
     "JOIN orders o ON c.customer_id = o.customer_id "
     "JOIN order_items i ON o.order_id = i.order_id WHERE o.status = '완료'"),
    ("③ 표 네 개 (주문 상품 줄마다 금액)",
     "SELECT o.order_id, c.name, p.name, i.qty * p.price FROM orders o, customers c, order_items i, products p "
     "WHERE o.customer_id = c.customer_id AND o.order_id = i.order_id AND i.product_id = p.product_id",
     "SELECT o.order_id, c.name, p.name, i.qty * p.price FROM orders o "
     "JOIN customers c ON o.customer_id = c.customer_id "
     "JOIN order_items i ON o.order_id = i.order_id "
     "JOIN products p ON i.product_id = p.product_id"),
]
for title, old, new in PAIRS:
    a = sorted(db.execute(old).fetchall(), key=repr)
    b = sorted(db.execute(new).fetchall(), key=repr)
    print(f"{title}: 예전 방식 {len(a)}행 / ANSI {len(b)}행 / 결과 {'같음' if a == b else '다름'}")

n = db.execute("SELECT COUNT(*) FROM orders o, customers c").fetchone()[0]
print(f"④ WHERE 를 깜빡한 예전 방식: {n}행 (주문 6 × 고객 5)")
try:
    db.execute("SELECT o.order_id, c.name FROM orders o JOIN customers c")
    m = db.execute("SELECT COUNT(*) FROM orders o JOIN customers c").fetchone()[0]
    print(f"⑤ ON 없이 쓴 JOIN: SQLite 3.55.0 에서는 {m}행 (제품에 따라 오류일 수 있음)")
except sqlite3.Error as e:
    print("⑤ ON 없이 쓴 JOIN: 오류:", e)
