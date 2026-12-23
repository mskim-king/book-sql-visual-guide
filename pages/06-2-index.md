<!--
**상태**: 🔵 검토 중
**분류**: 06. 성능 좋은 쿼리 만들기
**태그**: #성능 #인덱스
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

인덱스(index)는 **책의 색인**과 같습니다. 단어를 찾을 때 책을 처음부터 넘기지 않고 색인에서 쪽수를 찾듯이, DB도 인덱스에서 행의 위치를 찾습니다.

![책의 색인과 같다는 4컷 만화](../assets/p06-2-comic-index.png)

## 요약

- 인덱스는 **자주 찾는 열**에 만듭니다. 찾기는 빨라지지만 **쓰기와 저장 공간**에는 부담이 됩니다.
- 만든 뒤에는 **실제로 쓰이는지** 실행 계획으로 확인합니다.
- **필요한 열만** 꺼내면 표를 안 읽고 인덱스만으로 답하는 `COVERING INDEX`가 될 수 있습니다.

[TOC]

![인덱스 한 쪽 이해](../assets/p06-2-cards-index.png)

## 1. 인덱스 만들기와 효과

```sql
CREATE INDEX idx_orders_customer ON orders(customer_id);
```

만들기 전에는 `SCAN orders`였고(06-1), 만든 뒤에는 `SEARCH orders USING INDEX`로 바뀌었습니다.

```text
[인덱스 있음]
  SQL : SELECT * FROM orders WHERE customer_id = 7
  계획: SEARCH orders USING INDEX idx_orders_customer (customer_id=?)
  결과 20행
```

▶️ 실행함(SQLite 3.55.0, `code/06_perf_lab.py`).

## 2. 필요한 열만 꺼내면: 덮는 인덱스

`SELECT *`는 표의 모든 열이 필요하지만, `customer_id`만 필요하면 인덱스에 이미 그 값이 들어 있어 **표를 읽지 않아도** 됩니다. 계획에는 `COVERING INDEX`라고 나옵니다.

```text
[필요한 열만(덮는 인덱스)]
  SQL : SELECT customer_id FROM orders WHERE customer_id = 7
  계획: SEARCH orders USING COVERING INDEX idx_orders_customer (customer_id=?)
  결과 20행
```

▶️ 실행함(SQLite 3.55.0, `code/06_perf_lab.py`).

SQLite 공식 문서는 덮는 인덱스를 "쿼리가 쓰는 열을 모두 담고 있어서 원래 표를 볼 필요가 없는 인덱스"라는 취지로 설명합니다(Query Planning 문서, 인덱스 절).

## 3. 인덱스의 대가

| 얻는 것 | 치르는 것 |
|---|---|
| 조건·조인에서 **찾기가 빨라짐** | 행을 넣고 고칠 때 **인덱스도 함께 갱신** |
| 정렬을 인덱스로 대신할 수도 있음(06-8) | **저장 공간**이 더 듦 |

이 책은 쓰기 비용을 숫자로 재지 않았습니다. "인덱스는 많을수록 좋다"고 단정하지 말고, **자주 쓰는 조건과 조인 열**에 필요한 만큼만 만듭니다.

## 4. 어떤 열에 만들까

- `WHERE`에 자주 쓰는 열, 조인에 쓰는 열(예: `orders.customer_id`).
- 기본키로 찾을 때는 계획에 `INTEGER PRIMARY KEY`, `sqlite_autoindex` 같은 표기가 나왔습니다(06-5). 제품별로 기본키 인덱스가 어떻게 만들어지는지는 이 책에서 확인하지 못했습니다.
- 값의 종류가 아주 적은 열(예: 완료/취소)은 효과가 작을 수 있습니다. 이 책에서는 수치로 확인하지 않았으므로 DBA·실행 계획으로 확인하세요.

[[TIP("🧪 환경에 따라 달라집니다")]]
이 페이지의 실행 계획은 **SQLite 3.55.0과 이 책의 가상 데이터**에서 나온 것입니다. 같은 쿼리도 DB 제품·버전·데이터 양·통계에 따라 계획이 달라질 수 있고, "항상 빠르다"고 단정할 수 없습니다. 이 책은 **시간 숫자를 싣지 않고** 읽는 행 수의 모양(SCAN/SEARCH)과 계획으로 설명합니다.
[[/TIP]]


## 👣 따라 하기

1. `CREATE INDEX` 전후로 같은 쿼리의 계획을 비교합니다(SCAN → SEARCH).
2. `SELECT *`와 `SELECT customer_id`의 계획 차이(`USING INDEX` / `USING COVERING INDEX`)를 확인합니다.
3. 운영 DB에서는 `CREATE INDEX`를 **DBA와 상의 없이 실행하지 않습니다.**

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 인덱스를 만들었는데 계획이 그대로 | 조건에서 열을 가공하지 않았는지 봅니다(06-3) |
| 쓰기가 느려짐 | 필요 없는 인덱스가 있는지 DBA와 점검합니다 |

## ➡️ 다음 단계로

인덱스를 못 쓰게 만드는 습관은 [06-3](06-3-bad-habits.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/06_perf_lab.py` | 이 책 저장소 | SQLite 3.55.0, 가상 데이터를 늘린 실험(시간은 재지 않음) |
| 📖 공식 문서 | SQLite, EXPLAIN QUERY PLAN / Query Planning | https://www.sqlite.org/eqp.html , https://www.sqlite.org/queryplanner.html | 2026-12-23 확인(각 페이지 최종 갱신 2025-05-31, 2026-03-22). 문서에 SQLite 버전 번호는 나오지 않음 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 06-1. 느린 쿼리는 왜 느린가
- 06-3. 인덱스를 못 쓰게 만드는 습관
- 06-7. 실행 계획 읽기 첫걸음
