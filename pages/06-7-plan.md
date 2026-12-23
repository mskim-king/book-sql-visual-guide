<!--
**상태**: 🔵 검토 중
**분류**: 06. 성능 좋은 쿼리 만들기
**태그**: #성능 #실행계획
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

실행 계획(execution plan)은 **DB가 쿼리를 어떤 순서와 방법으로 처리할지**를 보여 주는 문서입니다. 모든 것을 읽을 필요는 없고 **세 가지**만 봐도 첫걸음은 충분합니다.

![계획은 DB의 작업 순서라는 4컷 만화](../assets/p06-7-comic-plan.png)

## 요약

- SQLite에서는 쿼리 앞에 `EXPLAIN QUERY PLAN`을 붙입니다.
- 먼저 **SCAN / SEARCH**, 다음 **인덱스 이름**, 다음 **조인 순서와 임시 정렬**을 봅니다.
- 공식 문서는 계획의 출력 형식이 **릴리스마다 바뀔 수 있어** 프로그램이 의존하면 안 된다고 경고합니다. 사람이 읽는 용도입니다.

[TOC]

![계획 읽는 순서](../assets/p06-7-flow-plan.png)

## 1. 계획 보는 법

```sql
EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE customer_id = 7;
```

`code/06_perf_lab.py`는 쿼리마다 이렇게 계획을 뽑아 보여 줍니다.

```text
[인덱스 있음]
  SQL : SELECT * FROM orders WHERE customer_id = 7
  계획: SEARCH orders USING INDEX idx_orders_customer (customer_id=?)
  결과 20행
```

▶️ 실행함(SQLite 3.55.0, `code/06_perf_lab.py`).

## 2. 읽는 순서

| 순서 | 볼 것 | 이 책의 예 |
|---|---|---|
| ① | `SCAN`인가 `SEARCH`인가 | `SCAN orders` → 표 전체 / `SEARCH orders USING INDEX` → 일부 |
| ② | 어떤 인덱스인가, 덮는 인덱스인가 | `idx_orders_customer`, `COVERING INDEX` |
| ③ | 조인 순서(위가 바깥) | `SCAN c` → `SEARCH o` (06-5) |
| ④ | 정렬·중복 제거에 임시 구조가 쓰이는가 | `USE TEMP B-TREE FOR ORDER BY / DISTINCT` |

## 3. 임시 정렬이 보일 때

정렬 열에 인덱스가 **없으면** 임시 구조가 나타납니다.

```text
[정렬(인덱스 없는 열)]
  SQL : SELECT * FROM orders ORDER BY status, order_id LIMIT 10
  계획: SCAN orders
  계획: USE TEMP B-TREE FOR ORDER BY
  결과 10행

[정렬(인덱스 있는 열)]
  SQL : SELECT * FROM orders ORDER BY order_date LIMIT 10
  계획: SCAN orders USING INDEX idx_orders_date
  결과 10행
```

▶️ 실행함(SQLite 3.55.0, `code/06_perf_lab.py`).

앞은 `USE TEMP B-TREE FOR ORDER BY`로 임시 구조를 쓰고, 뒤는 인덱스 순서를 그대로 이용해(`SCAN orders USING INDEX idx_orders_date`) 임시 정렬이 사라졌습니다. 공식 문서도 "인덱스를 쓰는 것이 정렬보다 거의 항상 훨씬 효율적"이라고 설명합니다.

## 4. 다른 제품은?

오라클 등은 계획을 보는 방법과 표시 형식이 다릅니다. 오라클의 계획 읽기는 07장에서 공식 문서 기준으로 다룹니다. 이 컨테이너에서는 실행하지 못했습니다.

[[TIP("🧪 환경에 따라 달라집니다")]]
이 페이지의 실행 계획은 **SQLite 3.55.0과 이 책의 가상 데이터**에서 나온 것입니다. 같은 쿼리도 DB 제품·버전·데이터 양·통계에 따라 계획이 달라질 수 있고, "항상 빠르다"고 단정할 수 없습니다. 이 책은 **시간 숫자를 싣지 않고** 읽는 행 수의 모양(SCAN/SEARCH)과 계획으로 설명합니다.
[[/TIP]]


## 👣 따라 하기

1. 같은 쿼리를 `EXPLAIN QUERY PLAN` 없이, 있이 두 번 실행해 결과와 계획을 모두 봅니다.
2. 계획에서 ①~④를 하나씩 짚어 적어 봅니다.
3. 운영 DB의 계획 조회는 권한과 방법을 **DBA에게 확인**합니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 계획이 길고 어려움 | ①②만 먼저 봅니다 |
| 버전이 바뀌니 표기가 다름 | 공식 문서가 형식이 바뀔 수 있다고 설명합니다. 의미를 기준으로 읽습니다 |

## ➡️ 다음 단계로

페이징과 대량 데이터는 [06-8](06-8-paging.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/06_perf_lab.py` | 이 책 저장소 | SQLite 3.55.0, 가상 데이터를 늘린 실험(시간은 재지 않음) |
| 📖 공식 문서 | SQLite, EXPLAIN QUERY PLAN / Query Planning | https://www.sqlite.org/eqp.html , https://www.sqlite.org/queryplanner.html | 2026-12-23 확인(각 페이지 최종 갱신 2025-05-31, 2026-03-22). 문서에 SQLite 버전 번호는 나오지 않음 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 06-1. 느린 쿼리는 왜 느린가
- 06-5. 조인 성능
- 07장. 오라클 맛보기
