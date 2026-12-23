<!--
**상태**: 🔵 검토 중
**분류**: 06. 성능 좋은 쿼리 만들기
**태그**: #성능 #조인
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

조인이 느려지는 흔한 이유는 **조인 열에 인덱스가 없거나**, **너무 많은 행이 조인에 들어가는 것**입니다. DB가 조인을 처리하는 대표적인 방식 세 가지도 알아 둡니다.

![조인 방식은 DB가 고른다는 4컷 만화](../assets/p06-5-comic-joinperf.png)

## 요약

- 대표적인 조인 방식은 **Nested Loops, Hash, Sort Merge**입니다(오라클 SQL 튜닝 가이드).
- **어느 방식을 쓸지는 옵티마이저가 비용으로 고릅니다.**
- SQLite는 공식 문서에 따르면 **모든 조인을 중첩 스캔(nested scans)** 으로 처리하며, 계획에는 표마다 SCAN/SEARCH 한 줄이 나옵니다.

[TOC]

![조인 방식 세 가지](../assets/p06-5-cards-joinmethods.png)

## 1. 오라클 문서가 말하는 세 방식

오라클 SQL 튜닝 가이드(Joins 장)에서 확인한 내용입니다(영어 원문을 옮김).

| 방식 | 문서 설명(옮김) |
|---|---|
| Nested Loops | **작은 데이터 부분집합**을 조인할 때 유용하고, **조인 조건이 안쪽 표를 효율적으로 찾는 방법**일 때 좋습니다. 일반적으로 **조인 조건에 인덱스가 있는 작은 표**에서 잘 동작합니다 |
| Hash Join | **상대적으로 많은 양의 데이터**를 조인하고(또는 작은 표의 큰 비율), 조인이 **등호(equijoin)** 일 때 고려합니다. **작은 쪽이 메모리에 들어갈 때** 가장 비용 효율적입니다 |
| Sort Merge | 이 문서에서 방식 이름은 확인했지만 **고려되는 조건은 원문으로 확인하지 못했습니다** |

또한 문서는 "옵티마이저가 통계에 따라 **추정 비용이 가장 낮은 방식**을 고른다"고 설명합니다. 오라클은 이 컨테이너에서 실행하지 못했으므로 계획 예제는 싣지 않습니다.

## 2. SQLite에서 계획으로 보기

SQLite는 공식 문서에서 모든 조인을 중첩 스캔으로 구현한다고 설명하고, 계획의 위쪽 줄이 바깥 반복입니다. 고객(서울)에서 주문을 찾아가는 조인입니다.

```text
[고객→주문]
  SQL : SELECT c.name, o.order_id FROM customers c JOIN orders o ON o.customer_id = c.customer_id WHERE c.city = '서울'
  계획: SCAN c
  계획: SEARCH o USING COVERING INDEX idx_orders_customer (customer_id=?)
  결과 5000행

[주문→주문상품]
  SQL : SELECT o.order_id, i.qty FROM orders o JOIN order_items i ON i.order_id = o.order_id WHERE o.customer_id = 7
  계획: SEARCH o USING COVERING INDEX idx_orders_customer (customer_id=?)
  계획: SEARCH i USING INDEX sqlite_autoindex_order_items_1 (order_id=?)
  결과 40행
```

▶️ 실행함(SQLite 3.55.0, `code/06_perf_lab.py`).

- 첫 쿼리: 바깥은 `SCAN c`(서울 고객 조건), 안쪽은 `SEARCH o … USING COVERING INDEX`입니다. 안쪽 표를 **인덱스로 찾아가므로** 고객 한 명마다 주문을 빠르게 모읍니다.
- 둘째 쿼리: 바깥은 `SEARCH o`(고객 7번의 주문), 안쪽은 주문 상품 표의 기본키 인덱스(`sqlite_autoindex`)로 찾아갑니다.

만약 안쪽 표의 조인 열에 인덱스가 **없다면** 바깥 행 하나마다 안쪽 표를 훑게 될 수 있습니다. 이 책은 그 경우를 따로 실험하지 않았습니다.

## 3. 쓰는 순서와 처리 순서

`FROM`에 쓴 표의 순서가 곧 실제 처리 순서라고 단정할 수 없습니다. 오라클 문서도 옵티마이저가 가능한 조인 순서·방식·접근 경로로 계획을 만들어 **비용이 가장 낮은 것**을 고른다고 설명합니다(03-6).

[[TIP("🧪 환경에 따라 달라집니다")]]
이 페이지의 실행 계획은 **SQLite 3.55.0과 이 책의 가상 데이터**에서 나온 것입니다. 같은 쿼리도 DB 제품·버전·데이터 양·통계에 따라 계획이 달라질 수 있고, "항상 빠르다"고 단정할 수 없습니다. 이 책은 **시간 숫자를 싣지 않고** 읽는 행 수의 모양(SCAN/SEARCH)과 계획으로 설명합니다.
[[/TIP]]


## 👣 따라 하기

1. 조인에 쓰는 열(`o.customer_id`)에 인덱스가 있는지 확인합니다.
2. 두 쿼리의 계획에서 어느 표가 바깥(SCAN/SEARCH 위쪽)이고 안쪽인지 짚어 봅니다.
3. 조인 전에 `WHERE`로 행을 줄일 수 있는지 봅니다(06-4).

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 조인이 느림 | 조인 열 인덱스, 늘어나는 행 수(03-5), 계획 순으로 봅니다 |
| 계획이 낯섦 | 제품 문서의 계획 읽기 설명을 봅니다(07장) |

## ➡️ 다음 단계로

IN·EXISTS·조인 중 무엇을 쓸지는 [06-6](06-6-in-exists.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/06_perf_lab.py` | 이 책 저장소 | SQLite 3.55.0, 가상 데이터를 늘린 실험(시간은 재지 않음) |
| 📖 공식 문서 | SQLite, EXPLAIN QUERY PLAN / Query Planning | https://www.sqlite.org/eqp.html , https://www.sqlite.org/queryplanner.html | 2026-12-23 확인(각 페이지 최종 갱신 2025-05-31, 2026-03-22). 문서에 SQLite 버전 번호는 나오지 않음 |
| 📖 공식 문서 | Oracle Database SQL Tuning Guide, Joins | https://docs.oracle.com/en/database/oracle/oracle-database/23/tgsql/joins.html | 2026-12-23 확인. 본문 일부만 원문으로 확인했고 릴리스 이름은 확인하지 못함. 오라클은 직접 실행하지 못함 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 03-6. 여러 표 조인하기
- 06-2. 인덱스 한 쪽 이해
- 06-6. IN·EXISTS·조인
