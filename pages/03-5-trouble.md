<!--
**상태**: 🔵 검토 중
**분류**: 03. 조인: 그림으로 이해하기
**태그**: #조인 #점검
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

조인 결과가 이상하면 거의 **늘어남, 누락, NULL** 셋 중 하나입니다. 어디서 달라졌는지 **행 수를 세며** 찾아가는 방법을 익힙니다.

![늘어남·누락·NULL 세 가지 4컷 만화](../assets/p03-5-comic-trouble.png)

## 요약

- **늘어남**: 1:N 관계의 표를 이어 붙이면 행이 늘어 `COUNT(*)`·`SUM`이 부풀 수 있습니다.
- **누락**: INNER JOIN에서 짝이 없거나 조인 키가 NULL인 행은 조용히 빠집니다.
- **NULL**: NULL은 NULL과도 같지 않아서 조인에서 짝이 되지 않습니다.
- 한 표씩 더하며 **행 수를 기록**하고, `DISTINCT`로 덮지 않습니다.

[TOC]

## 1. 늘어남: 같은 주문이 여러 번 셈해집니다

고객별로 주문 수를 구하려고 주문 상품까지 이어 붙였습니다.

```sql
SELECT c.name, COUNT(*) AS 행수, COUNT(DISTINCT o.order_id) AS 주문수
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
JOIN order_items i ON i.order_id = o.order_id
GROUP BY c.customer_id, c.name
ORDER BY c.customer_id;
```

```text
name | 행수 | 주문수
가온 | 3 | 2
나래 | 1 | 1
다솜 | 3 | 2
(3행)
```

▶️ 실행함(SQLite 3.55.0).

![COUNT(*)와 COUNT(DISTINCT) 비교](../assets/p03-5-compare-grow.png)

`행수`는 주문 상품 **줄 수**라서 가온이 3입니다. 실제 **주문 수**는 `COUNT(DISTINCT o.order_id)`의 2입니다. 결과 한 행이 무엇인지(01-4)를 먼저 정해야 합니다.

## 2. 누락: 조용히 빠집니다

조인 키가 NULL인 106번 주문은 INNER JOIN에서 사라졌습니다(03-2). 합계를 낼 때 이런 행이 빠지면 **총액이 적게** 나옵니다.

## 3. NULL은 NULL과도 짝이 아닙니다

주문표를 고객 번호로 자기 자신과 이어 보면, 각 주문이 **자기 자신과 같은 주문 번호**로 짝이 되는지 알 수 있습니다.

```sql
SELECT a.order_id FROM orders a JOIN orders b ON a.customer_id = b.customer_id AND a.order_id = b.order_id ORDER BY a.order_id;
```

```text
order_id
101
102
103
104
105
(5행)
```

▶️ 실행함(SQLite 3.55.0).

105번까지 5행이고 **106번은 자기 자신과도 짝이 되지 않습니다.** 고객 번호가 NULL이면 `=` 비교가 참이 아니기 때문입니다.

## 4. 행 수를 단계마다 세기

표를 한 번에 다 이어 붙이지 말고 **하나씩 더하며** 행 수를 확인합니다.

![조인 점검 순서](../assets/p03-5-flow-check.png)

```sql
SELECT COUNT(*) AS 주문 FROM orders;
SELECT COUNT(*) AS 주문_상품 FROM orders o JOIN order_items i ON i.order_id = o.order_id;
SELECT COUNT(*) AS 상품까지 FROM orders o JOIN order_items i ON i.order_id = o.order_id JOIN products p ON p.product_id = i.product_id;
SELECT COUNT(*) AS 고객까지_INNER FROM orders o JOIN order_items i ON i.order_id = o.order_id JOIN products p ON p.product_id = i.product_id JOIN customers c ON c.customer_id = o.customer_id;
SELECT COUNT(*) AS 고객까지_LEFT FROM orders o JOIN order_items i ON i.order_id = o.order_id JOIN products p ON p.product_id = i.product_id LEFT JOIN customers c ON c.customer_id = o.customer_id;
```

```text
주문
6
(1행)
주문_상품
8
(1행)
상품까지
8
(1행)
고객까지_INNER
7
(1행)
고객까지_LEFT
8
(1행)
```

▶️ 실행함(SQLite 3.55.0).

| 단계 | 행 수 | 읽는 법 |
|---|---|---|
| orders | 6 | 기준 |
| + order_items | 8 | **늘어남**(주문 하나에 상품 여러 줄) |
| + products | 8 | 그대로(줄마다 상품 하나) |
| + customers (INNER) | 7 | **누락**(106번 빠짐) |
| + customers (LEFT) | 8 | 106번 유지 |

[[TIP("⚠️ DISTINCT로 덮지 않기")]]
행이 늘었을 때 `SELECT DISTINCT`를 붙이면 숫자는 맞아 보일 수 있지만, **왜 늘었는지** 모르는 채 덮는 것입니다. 값이 우연히 같은 서로 다른 행이 합쳐져 틀린 결과가 될 수도 있습니다. 원인을 찾고 단위를 정한 뒤에 씁니다.
[[/TIP]]

## 👣 따라 하기

1. 위 `03-5-steps` 쿼리를 모두 실행해 6, 8, 8, 7, 8을 확인합니다.
2. `COUNT(*)` 대신 `COUNT(DISTINCT o.order_id)`로 바꿔 가온이 2가 되는지 봅니다.
3. 합계(`SUM`)를 구할 때 어느 단계에서 행이 늘어나는지 말로 설명해 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 합계가 너무 큼 | 이어 붙인 뒤 행이 늘어 같은 값이 여러 번 더해진 것은 아닌지 봅니다 |
| 건수가 너무 적음 | INNER JOIN에서 빠진 행(NULL 키 포함)을 LEFT JOIN으로 확인합니다 |
| 원인을 모르겠음 | 표를 하나씩 빼고 행 수를 비교합니다 |

## ➡️ 다음 단계로

표 네 개를 잇는 [03-6](03-6-multi.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/03-5-*.sql` | 이 책 저장소 | SQLite 3.55.0 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 01-4. 한 행이 무엇을 뜻하는가
- 03-6. 여러 표 조인하기
- 09-2. AI가 쓴 쿼리 검증하기
