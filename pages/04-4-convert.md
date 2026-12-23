<!--
**상태**: 🔵 검토 중
**분류**: 04. ANSI 방식과 예전 방식 비교
**태그**: #ANSI #실습
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

예전 방식 쿼리를 ANSI로 옮기는 연습입니다. 옮긴 뒤에는 **반드시 결과를 비교**합니다.

![조건을 나눠 옮기는 4컷 만화](../assets/p04-4-comic-convert.png)

## 요약

- **표를 잇는 조건은 `ON`**, 나머지 거르는 조건은 `WHERE`에 둡니다.
- 안쪽 조인은 기계적으로 바꿀 수 있고, 바꾼 뒤 **행 수와 값을 비교**합니다.
- 외부 조인 `(+)`는 **남기는 쪽을 먼저 판단**해 `LEFT`/`RIGHT JOIN`으로 옮깁니다.

[TOC]

![바꾸는 네 걸음](../assets/p04-4-flow-convert.png)

## 1. 연습 1: 표 두 개

```sql
-- 바꿀 쿼리
SELECT o.order_id, c.name
FROM orders o, customers c
WHERE o.customer_id = c.customer_id;
```

정답입니다.

```sql
SELECT o.order_id, c.name
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id;
```

## 2. 연습 2: 표 세 개 + 거르는 조건

```sql
-- 바꿀 쿼리
SELECT c.name, o.order_id, i.product_id
FROM customers c, orders o, order_items i
WHERE c.customer_id = o.customer_id
  AND o.order_id = i.order_id
  AND o.status = '완료';
```

`WHERE`의 세 조건 중 **표를 잇는 두 개**는 `ON`으로, `status = '완료'`는 `WHERE`에 남깁니다.

```sql
SELECT c.name, o.order_id, i.product_id
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items i ON o.order_id = i.order_id
WHERE o.status = '완료';
```

두 쿼리를 `04_compare.py`가 실행해 비교한 결과입니다. ▶️ 실행함(SQLite 3.55.0)

```text
① 표 두 개 (고객·주문): 예전 방식 5행 / ANSI 5행 / 결과 같음
② 표 세 개 + 조건 (완료된 주문의 상품 줄): 예전 방식 6행 / ANSI 6행 / 결과 같음
③ 표 네 개 (주문 상품 줄마다 금액): 예전 방식 7행 / ANSI 7행 / 결과 같음
④ WHERE 를 깜빡한 예전 방식: 30행 (주문 6 × 고객 5)
⑤ ON 없이 쓴 JOIN: SQLite 3.55.0 에서는 30행 (제품에 따라 오류일 수 있음)
```

①~③ 모두 **행 수와 값이 같았습니다.**

## 3. 연습 3: 외부 조인 (+)

```sql
-- 바꿀 쿼리 (오라클 (+) 방식, 직접 실행하지 못함)
SELECT o.order_id, c.name
FROM orders o, customers c
WHERE o.customer_id = c.customer_id(+);
```

`(+)`가 **customers 쪽**에 붙었으므로 **orders의 모든 행을 남기는** 왼쪽 외부 조인입니다(공식 문서 기준, 04-2). 정답입니다.

```sql
SELECT o.order_id, c.name
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.customer_id
ORDER BY o.order_id;
```

```text
order_id | name
101 | 가온
102 | 가온
103 | 나래
104 | 다솜
105 | 다솜
106 | NULL
(6행)
```

▶️ 실행함(SQLite 3.55.0).

결과 6행은 SQLite에서 실행한 것입니다. `(+)` 원본이 오라클에서 같은 결과를 내는지는 이 책에서 확인하지 못했으므로, **오라클에서 바꿀 때는 두 결과를 직접 비교**하세요.

## 4. 바꾼 뒤 점검표

- [ ] 행 수가 같은가?
- [ ] 값이 같은가? (정렬 후 비교)
- [ ] 표를 잇는 조건이 모두 `ON`에 들어갔는가?
- [ ] 외부 조인이면 남길 쪽이 맞는가? (LEFT/RIGHT)
- [ ] `WHERE`에 오른쪽 표 조건을 쓰면 외부 조인이 줄어든다는 점(03-3)을 확인했는가?

## 👣 따라 하기

1. 연습 1·2를 직접 바꿔 쓰고 `04_compare.py`와 같은 방법으로 결과를 비교합니다.
2. 연습 3에서 `(+)`가 어느 표에 붙었는지 짚고, `LEFT`와 `RIGHT` 중 무엇인지 말해 봅니다.
3. 내 업무 코드 하나를 골라 바꿔 보되, **운영 DB가 아닌 복사본**에서 비교합니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 바꿨더니 행이 줄어듦 | 외부 조인이 INNER가 되지 않았는지(조건 위치) 봅니다 |
| 바꿨더니 행이 늘어남 | `ON` 조건이 빠졌거나 1:N 표가 추가됐는지 봅니다 |
| `(+)`의 방향이 헷갈림 | `(+)`가 붙은 표가 **짝이 없으면 NULL이 되는 쪽**입니다 |

## ➡️ 다음 단계로

조회를 더 넓히는 [05장 서브쿼리·CTE·윈도우](05-1-subquery.md)로 갑니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/04_compare.py`, `code/04-2-*.sql` | 이 책 저장소 | SQLite 3.55.0 |
| 📖 공식 문서 | Oracle Database SQL Language Reference, Joins, 'Outer Joins' 절 | https://docs.oracle.com/en/database/oracle/oracle-database/23/sqlrf/Joins.html | 2026-12-23 확인. 문서 본문 추출에서 정확한 릴리스 이름은 확인하지 못했고 URL 경로의 `23`만 확인함. 오라클은 직접 실행하지 못함 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 04-1. 같은 결과를 두 가지로
- 04-2. 오라클 (+) 와 ANSI LEFT JOIN
- 03-3. OUTER JOIN
