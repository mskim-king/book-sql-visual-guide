<!--
**상태**: 🔵 검토 중
**분류**: 06. 성능 좋은 쿼리 만들기
**태그**: #성능
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

성능의 기본은 **필요한 것만 가져오는 것**입니다. 열은 필요한 만큼만, 행은 조건으로 먼저 줄입니다.

![필요한 열만, 조건은 먼저 4컷 만화](../assets/p06-4-comic-lean.png)

## 요약

- `SELECT *` 대신 **필요한 열만** 씁니다. 덮는 인덱스(06-2)로 풀릴 수도 있습니다.
- `WHERE`로 **행을 먼저 줄인 뒤** 조인·집계하면 다루는 양이 줄어듭니다.
- 결과 **행 수**와 **계획**을 함께 확인합니다.

[TOC]

## 1. 필요한 열만

```sql
SELECT * FROM orders WHERE customer_id = 7;
SELECT customer_id FROM orders WHERE customer_id = 7;
```

```text
[인덱스 있음]
  SQL : SELECT * FROM orders WHERE customer_id = 7
  계획: SEARCH orders USING INDEX idx_orders_customer (customer_id=?)
  결과 20행

[필요한 열만(덮는 인덱스)]
  SQL : SELECT customer_id FROM orders WHERE customer_id = 7
  계획: SEARCH orders USING COVERING INDEX idx_orders_customer (customer_id=?)
  결과 20행
```

▶️ 실행함(SQLite 3.55.0, `code/06_perf_lab.py`).

같은 20행을 찾지만 앞쪽은 `USING INDEX`, 뒤쪽은 `USING COVERING INDEX`입니다. 이 책은 두 쿼리의 시간 차이를 재지 않았고, 이 계획의 차이는 **이 실험의 인덱스 구성**에서 나온 것입니다.

`SELECT *`는 열이 추가되거나 순서가 바뀌면 결과 모양도 바뀌므로, 앞으로 쓸 코드에서는 열을 **이름으로** 적는 것이 안전합니다.

## 2. 행은 조건으로 먼저

```sql
-- 필요한 주문만 먼저 거른 뒤 조인
SELECT c.name, o.order_id
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
WHERE c.city = '서울';
```

조인 결과를 만든 뒤 마지막에 거르기보다 **조건을 가능한 한 일찍** 쓰는 것이 의도를 드러냅니다. 다만 쓰는 순서와 DB의 실제 처리 순서는 다를 수 있습니다(06-5). 어느 쪽이 더 빠른지는 계획으로 확인합니다.

```text
[고객→주문]
  SQL : SELECT c.name, o.order_id FROM customers c JOIN orders o ON o.customer_id = c.customer_id WHERE c.city = '서울'
  계획: SCAN c
  계획: SEARCH o USING COVERING INDEX idx_orders_customer (customer_id=?)
  결과 5000행
```

▶️ 실행함(SQLite 3.55.0, `code/06_perf_lab.py`).

## 3. 결과를 크게 가져오지 않기

- 화면에 보여 줄 만큼만(`LIMIT`) 가져옵니다(06-8).
- 합계·개수는 **DB에서 집계**하고 결과만 받습니다.
- 엑셀로 내려받을 때도 열과 행을 줄입니다.

[[TIP("🧪 환경에 따라 달라집니다")]]
이 페이지의 실행 계획은 **SQLite 3.55.0과 이 책의 가상 데이터**에서 나온 것입니다. 같은 쿼리도 DB 제품·버전·데이터 양·통계에 따라 계획이 달라질 수 있고, "항상 빠르다"고 단정할 수 없습니다. 이 책은 **시간 숫자를 싣지 않고** 읽는 행 수의 모양(SCAN/SEARCH)과 계획으로 설명합니다.
[[/TIP]]


## 👣 따라 하기

1. 자주 쓰는 쿼리에서 `SELECT *`를 찾아 필요한 열로 바꿉니다.
2. 바꾸기 전후의 **결과 행 수**가 같은지 확인합니다.
3. 바꾼 쿼리의 계획을 기록해 둡니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 열을 줄였더니 오류 | 다른 코드가 `SELECT *`의 열 순서에 기대고 있지 않은지 봅니다 |
| 효과가 안 보임 | 데이터가 작으면 차이가 없습니다. 계획으로 확인합니다 |

## ➡️ 다음 단계로

조인 성능은 [06-5](06-5-join-perf.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/06_perf_lab.py` | 이 책 저장소 | SQLite 3.55.0, 가상 데이터를 늘린 실험(시간은 재지 않음) |
| 📖 공식 문서 | SQLite, EXPLAIN QUERY PLAN / Query Planning | https://www.sqlite.org/eqp.html , https://www.sqlite.org/queryplanner.html | 2026-12-23 확인(각 페이지 최종 갱신 2025-05-31, 2026-03-22). 문서에 SQLite 버전 번호는 나오지 않음 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 06-2. 인덱스 한 쪽 이해
- 06-5. 조인 성능
- 06-8. 페이징과 대량 데이터 주의
