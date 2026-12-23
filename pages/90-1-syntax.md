<!--
**상태**: 🔵 검토 중
**분류**: 90. 부록
**태그**: #부록 #문법
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

이 책에서 쓴 문법을 한 장에 모았습니다. 아래 결과는 모두 연습 DB에서 **직접 실행**한 것입니다(▶️ 실행함, SQLite 3.55.0).

![쓰는 순서와 읽는 순서가 다르다는 4컷 만화](../assets/p90-1-comic-syntax.png)

## 요약

- 쓰는 순서는 `SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY`입니다.
- 머릿속으로 읽을 때는 **FROM(표) → WHERE(행 거르기) → GROUP BY(묶기) → SELECT(열 고르기) → ORDER BY(정렬)** 순으로 생각하면 이해하기 쉽습니다(저자의 설명 방식).
- 조건의 위치(`ON`·`WHERE`·`HAVING`)가 결과를 바꿉니다(03-3).

[TOC]

## 1. 예제 모음

```sql
SELECT name, city FROM customers WHERE city = '서울' ORDER BY customer_id;
```

```text
name | city
가온 | 서울
다솜 | 서울
(2행)
```

```sql
SELECT city, COUNT(*) AS 인원 FROM customers GROUP BY city HAVING COUNT(*) >= 2;
```

```text
city | 인원
부산 | 2
서울 | 2
(2행)
```

```sql
SELECT c.name, o.order_id FROM customers c INNER JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id <= 102 ORDER BY o.order_id;
```

```text
name | order_id
가온 | 101
가온 | 102
(2행)
```

```sql
SELECT c.name, o.order_id FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id WHERE c.customer_id >= 4 ORDER BY c.customer_id;
```

```text
name | order_id
라온 | NULL
마루 | NULL
(2행)
```

```sql
SELECT name FROM customers WHERE customer_id IN (SELECT customer_id FROM orders WHERE status = '취소');
```

```text
name
나래
(1행)
```

```sql
SELECT name, price FROM products WHERE price BETWEEN 2000 AND 10000 ORDER BY price;
```

```text
name | price
노트 | 3000
머그컵 | 9000
(2행)
```

```sql
SELECT name FROM products WHERE name LIKE '머%';
```

```text
name
머그컵
(1행)
```

```sql
SELECT name, price FROM products ORDER BY price DESC LIMIT 1;
```

```text
name | price
텀블러 | 15000
(1행)
```

▶️ 실행함(SQLite 3.55.0, `code/90-syntax.sql`).

## 2. 한눈에 정리

| 하고 싶은 일 | 문법 | 본문 |
|---|---|---|
| 열 고르기·행 거르기 | `SELECT … FROM … WHERE …` | 02-1 |
| 정렬·상위 몇 건 | `ORDER BY … [DESC]`, `LIMIT n`(SQLite) | 02-1, 07-4 |
| 여러 조건 | `AND`·`OR`·`IN`·`BETWEEN`·`LIKE` | 02-2 |
| 묶어 세기 | `GROUP BY`, `HAVING` | 02-3 |
| 표 잇기 | `INNER JOIN`·`LEFT JOIN … ON` | 03장 |
| 안에 쿼리 | `IN (SELECT …)`, `EXISTS` | 05-1 |
| 집합 | `UNION`·`INTERSECT`·`EXCEPT` | 05-4 |
| 바꾸기 | `INSERT`·`UPDATE`·`DELETE` (+ `WHERE`, 트랜잭션) | 08-1 |

## 👣 따라 하기

1. 위 예제를 연습 DB에서 하나씩 실행하고 결과가 같은지 봅니다.
2. 내 질문 하나를 골라 어떤 절이 필요한지 표에서 찾아 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 결과가 이상함 | 한 절씩 빼고 행 수를 비교합니다(03-5) |
| 제품이 다름 | 제품별 차이는 07-6, 90-4를 봅니다 |

## ➡️ 다음 단계로

자주 나는 오류는 [90-2](90-2-errors.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/90-syntax.sql` | 이 책 저장소 | SQLite 3.55.0, 가상 연습 DB |
| 저자 구성 | 정리·그림 | 이 책 | |

## 관련 페이지

- 02장. 기초 쿼리
- 03장. 조인
- 90-2. 자주 나는 오류와 해결
