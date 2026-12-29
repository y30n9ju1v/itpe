---
title: "정적 SQL과 동적 SQL"
date: 2026-07-11T11:37:51+09:00
tags: ["자료처리", "DBMS", "SQL", "정적SQL", "동적SQL", "SQLInjection", "서브노트"]
draft: false
past_exam_refs: ["PEIM 134회 (static-dynamic-sql)", "PEIM 137회 (text2sql)"]
core_topic_refs: ["db/topic9-1"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 정적 SQL과 동적 SQL 서브노트

> **두음 머리에 박기 🧠**
> - **컴·런** (SQL 확정 시점: 정적 SQL은 **컴**파일 시, 동적 SQL은 **런**타임 시)
> - **PS·EI** (구현 수단: 정적은 **P**repared**S**tatement, 동적은 **E**xecute **I**mmediate)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **정적 SQL(Static SQL)과 동적 SQL(Dynamic SQL) 비교** |
| **정의** | 컴파일 시점에 SQL문이 확정되어 실행계획을 캐시·재사용하는 정적 SQL과, 런타임에 SQL 문자열을 조립·파싱해 실행하는 동적 SQL을 비교한다. 동적 SQL은 유연성이 높지만 성능과 SQL 인젝션 보안 위험이 상반된다. |
| **키워드** | PreparedStatement, EXECUTE IMMEDIATE, 실행 계획 재사용, SQL Injection, 바인딩 변수, MyBatis `<if>` |
| **개념도** | `[정적 SQL] 컴파일 시 SQL 확정 → 실행계획 캐시·재사용 (고속·안전)`<br>`[동적 SQL] 런타임 문자열 조립 → 매번 파싱·최적화 → 바인딩 변수 필수(SQL Injection 방어)` |
| **구성요소** | 1. **정적 SQL**: Embedded SQL, PreparedStatement, Stored Procedure → 실행계획 캐시·응답 일관성<br>2. **동적 SQL**: EXECUTE IMMEDIATE, sp_executesql, MyBatis `<if>` → 가변 검색조건 유연 대응<br>3. **바인딩 변수(Bind Variable)**: 값 직접 결합 대신 파라미터 바인딩(ORM/JPA 기본) → 파싱·보안 동시 해결 |
| **비교** | **정적 SQL**<br>- 실행계획 재사용(고속), SQL Injection 안전 / 구조 고정(반복 OLTP 적합)<br><br>**동적 SQL**<br>- 매번 파싱·최적화(느림), 바인딩 누락 시 SQL Injection 취약 / 가변 조건·리포트 적합 |
| **차별화** | 1. **[실무 패턴] 바인딩 변수 강제·상황별 분리**: 반복 OLTP는 정적 SQL, 가변 검색은 동적 SQL+바인딩 변수 필수(문자열 직접 결합 원천 금지)<br>2. **[최신 연계] TEXT2SQL 보안 통제**: LLM 생성 동적 SQL에도 바인딩 변수·권한 검증(RLS)을 적용해 인젝션·과도 접근 차단 |
