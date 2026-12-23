<!--
**상태**: 🔵 검토 중
**분류**: 05. 한 단계 위
**태그**: #응용 #윈도함수
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

`GROUP BY`는 행을 **합쳐서** 줄입니다. 윈도 함수(window function)는 **행은 그대로 두고** 옆에 순위·누적 같은 계산 값을 붙입니다.

![행은 그대로, 옆에 계산만 붙이는 4컷 만화](../assets/p05-3-comic-window.png)

## 요약

- 모양: `함수() OVER (PARTITION BY 묶음 ORDER BY 순서)`.
- `PARTITION BY`는 **묶음을 나눌 뿐 행을 합치지 않습니다.**
- 순위(`RANK`), 합계(`SUM`) 같은 함수를 **행 옆에** 붙입니다.

[TOC]

## 1. 분류별 순위

문구류와 생활용품 안에서 따로 가격이 높은 순서로 순위를 매깁니다.

```sql
SELECT name, category, price,
       RANK() OVER (PARTITION BY category ORDER BY price DESC) AS 순위
FROM products
ORDER BY category, 순위;
```

```text
name | category | price | 순위
노트 | 문구 | 3000 | 1
펜 | 문구 | 1500 | 2
텀블러 | 생활 | 15000 | 1
머그컵 | 생활 | 9000 | 2
(4행)
```

▶️ 실행함(SQLite 3.55.0).

![PARTITION BY 로 분류별 순위](../assets/p05-3-table-rank.png)

4행이 그대로 남고 `순위` 열이 붙었습니다. `GROUP BY`였다면 분류별로 한 행씩만 남았을 것입니다.

## 2. 묶음 합계와 누적 합계

주문 상품의 수량을 **주문별 합계**(`PARTITION BY order_id`)와 **누적 합계**(`ORDER BY`만)로 한 번에 붙입니다.

```sql
SELECT order_id, product_id, qty,
       SUM(qty) OVER (PARTITION BY order_id) AS 주문합계,
       SUM(qty) OVER (ORDER BY order_id, product_id) AS 누적
FROM order_items
ORDER BY order_id, product_id;
```

```text
order_id | product_id | qty | 주문합계 | 누적
101 | 1 | 2 | 3 | 2
101 | 2 | 1 | 3 | 3
102 | 3 | 1 | 1 | 4
103 | 1 | 1 | 1 | 5
104 | 2 | 3 | 4 | 8
104 | 4 | 1 | 4 | 9
105 | 1 | 5 | 5 | 14
106 | 3 | 2 | 2 | 16
(8행)
```

▶️ 실행함(SQLite 3.55.0).

- `주문합계`: 101번 주문은 2+1=3이 두 행 모두에 붙습니다.
- `누적`: 줄 순서대로 2, 3, 4, 5, 8, 9, 14, 16으로 더해 갑니다.

같은 합계를 `GROUP BY`로 구하면 **주문당 한 행**으로 줄어듭니다.

```sql
SELECT order_id, SUM(qty) AS 주문합계 FROM order_items GROUP BY order_id ORDER BY order_id;
```

```text
order_id | 주문합계
101 | 3
102 | 1
103 | 1
104 | 4
105 | 5
106 | 2
(6행)
```

▶️ 실행함(SQLite 3.55.0).

| 구분 | 행 수 | 용도 |
|---|---|---|
| `GROUP BY` | 묶음당 1행 | 묶음별 요약표 |
| 윈도 함수 | 원래 행 수 유지 | 각 행 옆에 순위·누적·묶음 합계 |

[[TIP("🧪 제품별 지원")]]
윈도 함수는 이 책의 연습 환경(SQLite 3.55.0)에서 실행했습니다. 오라클 등 다른 제품의 지원 범위와 세부 문법은 이 페이지에서 확인하지 못했으므로, 쓰기 전에 해당 제품의 공식 문서를 확인하세요. 동점이 있을 때 순위를 어떻게 매기는지는 이 연습 데이터(동점 없음)로 확인하지 않았으므로 다루지 않습니다.
[[/TIP]]

## 👣 따라 하기

1. `RANK() OVER (PARTITION BY category ORDER BY price DESC)`를 `ASC`로 바꿔 순위가 뒤집히는지 봅니다.
2. `PARTITION BY`를 지우면 순위가 4행 전체에서 매겨지는지 확인합니다.
3. 누적 합계의 마지막 값이 전체 수량 합계(16)와 같은지 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 행이 줄어듦 | `GROUP BY`를 섞지 않았는지 봅니다. 윈도 함수는 행을 줄이지 않습니다 |
| 누적이 의도와 다름 | `ORDER BY`에 **동점이 없는 열**을 함께 넣어 순서를 확정합니다 |
| 오류가 남 | 제품·버전의 지원 여부를 공식 문서로 확인합니다 |

## ➡️ 다음 단계로

결과를 위아래로 합치는 [05-4](05-4-set.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/05-3-*.sql` | 이 책 저장소 | SQLite 3.55.0 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 02-3. 집계
- 05-2. WITH(CTE)
- 05-4. 집합 연산
