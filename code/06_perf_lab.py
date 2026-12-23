"""06장 성능 실험실: 가상 데이터를 늘려 만든 뒤, 실행 계획(EXPLAIN QUERY PLAN)과 결과 행 수를 보여 줍니다.
시간은 재지 않습니다(환경에 따라 달라지므로). 실행: python 06_perf_lab.py
"""
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE customers (customer_id INTEGER PRIMARY KEY, name TEXT, city TEXT);
CREATE TABLE orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER, order_date TEXT, status TEXT);
CREATE TABLE order_items (order_id INTEGER, product_id INTEGER, qty INTEGER, PRIMARY KEY (order_id, product_id));
""")
cities = ["서울", "부산", "대구", "인천"]
con.executemany("INSERT INTO customers VALUES (?,?,?)",
                [(i, f"고객{i:04d}", cities[i % 4]) for i in range(1, 1001)])
con.executemany("INSERT INTO orders VALUES (?,?,?,?)",
                [(i, (i * 7) % 1000 + 1, f"2026-{(i % 12) + 1:02d}-{(i % 28) + 1:02d}", "완료" if i % 10 else "취소")
                 for i in range(1, 20001)])
con.executemany("INSERT INTO order_items VALUES (?,?,?)",
                [(i, p, (i + p) % 5 + 1) for i in range(1, 20001) for p in (1, 2)])


def plan(sql):
    return [r[3] for r in con.execute("EXPLAIN QUERY PLAN " + sql)]


def show(title, sql):
    n = len(con.execute(sql).fetchall())
    print(f"[{title}]")
    print("  SQL :", " ".join(sql.split()))
    for p in plan(sql):
        print("  계획:", p)
    print(f"  결과 {n}행")


def count(t):
    return con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]


if __name__ == "__main__":
    print("== 0. 실험 데이터 크기 (가상) ==")
    for t in ("customers", "orders", "order_items"):
        print(f"  {t}: {count(t)}행")

    print("\n== 1. 인덱스 없이 ==")
    q = "SELECT * FROM orders WHERE customer_id = 7"
    show("인덱스 없음", q)
    con.execute("CREATE INDEX idx_orders_customer ON orders(customer_id)")
    print("\n== 2. 인덱스를 만든 뒤 ==")
    show("인덱스 있음", q)
    show("필요한 열만(덮는 인덱스)", "SELECT customer_id FROM orders WHERE customer_id = 7")

    print("\n== 3. 인덱스를 못 쓰게 만드는 습관 ==")
    show("열에 계산을 함", "SELECT * FROM orders WHERE customer_id + 0 = 7")
    con.execute("CREATE INDEX idx_orders_date ON orders(order_date)")
    show("열에 함수를 씀(월 뽑기)", "SELECT * FROM orders WHERE substr(order_date, 1, 7) = '2026-02'")
    show("범위로 바꿔 씀", "SELECT * FROM orders WHERE order_date >= '2026-02-01' AND order_date < '2026-03-01'")
    show("OR로 서로 다른 열", "SELECT * FROM orders WHERE customer_id = 7 OR status = '취소'")

    print("\n== 4. 조인 ==")
    show("고객→주문", "SELECT c.name, o.order_id FROM customers c JOIN orders o ON o.customer_id = c.customer_id WHERE c.city = '서울'")
    show("주문→주문상품", "SELECT o.order_id, i.qty FROM orders o JOIN order_items i ON i.order_id = o.order_id WHERE o.customer_id = 7")

    print("\n== 5. IN / EXISTS / JOIN ==")
    show("IN", "SELECT name FROM customers WHERE customer_id IN (SELECT customer_id FROM orders WHERE status = '취소')")
    show("EXISTS", "SELECT name FROM customers c WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id AND o.status = '취소')")
    show("JOIN + DISTINCT", "SELECT DISTINCT c.name FROM customers c JOIN orders o ON o.customer_id = c.customer_id WHERE o.status = '취소'")

    print("\n== 6. 정렬과 페이징 ==")
    show("정렬(인덱스 없는 열)", "SELECT * FROM orders ORDER BY status, order_id LIMIT 10")
    show("정렬(인덱스 있는 열)", "SELECT * FROM orders ORDER BY order_date LIMIT 10")
    show("OFFSET 방식", "SELECT * FROM orders ORDER BY order_id LIMIT 10 OFFSET 19990")
    show("마지막 본 번호 방식", "SELECT * FROM orders WHERE order_id > 19990 ORDER BY order_id LIMIT 10")
