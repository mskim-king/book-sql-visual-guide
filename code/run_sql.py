"""이 책 공통 실행기: 가상 데이터를 메모리에 만든 뒤, 인자로 받은 .sql 파일의 쿼리를 실행해 결과를 보여 줍니다.
사용: python run_sql.py my_query.sql   (lab_data.sql 이 같은 폴더에 있어야 합니다)"""
import sqlite3, sys
from pathlib import Path

con = sqlite3.connect(":memory:")
con.executescript(Path(__file__).with_name("lab_data.sql").read_text(encoding="utf-8"))
sql = Path(sys.argv[1]).read_text(encoding="utf-8")
for stmt in [s.strip() for s in sql.split(";") if s.strip()]:
    cur = con.execute(stmt)
    if cur.description:
        print(" | ".join(d[0] for d in cur.description))
        rows = cur.fetchall()
        for r in rows:
            print(" | ".join("NULL" if v is None else str(v) for v in r))
        print(f"({len(rows)}행)")
