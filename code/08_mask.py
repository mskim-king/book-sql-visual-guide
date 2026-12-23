"""08-3: 개인정보 열을 다루는 습관 연습. 모든 값은 가상(실제 사람·번호가 아님)입니다.
실행: python 08_mask.py"""
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE members (member_id INTEGER PRIMARY KEY, name TEXT, phone TEXT, city TEXT);
INSERT INTO members VALUES (1, '가온', '010-0000-0001', '서울');
INSERT INTO members VALUES (2, '나래', '010-0000-0002', '부산');
INSERT INTO members VALUES (3, '다솜', '010-0000-0003', '서울');
""")


def show(title, sql):
    cur = con.execute(sql)
    print(f"[{title}]")
    print(" ", " | ".join(d[0] for d in cur.description))
    for r in cur.fetchall():
        print(" ", " | ".join(str(v) for v in r))


show("필요 없는 열까지 전부 (피해야 할 습관)", "SELECT * FROM members")
show("필요한 열만", "SELECT member_id, city FROM members")
show("이름 가리기(첫 글자만)", "SELECT member_id, SUBSTR(name, 1, 1) || '○' AS 이름 FROM members")
show("전화번호 가운데 가리기", "SELECT member_id, SUBSTR(phone, 1, 4) || '○○○○' || SUBSTR(phone, 9) AS 전화 FROM members")
show("집계로만 보기(개인 행을 안 봄)", "SELECT city, COUNT(*) AS 인원 FROM members GROUP BY city ORDER BY city")
