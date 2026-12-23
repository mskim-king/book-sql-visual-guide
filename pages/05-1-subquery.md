<!--
**상태**: 🔵 검토 중
**분류**: 05. 한 단계 위
**태그**: #응용 #서브쿼리
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

서브쿼리는 **쿼리 안에 괄호로 넣은 또 다른 쿼리**입니다. "평균보다 비싼 상품"처럼 **먼저 구해야 하는 값**이 있을 때 씁니다.

![쿼리 안의 쿼리 4컷 만화](../assets/p05-1-comic-subquery.png)

## 요약

- 서브쿼리는 `WHERE`·`FROM`·`SELECT` 어디에나 올 수 있습니다.
- 목록과 비교는 **`IN`**, "있는지 없는지"는 **`EXISTS`**.
- **`NOT IN` 목록에 NULL이 있으면 결과가 0행**이 될 수 있습니다. 가장 흔한 함정입니다.

[TOC]

## 1. 값 하나를 돌려주는 서브쿼리

먼저 괄호 안의 평균가를 봅니다.

```sql
SELECT AVG(price) AS 평균가 FROM products;
```

```text
평균가
7125.0
(1행)
```

▶️ 실행함(SQLite 3.55.0).

이 값보다 비싼 상품을 한 번에 찾습니다.

```sql
SELECT name, price FROM products WHERE price > (SELECT AVG(price) FROM products) ORDER BY price;
```

```text
name | price
머그컵 | 9000
텀블러 | 15000
(2행)
```

▶️ 실행함(SQLite 3.55.0).

평균 7125보다 비싼 머그컵(9000)과 텀블러(15000)가 나옵니다.

## 2. IN: 목록 중 하나

주문한 적이 있는 고객입니다.

```sql
SELECT name FROM customers WHERE customer_id IN (SELECT customer_id FROM orders) ORDER BY customer_id;
```

```text
name
가온
나래
다솜
(3행)
```

▶️ 실행함(SQLite 3.55.0).

## 3. NOT IN의 함정

주문한 적이 **없는** 고객을 찾으려고 `NOT IN`을 썼습니다.

```sql
SELECT name FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM orders) ORDER BY customer_id;
```

```text
name
(0행)
```

▶️ 실행함(SQLite 3.55.0).

**0행**입니다. 라온과 마루가 나와야 하는데 사라졌습니다. 서브쿼리 목록에 106번 주문의 `NULL`이 섞여 있어서, `NOT IN`의 비교가 참이 되지 못하기 때문입니다(01-3의 NULL 규칙).

![NOT IN 과 NOT EXISTS](../assets/p05-1-compare-notin.png)

해결 방법은 두 가지입니다. NULL을 빼거나:

```sql
SELECT name FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM orders WHERE customer_id IS NOT NULL) ORDER BY customer_id;
```

```text
name
라온
마루
(2행)
```

▶️ 실행함(SQLite 3.55.0).

`NOT EXISTS`를 쓰는 것입니다.

```sql
SELECT name FROM customers c WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id) ORDER BY c.customer_id;
```

```text
name
라온
마루
(2행)
```

▶️ 실행함(SQLite 3.55.0).

`EXISTS`는 "조건에 맞는 행이 **하나라도 있는지**"만 봅니다. NULL에 휘둘리지 않아서 일반적으로 더 안전합니다. 03-3의 `LEFT JOIN … IS NULL`도 같은 질문을 푸는 또 다른 방법이며, 세 방식의 성능 비교는 06-6에서 다룹니다.

## 4. FROM 안의 서브쿼리

중간 집계를 표처럼 쓸 수도 있습니다. 고객별 주문 수를 먼저 구해 고객 이름과 붙입니다.

```sql
SELECT c.name, t.주문수
FROM customers c
JOIN (SELECT customer_id, COUNT(*) AS 주문수 FROM orders GROUP BY customer_id) t
  ON t.customer_id = c.customer_id
ORDER BY c.customer_id;
```

```text
name | 주문수
가온 | 2
나래 | 1
다솜 | 2
(3행)
```

▶️ 실행함(SQLite 3.55.0).

[[TIP("📖 여러 단계는 05-2로")]]
서브쿼리가 두세 겹 쌓이면 읽기 어려워집니다. 그럴 때는 다음 페이지의 `WITH`(CTE)로 중간 결과에 이름을 붙여 나눕니다.
[[/TIP]]

## 👣 따라 하기

1. `NOT IN`, `NOT IN … IS NOT NULL`, `NOT EXISTS`를 모두 실행해 0행, 2행, 2행을 확인합니다.
2. `price > (SELECT AVG(price) …)`를 `<`로 바꿔 보고 어떤 상품이 나오는지 봅니다. (정답: 노트, 펜)
3. 서브쿼리를 괄호 단위로 따로 실행해 보며 읽어 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `NOT IN` 결과가 비어 있음 | 서브쿼리 결과에 NULL이 있는지 봅니다. `NOT EXISTS`로 바꿔 봅니다 |
| 서브쿼리가 여러 행을 돌려줘 오류 | 비교 연산자(`>` 등) 뒤에는 **값 하나**만 와야 합니다. `IN`을 씁니다 |
| 읽기 어려움 | 05-2의 `WITH`로 나눕니다 |

## ➡️ 다음 단계로

서브쿼리를 이름 붙여 나누는 [05-2](05-2-cte.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/05-1-*.sql` | 이 책 저장소 | SQLite 3.55.0 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 01-3. NULL과 중복
- 03-3. OUTER JOIN
- 06-6. IN과 EXISTS
