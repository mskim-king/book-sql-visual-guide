<!--
**상태**: 🔵 검토 중
**분류**: 06. 성능 좋은 쿼리 만들기
**태그**: #성능
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

"취소된 주문이 있는 고객"처럼 같은 질문을 **IN**, **EXISTS**, **조인**으로 쓸 수 있습니다. 결과는 같아도 **계획은 다를 수 있습니다.**

![같은 질문 세 가지 쓰는 법 4컷 만화](../assets/p06-6-comic-inexists.png)

## 요약

- 세 쿼리 모두 **100행**으로 같은 결과였습니다.
- 계획은 서로 달랐습니다. 이는 **이 실험의 SQLite와 데이터**에서의 결과입니다.
- 무엇이 빠른지는 제품·버전·데이터·인덱스에 따라 달라지므로 **내 DB에서 계획으로 확인**합니다.

[TOC]

## 1. 세 가지로 쓰기

```text
[IN]
  SQL : SELECT name FROM customers WHERE customer_id IN (SELECT customer_id FROM orders WHERE status = '취소')
  계획: SEARCH customers USING INTEGER PRIMARY KEY (rowid=?)
  계획: LIST SUBQUERY 1
  계획: SCAN orders
  결과 100행

[EXISTS]
  SQL : SELECT name FROM customers c WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id AND o.status = '취소')
  계획: SCAN c
  계획: SEARCH o EXISTS USING INDEX idx_orders_customer (customer_id=?)
  결과 100행

[JOIN + DISTINCT]
  SQL : SELECT DISTINCT c.name FROM customers c JOIN orders o ON o.customer_id = c.customer_id WHERE o.status = '취소'
  계획: SCAN o
  계획: SEARCH c USING INTEGER PRIMARY KEY (rowid=?)
  계획: USE TEMP B-TREE FOR DISTINCT
  결과 100행
```

▶️ 실행함(SQLite 3.55.0, `code/06_perf_lab.py`).

| 방식 | 이 실험에서의 계획 모양 |
|---|---|
| IN | 서브쿼리(`SCAN orders`)로 목록을 만든 뒤 고객을 `PRIMARY KEY`로 찾음 |
| EXISTS | 고객을 `SCAN`하며 주문을 `idx_orders_customer`로 찾음(EXISTS) |
| JOIN + DISTINCT | 주문을 `SCAN`하며 고객을 찾고, 중복 제거에 `TEMP B-TREE`를 사용 |

SQLite 공식 문서는 `USE TEMP B-TREE FOR DISTINCT`를 "DISTINCT 처리를 위해 임시 b-tree를 쓸 수 있다"는 뜻으로 설명합니다. 계획이 서로 다르다는 것 자체가 핵심입니다. 어느 쪽이 더 빠른지는 **이 책에서 측정하지 않았습니다.**

## 2. 고르는 기준

| 상황 | 권장 |
|---|---|
| "있는지 없는지"만 필요 | `EXISTS` / `NOT EXISTS`(NULL에도 안전, 05-1) |
| 목록과 비교, 목록이 작음 | `IN` |
| 상대 표의 열도 결과에 필요 | 조인 |
| 조인 때문에 `DISTINCT`가 필요해짐 | **EXISTS가 더 적합한지** 의심(03-5, 01-4) |

`JOIN + DISTINCT`는 중복을 `DISTINCT`로 덮은 모양이라, 원인을 모르고 쓰면 위험합니다(03-5).

## 3. 안전한 방법

1. 먼저 **결과가 같은지** 비교합니다(행 수와 값).
2. 같은 결과의 쿼리들의 **계획**을 비교합니다.
3. 데이터가 클 때는 DBA와 함께 **운영과 비슷한 환경**에서 측정합니다.

[[TIP("🧪 환경에 따라 달라집니다")]]
이 페이지의 실행 계획은 **SQLite 3.55.0과 이 책의 가상 데이터**에서 나온 것입니다. 같은 쿼리도 DB 제품·버전·데이터 양·통계에 따라 계획이 달라질 수 있고, "항상 빠르다"고 단정할 수 없습니다. 이 책은 **시간 숫자를 싣지 않고** 읽는 행 수의 모양(SCAN/SEARCH)과 계획으로 설명합니다.
[[/TIP]]


## 👣 따라 하기

1. 세 쿼리를 실행해 모두 100행인지 확인합니다.
2. 계획의 `SCAN`·`SEARCH`가 어느 표에서 나오는지 비교해 적어 둡니다.
3. `NOT IN`, `NOT EXISTS`, `LEFT JOIN … IS NULL`도 같은 방식으로 비교해 봅니다(05-1, 03-3).

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 세 방식의 결과가 다름 | NULL 처리와 중복(DISTINCT) 때문일 수 있습니다 |
| 어느 쪽이 빠른지 모르겠음 | 단정하지 말고 계획과 측정으로 확인합니다 |

## ➡️ 다음 단계로

실행 계획 읽는 법은 [06-7](06-7-plan.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/06_perf_lab.py` | 이 책 저장소 | SQLite 3.55.0, 가상 데이터를 늘린 실험(시간은 재지 않음) |
| 📖 공식 문서 | SQLite, EXPLAIN QUERY PLAN / Query Planning | https://www.sqlite.org/eqp.html , https://www.sqlite.org/queryplanner.html | 2026-12-23 확인(각 페이지 최종 갱신 2025-05-31, 2026-03-22). 문서에 SQLite 버전 번호는 나오지 않음 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 03-3. OUTER JOIN
- 05-1. 서브쿼리와 IN·EXISTS
- 06-7. 실행 계획 읽기 첫걸음
