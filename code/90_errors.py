"""부록 B: 자주 나는 오류를 일부러 내서 SQLite 3.55.0 의 실제 메시지를 확인합니다. 실행: python 90_errors.py"""
import sqlite3
from pathlib import Path

con = sqlite3.connect(":memory:")
con.executescript((Path(__file__).parent / "lab_data.sql").read_text(encoding="utf-8"))
CASES = [
    ("E1 없는 열 이름", "SELECT customer FROM orders"),
    ("E2 없는 표 이름", "SELECT * FROM order"),
    ("E3 GROUP BY 에 없는 열을 집계 없이 선택", "SELECT customer_id, status, COUNT(*) FROM orders GROUP BY customer_id"),
    ("E4 같은 열 이름이 두 표에 있어 모호함", "SELECT order_id FROM orders o JOIN order_items i ON i.order_id = o.order_id"),
    ("E5 WHERE 에서 집계 함수 사용", "SELECT customer_id FROM orders WHERE COUNT(*) > 1 GROUP BY customer_id"),
    ("E6 WHERE 뒤에 조건이 없음", "SELECT name city FROM customers WHERE"),
    ("E7 기본키 중복", "INSERT INTO customers VALUES (1, '중복', '서울')"),
    ("E8 NOT NULL 열에 NULL", "INSERT INTO customers VALUES (9, NULL, '서울')"),
]
for tag, sql in CASES:
    try:
        rows = con.execute(sql).fetchall()
        print(f"[{tag}]\n  {sql}\n  오류 없이 실행됨: {len(rows)}행")
    except sqlite3.Error as e:
        print(f"[{tag}]\n  {sql}\n  → {type(e).__name__}: {e}")
