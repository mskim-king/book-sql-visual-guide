<!--
**상태**: 🔵 검토 중
**분류**: 03. 조인: 그림으로 이해하기
**태그**: #조인 #INNER
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

`JOIN`만 쓰면 **INNER JOIN**입니다. 양쪽 표에 **짝이 있는 행만** 남습니다.

![짝이 있는 행만 남는다는 4컷 만화](../assets/p03-2-comic-inner.png)

## 요약

- INNER JOIN = **양쪽 모두에 있는 것**(벤다이어그램의 겹치는 부분).
- 짝이 없는 행(NULL 키 포함)은 **오류 없이 조용히 빠집니다.**
- 조건은 `ON`(이어 붙이는 규칙)과 `WHERE`(결과 거르기)에 나눠 씁니다.

[TOC]

## 1. 벤다이어그램으로 보기

![INNER JOIN은 겹치는 부분](../assets/p03-2-venn-inner.png)

칠한 곳이 결과에 남는 행입니다. 왼쪽 원은 orders, 오른쪽 원은 customers이고, 겹치는 곳은 "짝이 있는" 5행입니다. 벤다이어그램은 **어느 행이 남는지** 보는 개념 그림이며, 행이 **몇 개로 늘어나는지**는 보여 주지 못합니다. 그것은 행 연결 그림(03-1)으로 확인합니다.

## 2. 실행해 보기

```sql
SELECT o.order_id, c.name, c.city
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
ORDER BY o.order_id;
```

```text
order_id | name | city
101 | 가온 | 서울
102 | 가온 | 서울
103 | 나래 | 부산
104 | 다솜 | 서울
105 | 다솜 | 서울
(5행)
```

▶️ 실행함(SQLite 3.55.0).

![INNER JOIN 결과와 빠진 행](../assets/p03-2-table-inner.png)

결과에 없는 행은 세 가지입니다. 106번 주문(고객 NULL), 라온, 마루(주문 없음). INNER JOIN은 이 행들을 알려 주지 않습니다.

## 3. WHERE로 더 거르기

서울 고객의 완료된 주문만 봅니다.

```sql
SELECT o.order_id, c.name
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE c.city = '서울' AND o.status = '완료'
ORDER BY o.order_id;
```

```text
order_id | name
101 | 가온
102 | 가온
104 | 다솜
105 | 다솜
(4행)
```

▶️ 실행함(SQLite 3.55.0).

INNER JOIN에서는 조건을 `ON`에 쓰든 `WHERE`에 쓰든 **결과가 같습니다.** 하지만 LEFT JOIN에서는 달라지니 습관을 들여 둡니다(03-3).

## 4. INNER를 쓸 때와 조심할 때

| 상황 | 판단 |
|---|---|
| 주문과 고객이 **둘 다 있는 것만** 필요 | INNER JOIN |
| 주문 없는 고객도 목록에 있어야 함 | LEFT JOIN(03-3) |
| 개수·합계를 구하는데 값이 이상함 | 조인 키 NULL·1:N 확인(03-5) |

## 👣 따라 하기

1. `INNER JOIN` 쿼리를 실행해 5행인지 확인합니다.
2. `WHERE c.city = '부산'`으로 바꿔 1행(103번)인지 봅니다.
3. 결과에서 빠진 세 행이 무엇인지 그림과 대조해 말해 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 있어야 할 행이 안 나옴 | 그 행의 조인 키가 NULL이거나 상대 표에 없는지 봅니다 |
| `INNER`를 안 썼는데 되나 | 됩니다. `JOIN`은 `INNER JOIN`과 같은 뜻입니다 |

## ➡️ 다음 단계로

짝이 없는 행도 남기는 [03-3](03-3-outer.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/03-2-*.sql` | 이 책 저장소 | SQLite 3.55.0 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 03-1. 조인이 필요한 이유
- 03-3. OUTER JOIN
