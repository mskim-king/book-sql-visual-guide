<!--
**상태**: 🔵 검토 중
**분류**: 07. 오라클 맛보기
**태그**: #오라클 #성능 #실행계획
**작성일**: 2026-12-23
-->
> 📅 **최종 확인**: 2026-12-23

오라클에서도 성능을 볼 때 **실행 계획**부터 봅니다. 문서가 소개하는 도구를 정리합니다.

> ⚠️ **이 페이지의 오라클 내용은 오라클 공식 문서를 읽고 옮긴 것이며, 이 책은 오라클을 직접 실행하지 못했습니다.** 오라클 결과 행은 싣지 않았습니다. 업무에 쓰기 전에 **내 오라클 환경에서 직접 실행해 확인**하세요(`code/oracle_examples.sql`). 페이지 안의 ▶️ 실행함은 SQLite 3.55.0 결과입니다.

![EXPLAIN PLAN으로 계획을 보는 4컷 만화](../assets/p07-5-comic-tuning.png)

## 요약

- `EXPLAIN PLAN FOR 쿼리;` 다음 `SELECT * FROM TABLE(DBMS_XPLAN.DISPLAY);`로 계획을 봅니다.
- 계획은 **PLAN_TABLE**이라는 표에 한 단계씩 저장됩니다(기본).
- `DBMS_STATS`로 **옵티마이저 통계**를 보거나 조정합니다. 운영 DB에서는 **DBA와 상의**합니다.

[TOC]

![오라클 계획 보는 순서](../assets/p07-5-flow-plan.png)

## 1. EXPLAIN PLAN

오라클 문서(SQL Language Reference, EXPLAIN PLAN)에서 확인한 내용입니다.

- "`EXPLAIN PLAN` 문은 오라클이 **지정한 SQL을 실행할 때 따르는 실행 계획**을 알아내는 데 쓴다."
- 이 문은 실행 계획의 **각 단계를 설명하는 행을 지정한 표에 넣는다.** `INTO`를 생략하면 **내 스키마의 `PLAN_TABLE`** 을 쓴다고 가정한다.
- 이 문서만으로는 **EXPLAIN PLAN이 대상 SQL을 실행하는지**는 분명하지 않았습니다(❓ 확인하지 못함). 운영 DB에서는 영향을 DBA에게 확인하세요.

## 2. DBMS_XPLAN

문서(DBMS_XPLAN)는 이 패키지가 "**EXPLAIN PLAN 명령의 출력을 미리 정해진 여러 형식으로 쉽게 보여 준다**"고 설명하고, `DISPLAY` 함수는 "**계획 표의 내용을 보여 준다**"고 합니다. 문서의 예 모양은 다음과 같습니다.

```sql
-- 오라클 (공식 문서 기준, 직접 실행하지 못함)
EXPLAIN PLAN FOR
SELECT * FROM orders WHERE customer_id = 7;

SELECT * FROM TABLE(DBMS_XPLAN.DISPLAY);
```

실제로 어떤 줄이 나오는지는 이 책에서 확인하지 못했으므로 싣지 않습니다. 06장에서 본 것처럼 **전체를 훑는지(SCAN), 인덱스로 찾아가는지**를 계획에서 읽는 것이 첫걸음입니다. 오라클 계획의 표기는 SQLite와 다릅니다.

## 3. 통계(DBMS_STATS)

문서(DBMS_STATS)는 이 패키지로 "데이터베이스 객체에 대해 수집된 **옵티마이저 통계를 보거나 수정**할 수 있다"고, 성능을 높이려고 **옵티마이저 통계를 수집**한다고 설명합니다. 옵티마이저 통계의 정의 문장은 이 책이 읽은 구간에서는 찾지 못했습니다(❓). 06-5에서 인용한 오라클 튜닝 가이드는 "통계에 따라 옵티마이저가 **추정 비용이 가장 낮은 방식**을 고른다"고 설명합니다.

## 4. 힌트·인덱스

오라클에는 옵티마이저에게 방식을 알려 주는 **힌트**가 있다고 알려져 있지만, 이 책은 **원문으로 확인하지 못했으므로**(❓) 다루지 않습니다. 인덱스의 원리는 06-2와 같습니다.

[[TIP("🧪 운영 DB에서는")]]
`EXPLAIN PLAN`은 계획 표에 행을 쓰고, 통계 변경은 **다른 쿼리의 계획에도 영향을 줄 수 있습니다.** 운영 DB에서 임의로 실행하지 말고 DBA와 상의하세요.
[[/TIP]]

## 👣 따라 하기

1. 연습용 오라클에서 `EXPLAIN PLAN FOR` + `DBMS_XPLAN.DISPLAY`를 실행해 봅니다.
2. 출력에서 **전체 접근인지, 인덱스 접근인지** 표기를 찾아 적습니다.
3. 06-9의 체크리스트를 같은 쿼리에 적용해 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `PLAN_TABLE`이 없다는 오류 | 환경에서 계획 표 준비 방법을 DBA에게 확인합니다 |
| 계획 표기가 낯섦 | 오라클 SQL 튜닝 가이드의 계획 설명을 봅니다 |

## ➡️ 다음 단계로

오라클·SQLite를 한눈에 비교하는 [07-6](07-6-vs.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 📖 공식 문서 | Oracle Database, SQL Language Reference, EXPLAIN PLAN | https://docs.oracle.com/en/database/oracle/oracle-database/23/sqlrf/EXPLAIN-PLAN.html | 2026-12-23 확인. 릴리스 이름은 페이지에서 확인하지 못했고 URL 경로의 `23`만 확인함(링크는 26 경로를 가리킴). 오라클은 직접 실행하지 못함 |
| 📖 공식 문서 | Oracle Database, Supplied PL/SQL Packages, DBMS_XPLAN / DBMS_STATS | https://docs.oracle.com/en/database/oracle/oracle-database/23/arpls/DBMS_XPLAN.html , https://docs.oracle.com/en/database/oracle/oracle-database/23/arpls/DBMS_STATS.html | 2026-12-23 확인. 두 페이지 모두 앞부분만 원문으로 확인. 릴리스 이름은 페이지에서 확인하지 못했고 URL 경로의 `23`만 확인함(링크는 26 경로를 가리킴). 오라클은 직접 실행하지 못함 |
| 📖 공식 문서 | Oracle Database, SQL Tuning Guide, Joins | https://docs.oracle.com/en/database/oracle/oracle-database/23/tgsql/joins.html | 2026-12-23 확인. 06-5에서 인용. 릴리스 이름은 페이지에서 확인하지 못했고 URL 경로의 `23`만 확인함(링크는 26 경로를 가리킴). 오라클은 직접 실행하지 못함 |
| 직접 실행 | `code/07-sqlite-compare.sql`, `code/oracle_examples.sql`(실행 못함) | 이 책 저장소 | SQLite 3.55.0 만 실행 |
| 저자 구성 | 그림·설명 | 이 책 | |

## 관련 페이지

- 06-7. 실행 계획 읽기 첫걸음
- 06-9. 성능 체크리스트
- 07-4. ROWNUM과 상위 N건
