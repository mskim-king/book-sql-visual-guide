"""11장: NoSQL 개념을 제품 없이 맛보기. 같은 질문을 (1) SQL 표, (2) 문서(JSON) 모양, (3) 키-값 모양으로 답해 봅니다.
제품(MongoDB 등)은 쓰지 않고 파이썬 표준 라이브러리와 SQLite 만 씁니다. 실행: python 11_nosql_concept.py"""
import json
import sqlite3
from pathlib import Path

con = sqlite3.connect(":memory:", isolation_level=None)
con.executescript((Path(__file__).parent / "lab_data.sql").read_text(encoding="utf-8"))

# 질문: 주문 101번에는 어떤 상품이 몇 개 있나요?
print("[1 SQL: 표 세 개를 조인]")
for r in con.execute("""SELECT p.name, i.qty FROM order_items i JOIN products p ON p.product_id = i.product_id
                        WHERE i.order_id = 101 ORDER BY p.product_id"""):
    print(" ", r)

# 문서 모양: 주문 한 건을 통째로 한 덩어리(JSON)로 저장했다고 가정
doc = {"order_id": 101, "customer": {"id": 1, "name": "가온"}, "status": "완료",
       "items": [{"name": "노트", "qty": 2}, {"name": "펜", "qty": 1}]}
text = json.dumps(doc, ensure_ascii=False)
print("\n[2 문서 모양: 주문 한 건이 한 덩어리]")
print(" ", text)
print("  꺼내기:", [(x["name"], x["qty"]) for x in json.loads(text)["items"]])

# SQLite 의 JSON 함수로 같은 덩어리에서 꺼내 보기
con.execute("CREATE TABLE order_docs (order_id INTEGER PRIMARY KEY, body TEXT)")
con.execute("INSERT INTO order_docs VALUES (101, ?)", (text,))
print("\n[2b SQLite 에서 JSON 덩어리 안을 꺼내기]")
for r in con.execute("""SELECT json_extract(j.value, '$.name'), json_extract(j.value, '$.qty')
                        FROM order_docs d, json_each(d.body, '$.items') j WHERE d.order_id = 101"""):
    print(" ", r)

# 키-값 모양
kv = {"order:101": text}
print("\n[3 키-값 모양: 키 하나로 값 하나]")
print("  order:101 ->", kv["order:101"][:40] + "...")
print("  없는 키 order:999 ->", kv.get("order:999"))

# 같은 데이터를 문서로 중복 저장하면 바뀔 때 곳곳을 고쳐야 한다
print("\n[4 중복 저장의 대가: 고객 이름을 바꾸면]")
docs = {n: {"order_id": n, "customer": {"id": 1, "name": "가온"}} for n in (101, 102)}
for d in docs.values():
    d["customer"]["name"] = "가온2"
print("  문서 2건 모두 고쳐야 함:", [d["customer"]["name"] for d in docs.values()])
con.execute("BEGIN")
cur = con.execute("UPDATE customers SET name = '가온2' WHERE customer_id = 1")
print("  표 방식: 고친 행 수 =", cur.rowcount)
con.execute("ROLLBACK")
