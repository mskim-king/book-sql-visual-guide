<!--
**상태**: 🔵 검토 중
**분류**: 02. 조회 기본
**태그**: #기초 #WHERE
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

`WHERE` 조건을 잘 쓰면 필요한 행만 정확히 뽑습니다. 이 페이지는 **AND·OR 순서의 함정**과 `IN`, `BETWEEN`, `LIKE`를 익힙니다.

![괄호가 결과를 바꾼다는 4컷 만화](../assets/p02-2-comic-where.png)

## 요약

- `AND`는 `OR`보다 **먼저** 계산됩니다. 섞어 쓸 때는 **괄호**로 묶습니다.
- `IN`(목록 중 하나), `BETWEEN`(범위, **양 끝 포함**), `LIKE`(글자 패턴)를 씁니다.
- 날짜·문자 비교 방식은 제품마다 다를 수 있습니다.

[TOC]

## 1. AND와 조건 합치기

완료된 주문 중 2월 이후만 찾습니다.

```sql
SELECT order_id, order_date FROM orders WHERE status = '완료' AND order_date >= '2026-02-01' ORDER BY order_id;
```

```text
order_id | order_date
104 | 2026-02-03
105 | 2026-02-10
106 | 2026-02-11
(3행)
```

▶️ 실행함(SQLite 3.55.0).

날짜가 `'2026-02-01'` 같은 문자열이라 크기 비교가 됩니다. 날짜 자료형과 형식은 제품마다 달라 07-2에서 따로 다룹니다.

## 2. AND와 OR 섞을 때의 함정

"서울이나 부산에 살면서 고객 번호가 3 이상"을 찾으려 합니다. 괄호 없이 쓰면 이렇게 됩니다.

```sql
SELECT customer_id, name FROM customers WHERE city = '서울' OR city = '부산' AND customer_id > 2 ORDER BY customer_id;
```

```text
customer_id | name
1 | 가온
3 | 다솜
5 | 마루
(3행)
```

▶️ 실행함(SQLite 3.55.0).

원하던 결과가 아닙니다. 가온(1번)이 포함됐습니다. `AND`가 먼저 묶여서 "서울 **이거나** (부산 **이면서** 3 초과)"로 읽히기 때문입니다. 괄호를 칩니다.

```sql
SELECT customer_id, name FROM customers WHERE (city = '서울' OR city = '부산') AND customer_id > 2 ORDER BY customer_id;
```

```text
customer_id | name
3 | 다솜
5 | 마루
(2행)
```

▶️ 실행함(SQLite 3.55.0).

![괄호 없이와 괄호를 친 결과 비교](../assets/p02-2-compare-paren.png)

## 3. IN, BETWEEN, LIKE

**IN**: 여러 값 중 하나면 참입니다.

```sql
SELECT name FROM customers WHERE city IN ('서울', '대구') ORDER BY customer_id;
```

```text
name
가온
다솜
라온
(3행)
```

▶️ 실행함(SQLite 3.55.0).

**BETWEEN**: 범위 조건이며 **양 끝 값을 포함**합니다. 3000과 9000인 상품이 모두 나옵니다.

```sql
SELECT name, price FROM products WHERE price BETWEEN 3000 AND 9000 ORDER BY price;
```

```text
name | price
노트 | 3000
머그컵 | 9000
(2행)
```

▶️ 실행함(SQLite 3.55.0).

**LIKE**: 글자 패턴입니다. `%`는 "아무 글자 여러 개"입니다.

```sql
SELECT name FROM products WHERE name LIKE '%컵';
SELECT name FROM products WHERE name LIKE '머%';
```

```text
name
머그컵
(1행)
name
머그컵
(1행)
```

▶️ 실행함(SQLite 3.55.0).

위 두 쿼리의 결과는 우연히 같지만 뜻이 다릅니다. `'%컵'`은 "컵으로 끝나는", `'머%'`는 "머로 시작하는"입니다.

[[TIP("⚡ 성능 한 줄 주의")]]
`LIKE '%컵'`처럼 **앞에 `%`가 붙은** 패턴은 인덱스를 쓰기 어려운 대표적인 습관입니다. 이유와 대안은 06-3에서 설명합니다. (이 연습 데이터는 작아서 차이가 보이지 않습니다.)
[[/TIP]]

## 👣 따라 하기

1. 괄호 없는 쿼리와 괄호 있는 쿼리를 모두 실행해 행 수가 3과 2인지 확인합니다.
2. `price BETWEEN 3000 AND 9000`의 양 끝을 바꿔 `3001`로 하면 노트가 빠지는지 봅니다.
3. `city NOT IN ('서울')`로 서울이 아닌 고객이 3명인지 확인합니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 의도와 다른 행이 섞임 | AND·OR 사이에 **괄호**가 필요한지 봅니다 |
| `LIKE`가 안 맞음 | `%`(여러 글자)와 `_`(한 글자)를 구분합니다 |
| 대소문자·공백 문제 | 제품마다 비교 규칙이 다를 수 있어 직접 확인합니다 |

## ➡️ 다음 단계로

묶어서 세고 더하는 법은 [02-3](02-3-group.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/02-2-*.sql` | 이 책 저장소 | SQLite 3.55.0 |
| 확인하지 못함 | 제품별 날짜 형식·대소문자 비교 | 07-2에서 공식 문서로 확인 예정 | |

## 관련 페이지

- 02-1. SELECT·WHERE·정렬
- 06-3. 인덱스를 못 쓰게 만드는 습관
