<!--
**상태**: 🔵 검토 중
**분류**: 90. 부록
**태그**: #부록 #오류
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

오류 메시지는 **단서**입니다. 일부러 오류를 내어 SQLite 3.55.0이 실제로 돌려준 메시지를 모았습니다(▶️ 실행함).

![오류 메시지는 단서라는 4컷 만화](../assets/p90-2-comic-errors.png)

## 요약

- 메시지에 나온 **열·표 이름**을 그대로 읽으면 대부분 원인이 보입니다.
- 오류 없이 돌지만 결과가 이상한 경우(예: 아래 E3)가 더 위험합니다.
- 메시지 문구는 **제품·버전마다 다릅니다.** 이 표는 SQLite 3.55.0 기준입니다.

[TOC]

## 1. 실제 메시지 모음

| 상황 | 쿼리 | 결과 |
|---|---|---|
| 없는 열 이름 | `SELECT customer FROM orders` | OperationalError: no such column: customer |
| 없는 표 이름 | `SELECT * FROM order` | OperationalError: near "order": syntax error |
| GROUP BY 에 없는 열을 집계 없이 선택 | `SELECT customer_id, status, COUNT(*) FROM orders GROUP BY customer_id` | 오류 없이 실행됨: 4행 |
| 같은 열 이름이 두 표에 있어 모호함 | `SELECT order_id FROM orders o JOIN order_items i ON i.order_id = o.order_id` | OperationalError: ambiguous column name: order_id |
| WHERE 에서 집계 함수 사용 | `SELECT customer_id FROM orders WHERE COUNT(*) > 1 GROUP BY customer_id` | OperationalError: misuse of aggregate: COUNT() |
| WHERE 뒤에 조건이 없음 | `SELECT name city FROM customers WHERE` | OperationalError: incomplete input |
| 기본키 중복 | `INSERT INTO customers VALUES (1, '중복', '서울')` | IntegrityError: UNIQUE constraint failed: customers.customer_id |
| NOT NULL 열에 NULL | `INSERT INTO customers VALUES (9, NULL, '서울')` | IntegrityError: NOT NULL constraint failed: customers.name |

▶️ 실행함(SQLite 3.55.0, `code/90_errors.py`).

## 2. 해결 방향

| 상황 | 해 볼 것 |
|---|---|
| 없는 열·표 | 철자와 별칭을 확인합니다(00-2의 표 구조) |
| 예약어를 표 이름으로 | `order` 같은 예약어는 쓰지 않거나 따옴표로 감싸는 방법이 제품마다 다름 → 공식 문서 확인 |
| 모호한 열 이름 | `o.order_id`처럼 **표 별칭**을 붙입니다(03-6) |
| `WHERE`에서 집계 | 집계 조건은 `HAVING`에 씁니다(02-3) |
| 문법 오류 | 쿼리 끝부분과 쉼표·괄호를 확인합니다 |
| 중복·NULL 제약 | 키와 필수 열을 확인합니다(01-1, 08-1) |

## 3. 오류가 안 나는데 이상한 경우

E3처럼 `GROUP BY`에 없는 열(`status`)을 집계 없이 골랐는데 SQLite는 **오류 없이 4행**을 돌려주었습니다. 이때 그 열의 값이 **어느 행의 것인지** 이 책은 확인하지 못했으며, 다른 제품은 오류를 낼 수 있습니다(확인하지 못함). 결과가 의도와 맞는지 늘 확인하세요(09-2).

## 👣 따라 하기

1. `python code/90_errors.py`를 실행해 같은 메시지가 나오는지 확인합니다.
2. 내가 자주 만나는 오류를 표에 한 줄 추가해 둡니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 메시지를 이해하지 못함 | 쓰는 제품·버전과 함께 구조만(실제 데이터 없이) 물어봅니다(09-3) |

## ➡️ 다음 단계로

조인 그림은 [90-3](90-3-join-gallery.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/90_errors.py` | 이 책 저장소 | SQLite 3.55.0, 가상 연습 DB |
| 저자 구성 | 정리·그림 | 이 책 | |

## 관련 페이지

- 03-5. 조인 결과가 이상할 때
- 09-2. AI가 쓴 쿼리 검증하기
