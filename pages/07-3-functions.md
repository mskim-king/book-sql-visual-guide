<!--
**상태**: 🔵 검토 중
**분류**: 07. 오라클 맛보기
**태그**: #오라클 #함수
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

같은 일을 하는 함수도 **제품마다 이름이 다릅니다.** 오라클에서 자주 만나는 함수와 이 책의 SQLite의 대응을 봅니다.

> ⚠️ **이 페이지의 오라클 내용은 오라클 공식 문서를 읽고 옮긴 것이며, 이 책은 오라클을 직접 실행하지 못했습니다.** 오라클 결과 행은 싣지 않았습니다. 업무에 쓰기 전에 **내 오라클 환경에서 직접 실행해 확인**하세요(`code/oracle_examples.sql`). 페이지 안의 ▶️ 실행함은 SQLite 3.55.0 결과입니다.

![이름만 다른 함수가 많다는 4컷 만화](../assets/p07-3-comic-func.png)

## 요약

- NULL 대체는 오라클 **`NVL`**, SQLite **`IFNULL`·`COALESCE`**.
- 날짜는 오라클 **`TO_CHAR`·`TO_DATE`**, 현재 시각은 **`SYSDATE`**.
- 값에 따른 분기는 오라클 **`DECODE`**, SQLite는 **`CASE`**.

[TOC]

![함수 대응표](../assets/p07-3-cards-func.png)

## 1. 오라클 문서가 설명하는 함수

| 함수 | 문서 설명(옮김) |
|---|---|
| `NVL` | NULL(빈칸으로 반환)을 **쿼리 결과의 문자열 등으로 바꾼다** |
| `TO_DATE` | 문자를 **DATE 자료형 값으로** 바꾼다 |
| `TO_CHAR`(날짜) | 날짜·간격 값을 **지정한 날짜 형식의 VARCHAR2 값으로** 바꾼다 |
| `SYSDATE` | **데이터베이스 서버가 있는 운영체제**에 설정된 현재 날짜와 시각을 돌려준다 |
| `DECODE` | 식을 각 **검색 값과 하나씩 비교**해서, 같으면 대응하는 결과를 돌려준다 |
| `||` | 문자열·CLOB을 **이어 붙인다** |

날짜 형식 문자열은 문서 예제에 `'dd-mm-yyyy'`, `'DD-MON-YYYY HH24:MI:SSxFF'`처럼 나옵니다. 이 책이 확인한 문서에는 `'YYYY-MM-DD'` 예가 없었습니다.

```sql
-- 오라클 (공식 문서 기준, 직접 실행하지 못함)
SELECT order_id, NVL(customer_id, 0) FROM orders;
SELECT TO_CHAR(order_date, 'dd-mm-yyyy') FROM orders;
SELECT order_id, DECODE(status, '완료', 1, 0) FROM orders;
SELECT name || ' 님' FROM customers;
```

## 2. SQLite에서 같은 뜻으로 쓰기

NULL 대체입니다.

```sql
SELECT IFNULL(NULL, '대체') AS ifnull, COALESCE(NULL, NULL, '세번째') AS coalesce;
```

```text
ifnull | coalesce
대체 | 세번째
(1행)
```

▶️ 실행함(SQLite 3.55.0).

날짜를 `일-월-년` 모양으로 바꾸는 것은 SQLite에서는 `strftime`으로 했습니다(오라클의 `TO_CHAR`와 **다른 함수·다른 형식 문자**입니다).

```sql
SELECT order_id, strftime('%d-%m-%Y', order_date) AS 날짜 FROM orders WHERE order_id = 101;
```

```text
order_id | 날짜
101 | 05-01-2026
(1행)
```

▶️ 실행함(SQLite 3.55.0).

값에 따른 분기는 `CASE`로 썼습니다. 오라클 `DECODE(status, '완료', 1, 0)`와 같은 뜻으로 쓴 것입니다.

```sql
SELECT status, CASE status WHEN '완료' THEN 1 ELSE 0 END AS 완료여부 FROM orders WHERE order_id IN (101, 103) ORDER BY order_id;
```

```text
status | 완료여부
완료 | 1
취소 | 0
(2행)
```

▶️ 실행함(SQLite 3.55.0).

[[TIP("⚠️ 이름이 같아도 동작이 같다고 단정하지 않기")]]
같은 이름의 함수라도 NULL·형 변환·날짜 형식에서 제품마다 동작이 다를 수 있습니다. 옮길 때는 **문서를 확인하고 두 DB에서 결과를 비교**합니다(04-4의 방법).
[[/TIP]]

## 👣 따라 하기

1. 연습용 오라클에서 위 오라클 쿼리를 실행하고 결과를 적어 둡니다.
2. SQLite 쿼리와 결과를 나란히 비교합니다.
3. 팀 코드에서 쓰는 함수가 표준인지 오라클 전용인지 문서로 확인합니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 날짜 형식 오류 | 형식 문자열(`'dd-mm-yyyy'` 등)을 문서의 예와 대조합니다 |
| NULL 처리 결과가 다름 | `NVL`/`COALESCE`로 NULL을 명시적으로 처리합니다 |

## ➡️ 다음 단계로

상위 N건은 [07-4](07-4-rownum.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 📖 공식 문서 | Oracle Database, SQL Language Reference, NVL / TO_DATE / TO_CHAR(datetime) / SYSDATE / DECODE | https://docs.oracle.com/en/database/oracle/oracle-database/23/sqlrf/NVL.html 등 각 함수 페이지(NVL, TO_DATE, TO_CHAR-datetime, SYSDATE, DECODE) | 2026-12-23 확인. 릴리스 이름은 페이지에서 확인하지 못했고 URL 경로의 `23`만 확인함(링크는 26 경로를 가리킴). 오라클은 직접 실행하지 못함 |
| 직접 실행 | `code/07-sqlite-compare.sql`, `code/oracle_examples.sql`(실행 못함) | 이 책 저장소 | SQLite 3.55.0 만 실행 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 07-2. 오라클에서 첫 쿼리
- 07-4. ROWNUM과 상위 N건
- 04-4. 예전 코드를 ANSI로 바꾸는 연습
