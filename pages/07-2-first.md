<!--
**상태**: 🔵 검토 중
**분류**: 07. 오라클 맛보기
**태그**: #오라클 #NULL
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

오라클에서 첫 쿼리를 쓸 때 만나는 **DUAL**, 자료형 세 가지, 그리고 가장 헷갈리는 **빈 문자열과 NULL**을 봅니다.

> ⚠️ **이 페이지의 오라클 내용은 오라클 공식 문서를 읽고 옮긴 것이며, 이 책은 오라클을 직접 실행하지 못했습니다.** 오라클 결과 행은 싣지 않았습니다. 업무에 쓰기 전에 **내 오라클 환경에서 직접 실행해 확인**하세요(`code/oracle_examples.sql`). 페이지 안의 ▶️ 실행함은 SQLite 3.55.0 결과입니다.

![DUAL과 빈 문자열이 다르다는 4컷 만화](../assets/p07-2-comic-first.png)

## 요약

- `SELECT 1 FROM DUAL`: **DUAL**은 오라클이 만든 한 줄짜리 표입니다. 문서에 따르면 **릴리스 23부터** `FROM DUAL` 없이도 됩니다.
- 오라클은 **길이 0인 문자 값을 NULL로 취급**한다고 문서에 있습니다.
- 그래서 빈 문자열이 있는 데이터를 SQLite 등에서 옮길 때 **결과가 달라질 수** 있습니다.

[TOC]

## 1. DUAL

공식 문서(Selecting from the DUAL Table)의 설명을 옮깁니다.

- DUAL은 오라클이 데이터 사전과 함께 **자동으로 만든 표**로, 열 하나(`DUMMY`, `VARCHAR2(1)`)에 행 하나(값 `X`)가 있습니다.
- **상수식을 계산할 때** `SELECT`로 쓰기 좋습니다.
- "릴리스 23부터는 표현식을 선택할 때 `FROM DUAL`을 **생략할 수 있다**."

```sql
-- 오라클 (공식 문서 기준, 직접 실행하지 못함)
SELECT 1 FROM DUAL;
```

SQLite는 `FROM` 없이도 됩니다.

```sql
SELECT 1 AS 값;
```

```text
값
1
(1행)
```

▶️ 실행함(SQLite 3.55.0).

## 2. 자료형 세 가지

오라클 문서(Data Types)가 설명하는 대표 자료형입니다.

| 자료형 | 문서 설명(옮김) |
|---|---|
| `VARCHAR2(size)` | 길이가 변하는 문자열. 최대 길이는 설정에 따라 4000 또는 32767 |
| `NUMBER(p, s)` | 정밀도 p, 소수 자릿수 s의 수 |
| `DATE` | 기원전 4712년 1월 1일~서기 9999년 12월 31일. **연·월·일·시·분·초**를 가지며 소수 초와 시간대는 없음 |

문서는 `VARCHAR` 자료형은 쓰지 말고 **`VARCHAR2`를 쓰라**고 합니다. `DATE`에 **시간까지 들어간다**는 점이 다른 제품과 헷갈리기 쉽습니다.

## 3. 빈 문자열과 NULL

오라클 문서(Nulls)에서 확인한 문장입니다.

- "데이터베이스는 **길이가 0인 문자 값을 NULL로 취급**한다."
- 같은 페이지의 참고: 오라클은 **빈 문자열을 NULL과 같게 취급하지 말 것**을 권장한다.
- "NULL을 검사하려면 **`IS NULL`·`IS NOT NULL`만** 쓴다. NULL은 어떤 값이나 다른 NULL과도 같거나 다르다고 할 수 없다."

![빈 문자열은 NULL일까요](../assets/p07-2-compare-null.png)

같은 질문을 SQLite에서 실행하면 다릅니다.

```sql
SELECT '' IS NULL AS 빈문자열은_NULL이다, NULL IS NULL AS NULL은_NULL이다;
```

```text
빈문자열은_NULL이다 | NULL은_NULL이다
0 | 1
(1행)
```

▶️ 실행함(SQLite 3.55.0).

SQLite에서는 빈 문자열이 NULL이 **아니므로**(0) 같은 데이터라도 `IS NULL` 결과가 달라질 수 있습니다. 데이터를 옮기거나 조건을 쓸 때 반드시 확인하세요(01-3).

## 4. 문자열 이어 붙이기와 NULL

오라클의 연결 연산자 `||`에 대해 문서는 "길이가 0인 문자열을 다른 피연산자와 연결하면 **항상 다른 피연산자**가 된다"고 설명합니다. 다른 연산자는 NULL이 끼면 NULL이 되지만 **연결(`||`)은 예외**라고 합니다. 반면 SQLite는 이렇게 동작했습니다.

```sql
SELECT 'a' || NULL AS 문자_연결_NULL, 'a' || '' AS 문자_연결_빈문자열;
```

```text
문자_연결_NULL | 문자_연결_빈문자열
NULL | a
(1행)
```

▶️ 실행함(SQLite 3.55.0).

SQLite에서는 `'a' || NULL`이 NULL이었습니다. 제품마다 NULL과 연결의 동작이 다를 수 있다는 예입니다.

## 👣 따라 하기

1. 연습용 오라클에서 `SELECT 1 FROM DUAL`을 실행합니다.
2. `SELECT 1 FROM DUAL WHERE '' IS NULL`을 실행해 문서의 설명대로 나오는지 확인합니다.
3. SQLite 결과와 비교해 표로 정리해 둡니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `FROM` 절이 필요하다는 오류 | 버전 23 미만이면 `FROM DUAL`을 씁니다(문서 기준) |
| 빈 문자열 조건이 안 맞음 | 오라클에서는 빈 문자열이 NULL로 취급됩니다. `IS NULL`로 확인 |

## ➡️ 다음 단계로

자주 쓰는 함수는 [07-3](07-3-functions.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 📖 공식 문서 | Oracle Database, SQL Language Reference, Selecting from the DUAL Table | https://docs.oracle.com/en/database/oracle/oracle-database/23/sqlrf/Selecting-from-the-DUAL-Table.html | 2026-12-23 확인. 릴리스 이름은 페이지에서 확인하지 못했고 URL 경로의 `23`만 확인함(링크는 26 경로를 가리킴). 오라클은 직접 실행하지 못함 |
| 📖 공식 문서 | Oracle Database, SQL Language Reference, Data Types | https://docs.oracle.com/en/database/oracle/oracle-database/23/sqlrf/Data-Types.html | 2026-12-23 확인. 본문 앞부분만 원문으로 확인. 릴리스 이름은 페이지에서 확인하지 못했고 URL 경로의 `23`만 확인함(링크는 26 경로를 가리킴). 오라클은 직접 실행하지 못함 |
| 📖 공식 문서 | Oracle Database, SQL Language Reference, Nulls / Concatenation Operator | https://docs.oracle.com/en/database/oracle/oracle-database/23/sqlrf/Nulls.html , https://docs.oracle.com/en/database/oracle/oracle-database/23/sqlrf/Concatenation-Operator.html | 2026-12-23 확인. 릴리스 이름은 페이지에서 확인하지 못했고 URL 경로의 `23`만 확인함(링크는 26 경로를 가리킴). 오라클은 직접 실행하지 못함 |
| 직접 실행 | `code/07-sqlite-compare.sql`, `code/oracle_examples.sql`(실행 못함) | 이 책 저장소 | SQLite 3.55.0 만 실행 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 01-3. NULL과 중복
- 07-1. 오라클이란
- 07-3. 자주 쓰는 함수
