<!--
**상태**: 🔵 검토 중
**분류**: 02. 조회 기본
**태그**: #기초 #집계
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

"고객이 도시별로 몇 명인지", "상품별로 몇 개 팔렸는지"처럼 **묶어서 계산**하는 것이 집계입니다. `GROUP BY`와 `HAVING`, 그리고 `WHERE`와의 차이를 익힙니다.

![묶어서 세고 더하는 4컷 만화](../assets/p02-3-comic-group.png)

## 요약

- 집계 함수: `COUNT`(개수), `SUM`(합), `AVG`(평균), `MIN`, `MAX`.
- `GROUP BY`는 같은 값끼리 **묶고**, `HAVING`은 **묶은 결과**를 거릅니다. 묶기 **전** 행 거르기는 `WHERE`입니다.
- **NULL도 하나의 묶음**이 됩니다.

[TOC]

## 1. 묶어서 세기

도시별 고객 수입니다.

```sql
SELECT city, COUNT(*) AS 고객수 FROM customers GROUP BY city ORDER BY city;
```

```text
city | 고객수
대구 | 1
부산 | 2
서울 | 2
(3행)
```

▶️ 실행함(SQLite 3.55.0).

## 2. 묶어서 더하기

상품별 총 판매 수량입니다.

```sql
SELECT product_id, SUM(qty) AS 총수량 FROM order_items GROUP BY product_id ORDER BY product_id;
```

```text
product_id | 총수량
1 | 8
2 | 4
3 | 3
4 | 1
(4행)
```

▶️ 실행함(SQLite 3.55.0).

![product_id 별로 qty를 더합니다](../assets/p02-3-table-group.png)

## 3. 묶은 결과를 거르기: HAVING

총 수량이 4 이상인 상품만 남깁니다.

```sql
SELECT product_id, SUM(qty) AS 총수량 FROM order_items GROUP BY product_id HAVING SUM(qty) >= 4 ORDER BY product_id;
```

```text
product_id | 총수량
1 | 8
2 | 4
(2행)
```

▶️ 실행함(SQLite 3.55.0).

집계 값(`SUM(qty)`)은 묶은 **뒤**에야 정해지므로, 그 조건은 `WHERE`가 아니라 `HAVING`에 씁니다.

## 4. WHERE와 HAVING을 함께

"완료된 주문만 대상으로, 고객별 주문이 2건 이상"을 찾습니다. `WHERE`로 먼저 행을 거르고(취소 제외), 묶은 뒤 `HAVING`으로 거릅니다.

```sql
SELECT customer_id, COUNT(*) AS 주문수 FROM orders WHERE status = '완료' GROUP BY customer_id HAVING COUNT(*) >= 2 ORDER BY customer_id;
```

```text
customer_id | 주문수
1 | 2
3 | 2
(2행)
```

▶️ 실행함(SQLite 3.55.0).

## 5. NULL도 묶음입니다

고객 번호별 주문 수를 그냥 세어 보면 고객 번호가 **NULL인 행도 하나의 묶음**으로 나옵니다.

```sql
SELECT customer_id, COUNT(*) AS 주문수 FROM orders GROUP BY customer_id ORDER BY customer_id;
```

```text
customer_id | 주문수
NULL | 1
1 | 2
2 | 1
3 | 2
(4행)
```

▶️ 실행함(SQLite 3.55.0).

106번 주문(비회원)이 `NULL` 묶음이 됩니다. 정렬할 때 NULL이 맨 앞에 나오는 것은 SQLite의 동작이며, NULL을 앞에 둘지 뒤에 둘지는 제품마다 다를 수 있습니다(07장에서 공식 문서로 확인).

## 6. 처리되는 순서

![쓰는 순서와 처리되는 순서](../assets/p02-3-flow-order.png)

`WHERE`는 묶기 전, `HAVING`은 묶은 뒤라는 점이 핵심입니다. 이 그림은 **개념적인 순서**이고 실제 내부 실행은 제품이 최적화합니다.

[[TIP("⚠️ GROUP BY에 없는 열을 SELECT에 쓰지 않기")]]
표준 SQL에서는 `GROUP BY`에 쓰지 않은 열을 집계 함수 없이 `SELECT`에 쓸 수 없고, 제품에 따라 오류가 납니다. SQLite처럼 허용하는 제품은 어느 값이 나올지 정해지지 않을 수 있으니 쓰지 않는 습관을 들입니다. 오라클에서의 동작은 07장에서 공식 문서 기준으로 확인합니다.
[[/TIP]]

## 👣 따라 하기

1. `COUNT(*)` 대신 `SUM(qty)`로 바꿔 보고 결과 열 이름이 어떻게 달라지는지 봅니다.
2. `HAVING SUM(qty) >= 4`를 `>= 5`로 바꾸면 몇 행이 남는지 확인합니다. (정답: 1행, 상품 1)
3. `WHERE status = '완료'`를 빼면 주문 수가 어떻게 달라지는지 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `WHERE`에 집계 함수를 썼더니 오류 | 집계 조건은 `HAVING`으로 옮깁니다 |
| 합계가 너무 큼 | 이어 붙이며 행이 늘지 않았는지 봅니다(01-4) |
| 묶음에 NULL이 섞임 | `WHERE 열 IS NOT NULL`로 먼저 거를지 정합니다 |

## ➡️ 다음 단계로

표 두 개를 이어 붙이는 [03장 조인](03-1-why.md)으로 갑니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/02-3-*.sql` | 이 책 저장소 | SQLite 3.55.0 |
| 확인하지 못함 | 제품별 NULL 정렬 위치·GROUP BY 규칙 | 07장에서 공식 문서로 확인 예정 | |

## 관련 페이지

- 01-3. NULL과 중복
- 01-4. 한 행이 무엇을 뜻하는가
