"""01-1 키: 기본키는 같은 값을 두 번 넣지 못하게 막습니다. (표준 라이브러리만 사용)"""
import sqlite3
from pathlib import Path

con = sqlite3.connect(":memory:")
con.executescript(Path(__file__).with_name("lab_data.sql").read_text(encoding="utf-8"))

print("[1] 주문 104번의 고객 번호")
print(con.execute("SELECT customer_id FROM orders WHERE order_id = 104").fetchall())
print("[2] 고객 번호 3의 이름")
print(con.execute("SELECT name FROM customers WHERE customer_id = 3").fetchall())

print("[3] 이미 있는 고객 번호 3을 다시 넣어 보기")
try:
    con.execute("INSERT INTO customers VALUES (3, '바다', '광주')")
except sqlite3.IntegrityError as e:
    print("오류:", e)

print("[4] 주문 상품의 기본키는 (order_id, product_id) 두 개 묶음")
try:
    con.execute("INSERT INTO order_items VALUES (101, 1, 9)")
except sqlite3.IntegrityError as e:
    print("오류:", e)
print("[5] 같은 주문에 다른 상품은 넣을 수 있음")
con.execute("INSERT INTO order_items VALUES (101, 3, 1)")
print(con.execute("SELECT COUNT(*) FROM order_items WHERE order_id = 101").fetchone()[0], "줄")
