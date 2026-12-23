-- 「그림으로 배우는 SQL」 연습용 가상 데이터 (이름·날짜·금액은 모두 가상입니다)
-- 실행: python run_sql.py 쿼리파일.sql  (SQLite, 파이썬 표준 라이브러리 sqlite3)

CREATE TABLE customers (
  customer_id INTEGER PRIMARY KEY,   -- 고객 번호
  name        TEXT NOT NULL,         -- 고객 이름(가상)
  city        TEXT NOT NULL          -- 사는 도시
);

CREATE TABLE products (
  product_id  INTEGER PRIMARY KEY,   -- 상품 번호
  name        TEXT NOT NULL,         -- 상품 이름
  category    TEXT NOT NULL,         -- 분류
  price       INTEGER NOT NULL       -- 가격(원, 가상)
);

CREATE TABLE orders (
  order_id    INTEGER PRIMARY KEY,   -- 주문 번호
  customer_id INTEGER,               -- 주문한 고객(비회원 주문은 NULL)
  order_date  TEXT NOT NULL,         -- 주문 날짜
  status      TEXT NOT NULL          -- 완료 / 취소
);

CREATE TABLE order_items (
  order_id    INTEGER NOT NULL,      -- 어느 주문의
  product_id  INTEGER NOT NULL,      -- 어떤 상품을
  qty         INTEGER NOT NULL,      -- 몇 개
  PRIMARY KEY (order_id, product_id)
);

INSERT INTO customers VALUES (1, '가온', '서울'), (2, '나래', '부산'), (3, '다솜', '서울'),
                             (4, '라온', '대구'), (5, '마루', '부산');

INSERT INTO products VALUES (1, '노트', '문구', 3000), (2, '펜', '문구', 1500),
                            (3, '머그컵', '생활', 9000), (4, '텀블러', '생활', 15000);

INSERT INTO orders VALUES (101, 1, '2026-01-05', '완료'), (102, 1, '2026-01-20', '완료'),
                          (103, 2, '2026-01-22', '취소'), (104, 3, '2026-02-03', '완료'),
                          (105, 3, '2026-02-10', '완료'), (106, NULL, '2026-02-11', '완료');

INSERT INTO order_items VALUES (101, 1, 2), (101, 2, 1), (102, 3, 1), (103, 1, 1),
                               (104, 4, 1), (104, 2, 3), (105, 1, 5), (106, 3, 2);
