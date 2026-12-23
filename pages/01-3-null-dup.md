<!--
**상태**: 🔵 검토 중
**분류**: 01. 데이터의 특성 알기 (조인 전에 꼭)
**태그**: #기초 #NULL #중복
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

NULL과 중복은 **결과가 조용히 틀리는** 가장 흔한 원인입니다. 오류 메시지도 없이 행이 빠지거나 개수가 달라집니다.

![NULL은 0도 빈칸도 아니라는 4컷 만화](../assets/p01-3-comic-null.png)

## 요약

- **NULL은 "값을 모름"** 입니다. 0도 빈 문자열도 아닙니다.
- NULL은 `= NULL`로 찾을 수 없고 **`IS NULL`** 로 찾습니다.
- `<>` 같은 비교에서도 **NULL 행은 빠집니다.** `COUNT(열)`도 NULL을 세지 않습니다.
- 중복은 **DISTINCT**로 걷어내되, 왜 중복이 생겼는지 먼저 생각합니다.

[TOC]

## 1. NULL을 찾는 법

106번 주문처럼 고객 번호가 비어 있는 행을 찾아 봅니다. ▶️ 실행함(SQLite 3.55.0)

```sql
SELECT order_id FROM orders WHERE customer_id = NULL;
```

```text
order_id
(0행)
```

```sql
SELECT order_id FROM orders WHERE customer_id IS NULL;
```

```text
order_id
106
(1행)
```

![= NULL 과 IS NULL](../assets/p01-3-compare-null.png)

`= NULL`은 오류 없이 **0행**을 돌려줍니다. NULL은 "모르는 값"이라 무엇과 비교해도 참이 되지 않기 때문입니다.

## 2. 비교에서 NULL 행이 빠지는 자리

가온(1번)이 **아닌** 고객의 주문을 찾아 봅니다.

```sql
SELECT order_id, customer_id FROM orders WHERE customer_id <> 1 ORDER BY order_id;
```

```text
order_id | customer_id
103 | 2
104 | 3
105 | 3
(3행)
```

▶️ 실행함. **106번 주문은 결과에 없습니다.** 고객 번호가 NULL이라 `<> 1`도 참이 아니기 때문입니다.

![<> 1 에는 NULL 행이 빠집니다](../assets/p01-3-table-null.png)

"1번이 아닌 모든 주문"을 원했다면 `WHERE customer_id <> 1 OR customer_id IS NULL`처럼 NULL을 따로 챙겨야 합니다.

## 3. 세는 방법에 따라 개수가 달라집니다

```sql
SELECT COUNT(*) AS 전체행, COUNT(customer_id) AS 고객있는행 FROM orders;
```

```text
전체행 | 고객있는행
6 | 5
(1행)
```

▶️ 실행함. `COUNT(*)`는 **행 수**, `COUNT(열)`은 **그 열이 NULL이 아닌 행 수**입니다.

## 4. 중복과 DISTINCT

고객이 사는 도시를 그대로 뽑으면 같은 도시가 반복됩니다.

```sql
SELECT city FROM customers ORDER BY customer_id;
```

```text
city
서울
부산
서울
대구
부산
(5행)
```

```sql
SELECT DISTINCT city FROM customers ORDER BY city;
```

```text
city
대구
부산
서울
(3행)
```

▶️ 실행함. `DISTINCT`는 중복을 하나로 합쳐 **3행**이 됩니다.

[[TIP("⚠️ DISTINCT로 덮어 두지 않기")]]
조인 결과에 중복이 보여서 일단 `DISTINCT`를 붙이는 습관은 위험합니다. **왜 중복이 생겼는지**(관계가 1:N이라서인지, 조건이 빠져서인지)를 확인하지 않으면 틀린 결과를 감춥니다. 01-4와 03-5에서 원인을 찾는 법을 다룹니다.
[[/TIP]]

## 5. 빈 문자열과 NULL

빈 문자열 `''`와 NULL은 **다른 개념**입니다. 다만 제품에 따라 취급이 다를 수 있으므로, 오라클은 07-2에서 공식 문서 기준으로 따로 다룹니다.

## 👣 따라 하기

1. `WHERE customer_id = NULL`과 `IS NULL`을 모두 실행해 결과가 다른지 확인합니다.
2. `customer_id <> 1`과 `customer_id <> 1 OR customer_id IS NULL`의 행 수를 비교합니다. (정답: 3행, 4행)
3. `COUNT(*)`와 `COUNT(customer_id)`가 왜 다른지 말로 설명해 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 조건을 걸었는데 행이 사라짐 | 그 열에 NULL이 있는지 `IS NULL`로 확인합니다 |
| 개수가 예상과 다름 | `COUNT(*)`와 `COUNT(열)` 중 어느 것을 썼는지 봅니다 |

## ➡️ 다음 단계로

결과의 "한 행"이 무엇인지 정하는 법은 [01-4](01-4-grain.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/01-3-*.sql` | 이 책 저장소 | SQLite 3.55.0 |
| 확인하지 못함 | 제품별 NULL·빈 문자열 취급 차이 | 07-2에서 공식 문서로 확인 예정 | |

## 관련 페이지

- 01-1. 표·행·열·키
- 02-3. 집계: COUNT·SUM·GROUP BY·HAVING
