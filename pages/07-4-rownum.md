<!--
**상태**: 🔵 검토 중
**분류**: 07. 오라클 맛보기
**태그**: #오라클 #상위N
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

"가격이 높은 2개만"처럼 **일부 행만** 가져오는 방법은 제품마다 다릅니다. 오라클에서는 `ROWNUM`과 `FETCH FIRST`를 만납니다.

> ⚠️ **이 페이지의 오라클 내용은 오라클 공식 문서를 읽고 옮긴 것이며, 이 책은 오라클을 직접 실행하지 못했습니다.** 오라클 결과 행은 싣지 않았습니다. 업무에 쓰기 전에 **내 오라클 환경에서 직접 실행해 확인**하세요(`code/oracle_examples.sql`). 페이지 안의 ▶️ 실행함은 SQLite 3.55.0 결과입니다.

![ROWNUM의 함정 4컷 만화](../assets/p07-4-comic-rownum.png)

## 요약

- 오라클 `ROWNUM`은 **행에 붙는 번호**이고, `ORDER BY`가 같은 쿼리에서 뒤따르면 **번호가 붙은 뒤에 재정렬**됩니다.
- 상위 N건은 **정렬을 서브쿼리에 두고** 바깥에서 ROWNUM을 거는 방식으로 씁니다(문서의 top-N).
- 문서는 **`row_limiting_clause`(FETCH FIRST …)가 더 낫다**고 설명합니다.

[TOC]

![상위 2건을 제품마다 다르게 쓰기](../assets/p07-4-compare-topn.png)

## 1. 오라클 문서가 설명하는 ROWNUM

- ROWNUM은 쿼리가 돌려주는 **각 행에 오라클이 행을 고른 순서의 번호**를 붙입니다.
- "`ORDER BY`가 같은 쿼리에서 ROWNUM 뒤에 오면 행이 `ORDER BY`로 **재정렬**된다."
- "`ORDER BY`를 **서브쿼리에 넣고** `ROWNUM` 조건을 **바깥 쿼리에** 두면, 정렬 **뒤에** ROWNUM 조건이 적용되도록 할 수 있다." (문서는 이를 top-N 보고라고 부름)
- "ROWNUM이 양의 정수보다 **크다**는 조건은 **항상 거짓**이다." (예: `WHERE ROWNUM > 1`은 **행을 돌려주지 않음**)

```sql
-- 오라클 (공식 문서 기준, 직접 실행하지 못함)
SELECT * FROM (SELECT name, price FROM products ORDER BY price DESC)
WHERE ROWNUM <= 2;
```

## 2. FETCH FIRST (row_limiting_clause)

문서(SELECT)는 `row_limiting_clause`가 "쿼리가 돌려주는 행 수를 제한한다"고 설명하고, `OFFSET`은 "행 제한이 시작되기 전에 **건너뛸 행 수**", `fetch_clause`는 **돌려줄 행 수나 비율**을 정한다고 합니다. 문서는 ROWNUM 설명에서 이 절이 **행 수 제한을 더 잘 지원한다**고 안내합니다.

```sql
-- 오라클 (공식 문서 기준, 직접 실행하지 못함)
SELECT name, price FROM products ORDER BY price DESC FETCH FIRST 2 ROWS ONLY;
```

이 절이 **어느 릴리스부터** 지원되는지는 이 책이 읽은 문서 범위에서 확인하지 못했습니다. 쓰는 버전의 문서를 확인하세요.

## 3. SQLite에서는 LIMIT

```sql
SELECT name, price FROM products ORDER BY price DESC LIMIT 2;
```

```text
name | price
텀블러 | 15000
머그컵 | 9000
(2행)
```

▶️ 실행함(SQLite 3.55.0).

같은 뜻의 쿼리입니다. 페이징에서 `OFFSET`을 쓸 때의 성능은 06-8에서 SQLite 계획으로 확인했고, 오라클에서의 성능은 확인하지 못했습니다.

## 4. 제품별로 다른 상위 N건

| 제품 | 문법 | 이 책의 확인 |
|---|---|---|
| SQLite | `ORDER BY … LIMIT n` | ▶️ 실행함 |
| 오라클 | `ROWNUM`(서브쿼리), `FETCH FIRST n ROWS ONLY` | 📖 공식 문서 기준 |
| MySQL·PostgreSQL | — | ❓ 이 책에서 확인하지 못함 |

## 👣 따라 하기

1. 연습용 오라클에서 서브쿼리 + ROWNUM 쿼리와 FETCH FIRST 쿼리를 모두 실행해 결과가 같은지 봅니다.
2. `WHERE ROWNUM > 1`을 실행해 문서대로 0행인지 확인해 봅니다.
3. 정렬 없이 `ROWNUM <= 2`만 쓴 결과가 가격 순이 아니라는 점을 확인합니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 상위 N건이 정렬과 다르게 나옴 | 정렬을 서브쿼리에 두었는지 봅니다 |
| `FETCH FIRST`가 오류 | 버전 지원 여부를 공식 문서로 확인합니다 |

## ➡️ 다음 단계로

오라클 실행 계획은 [07-5](07-5-tuning.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 📖 공식 문서 | Oracle Database, SQL Language Reference, ROWNUM Pseudocolumn / SELECT(row_limiting_clause) | https://docs.oracle.com/en/database/oracle/oracle-database/23/sqlrf/ROWNUM-Pseudocolumn.html , https://docs.oracle.com/en/database/oracle/oracle-database/23/sqlrf/SELECT.html | 2026-12-23 확인. SELECT 페이지는 일부 구간만 원문으로 읽음. 릴리스 이름은 페이지에서 확인하지 못했고 URL 경로의 `23`만 확인함(링크는 26 경로를 가리킴). 오라클은 직접 실행하지 못함 |
| 직접 실행 | `code/07-sqlite-compare.sql`, `code/oracle_examples.sql`(실행 못함) | 이 책 저장소 | SQLite 3.55.0 만 실행 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 06-8. 페이징과 대량 데이터 주의
- 07-3. 자주 쓰는 함수
- 07-5. 오라클 튜닝 첫걸음
