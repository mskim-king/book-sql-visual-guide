"""08장: 쓰기(INSERT·UPDATE·DELETE)를 안전하게 연습합니다. 가상 연습 DB(메모리)에서만 실행하세요.
실행: python 08_write_safe.py     (운영 DB에서 그대로 실행하지 마세요)"""
import sqlite3
from pathlib import Path

con = sqlite3.connect(":memory:", isolation_level=None)  # BEGIN/COMMIT/ROLLBACK 을 직접 씁니다
con.executescript((Path(__file__).parent / "lab_data.sql").read_text(encoding="utf-8"))


def q(sql, *args):
    return con.execute(sql, args).fetchall()


def show(title):
    print(f"  [{title}]", q("SELECT customer_id, name, city FROM customers WHERE customer_id = 2"))


print("== 1. 바꾸기 전에 SELECT 로 대상 행부터 확인 ==")
print("  대상:", q("SELECT customer_id, name, city FROM customers WHERE customer_id = 2"))

print("\n== 2. 트랜잭션 안에서 UPDATE (WHERE 있음) 후 되돌리기 ==")
con.execute("BEGIN")
cur = con.execute("UPDATE customers SET city = '제주' WHERE customer_id = 2")
print("  바뀐 행 수:", cur.rowcount)
show("바꾼 직후")
con.execute("ROLLBACK")
show("ROLLBACK 후")

print("\n== 3. 확인하고 저장(COMMIT) ==")
con.execute("BEGIN")
con.execute("UPDATE customers SET city = '제주' WHERE customer_id = 2")
con.execute("COMMIT")
show("COMMIT 후")
con.execute("UPDATE customers SET city = '부산' WHERE customer_id = 2")  # 연습 데이터 원상복구
show("원상복구")

print("\n== 4. WHERE 를 빼먹은 UPDATE 의 위험 (연습 DB, 트랜잭션 안) ==")
con.execute("BEGIN")
cur = con.execute("UPDATE customers SET city = '제주'")
print("  바뀐 행 수:", cur.rowcount, "(고객 5명 전부)")
print("  도시 종류:", q("SELECT DISTINCT city FROM customers"))
con.execute("ROLLBACK")
print("  ROLLBACK 후 도시:", sorted(r[0] for r in q("SELECT DISTINCT city FROM customers")))

print("\n== 5. WHERE 를 빼먹은 DELETE (연습 DB, 트랜잭션 안) ==")
con.execute("BEGIN")
cur = con.execute("DELETE FROM order_items")
print("  지워진 행 수:", cur.rowcount)
print("  남은 행 수:", q("SELECT COUNT(*) FROM order_items")[0][0])
con.execute("ROLLBACK")
print("  ROLLBACK 후 행 수:", q("SELECT COUNT(*) FROM order_items")[0][0])

print("\n== 6. INSERT 와 기본키 ==")
con.execute("BEGIN")
con.execute("INSERT INTO customers (customer_id, name, city) VALUES (6, '바다', '제주')")
print("  넣은 뒤 고객 수:", q("SELECT COUNT(*) FROM customers")[0][0])
try:
    con.execute("INSERT INTO customers (customer_id, name, city) VALUES (6, '하늘', '서울')")
except sqlite3.IntegrityError as e:
    print("  같은 번호를 또 넣으면 오류:", e)
con.execute("ROLLBACK")
print("  ROLLBACK 후 고객 수:", q("SELECT COUNT(*) FROM customers")[0][0])
