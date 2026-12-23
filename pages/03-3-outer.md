<!--
**상태**: 🔵 검토 중
**분류**: 03. 조인: 그림으로 이해하기
**태그**: #조인 #OUTER
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

한쪽 표의 행을 **짝이 없어도 모두 남기고** 싶을 때 OUTER JOIN을 씁니다. 짝이 없는 쪽의 열은 NULL로 채워집니다.

![한쪽을 다 남기고 싶을 때 4컷 만화](../assets/p03-3-comic-outer.png)

## 요약

- **LEFT JOIN**: 왼쪽 표(FROM 쪽)의 행을 모두 남김.
- **RIGHT JOIN**: 오른쪽 표의 행을 모두 남김. **FULL JOIN**: 양쪽 모두.
- 짝 없는 행만 찾으려면 `LEFT JOIN` + `WHERE 오른쪽.키 IS NULL`.
- LEFT JOIN에서는 **조건을 ON에 쓰느냐 WHERE에 쓰느냐**로 결과가 달라집니다.

[TOC]

## 1. 벤다이어그램으로 한눈에

![OUTER JOIN 벤다이어그램 모음](../assets/p03-3-venn-four.png)

## 2. LEFT JOIN

주문을 기준으로 고객을 붙입니다. 106번 주문도 남습니다.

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

이번에는 고객을 기준으로 주문을 붙입니다. 주문 없는 고객도 남고, 주문이 둘인 고객은 행이 둘이 됩니다.

```sql
SELECT c.name, o.order_id
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
ORDER BY c.customer_id, o.order_id;
```

```text
name | order_id
가온 | 101
가온 | 102
나래 | 103
다솜 | 104
다솜 | 105
라온 | NULL
마루 | NULL
(7행)
```

▶️ 실행함(SQLite 3.55.0).

![LEFT JOIN 결과 7행](../assets/p03-3-table-left.png)

## 3. RIGHT JOIN과 FULL JOIN

```sql
SELECT c.name, o.order_id
FROM orders o
RIGHT JOIN customers c ON o.customer_id = c.customer_id
ORDER BY c.customer_id, o.order_id;
```

```text
name | order_id
가온 | 101
가온 | 102
나래 | 103
다솜 | 104
다솜 | 105
라온 | NULL
마루 | NULL
(7행)
```

▶️ 실행함(SQLite 3.55.0).

위 결과는 고객 기준 LEFT JOIN과 같은 7행입니다. 표 순서만 바꾼 것입니다. 그래서 실무에서는 **RIGHT JOIN 대신 표 순서를 바꿔 LEFT JOIN**을 많이 씁니다.

```sql
SELECT c.name, o.order_id
FROM customers c
FULL OUTER JOIN orders o ON o.customer_id = c.customer_id
ORDER BY c.customer_id, o.order_id;
```

```text
name | order_id
NULL | 106
가온 | 101
가온 | 102
나래 | 103
다솜 | 104
다솜 | 105
라온 | NULL
마루 | NULL
(8행)
```

▶️ 실행함(SQLite 3.55.0).

FULL JOIN은 양쪽 모두를 남겨 8행입니다. 이 실행 환경(SQLite 3.55.0)에서는 RIGHT·FULL JOIN이 동작했지만, 모든 제품·버전이 지원하는 것은 아닙니다. 제품별 지원 여부는 04장과 07장에서 공식 문서로 확인합니다.

## 4. 짝이 없는 것만 찾기

주문이 한 건도 없는 고객은 누구일까요?

```sql
SELECT c.name
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL
ORDER BY c.customer_id;
```

```text
name
라온
마루
(2행)
```

▶️ 실행함(SQLite 3.55.0).

`LEFT JOIN`으로 주문을 붙인 뒤 주문 번호가 NULL인 행만 남긴 것입니다. 같은 질문을 `NOT EXISTS`로도 풀 수 있고, 성능 면에서의 비교는 06-6에서 다룹니다.

## 5. ON과 WHERE는 다릅니다

`status = '완료'` 조건을 **ON에 쓸 때**와 **WHERE에 쓸 때**를 비교합니다.

```sql
SELECT c.name, o.order_id
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = '완료'
ORDER BY c.customer_id, o.order_id;
SELECT c.name, o.order_id
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE o.status = '완료'
ORDER BY c.customer_id, o.order_id;
```

```text
name | order_id
가온 | 101
가온 | 102
나래 | NULL
다솜 | 104
다솜 | 105
라온 | NULL
마루 | NULL
(7행)
name | order_id
가온 | 101
가온 | 102
다솜 | 104
다솜 | 105
(4행)
```

▶️ 실행함(SQLite 3.55.0).

![ON과 WHERE의 차이](../assets/p03-3-compare-onwhere.png)

- **ON에 쓴 경우**: 고객 7행이 모두 남고, 조건에 안 맞는 주문(나래의 취소 건)만 NULL이 됩니다.
- **WHERE에 쓴 경우**: NULL 행은 조건이 참이 아니라서 걸러져 4행이 됩니다. 사실상 INNER JOIN이 되어 버립니다.

[[TIP("⚠️ LEFT JOIN이 INNER처럼 보일 때")]]
LEFT JOIN 뒤에 **오른쪽 표의 열**로 `WHERE` 조건을 걸면 NULL 행이 사라져 LEFT JOIN을 쓴 의미가 없어집니다. "짝이 없는 행도 남기고 싶다"면 그 조건은 `ON`에 쓰고, 정말 거르고 싶을 때만 `WHERE`에 씁니다.
[[/TIP]]

## 👣 따라 하기

1. 고객 기준 LEFT JOIN으로 7행이 나오는지 확인합니다.
2. `WHERE o.order_id IS NULL`을 붙여 라온·마루만 남는지 봅니다.
3. 위 ON / WHERE 두 쿼리를 모두 실행해 7행과 4행을 확인합니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| LEFT JOIN인데 행이 안 남음 | 오른쪽 표 열로 WHERE 조건을 걸지 않았는지 봅니다 |
| 어느 쪽이 왼쪽인지 헷갈림 | `FROM`에 먼저 쓴 표가 왼쪽입니다 |
| RIGHT/FULL이 오류 | 제품에 따라 미지원일 수 있습니다. 표 순서를 바꿔 LEFT JOIN으로 씁니다 |

## ➡️ 다음 단계로

모든 조합을 만드는 CROSS JOIN은 [03-4](03-4-cross-self.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/03-3-*.sql` | 이 책 저장소 | SQLite 3.55.0 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 03-2. INNER JOIN
- 03-5. 조인 결과가 이상할 때
- 06-6. IN과 EXISTS
