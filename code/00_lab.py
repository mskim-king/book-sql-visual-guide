"""00-2 연습 환경: 가상 데이터를 만들고 표마다 행 수와 앞부분을 확인합니다. (표준 라이브러리만 사용)"""
import sqlite3
from pathlib import Path

con = sqlite3.connect(":memory:")
con.executescript((Path(__file__).with_name("lab_data.sql")).read_text(encoding="utf-8"))

print("SQLite 버전:", sqlite3.sqlite_version)
for table in ("customers", "products", "orders", "order_items"):
    n = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"\n[{table}] 행 수 = {n}")
    cur = con.execute(f"SELECT * FROM {table} ORDER BY 1, 2" if table == "order_items" else f"SELECT * FROM {table} ORDER BY 1")
    print(" | ".join(d[0] for d in cur.description))
    for row in cur.fetchall():
        print(" | ".join("NULL" if v is None else str(v) for v in row))

print("\n[첫 질문] 서울에 사는 고객은 누구인가?")
cur = con.execute("SELECT customer_id, name FROM customers WHERE city = '서울' ORDER BY customer_id")
print(" | ".join(d[0] for d in cur.description))
for row in cur.fetchall():
    print(" | ".join(str(v) for v in row))
