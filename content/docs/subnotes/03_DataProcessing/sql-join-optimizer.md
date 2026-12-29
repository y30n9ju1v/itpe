---
title: "관계대수, SQL JOIN, 옵티마이저"
date: 2026-07-12T15:22:16+09:00
tags: ["데이터처리", "관계대수", "JOIN", "옵티마이저", "쿼리최적화", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: ["db/topic10-1", "db/topic10-2", "db/topic10-3", "db/topic17-1"]
source_status: "핵토 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 관계대수, SQL JOIN, 옵티마이저 서브노트

> **두음 머리에 박기 🧠**
> - **셀·프·조·디 / NL·SM·해** (순수관계연산: **셀**렉션 σ·**프**로젝션 π·**조**인 ⋈·**디**비전 ÷ / 물리조인: **NL**·**SM**·**해**시)
> - **변·비·플** (옵티마이저 3단계: 쿼리 **변**환 → **비**용 추정 → **플**랜 선택)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **관계대수, SQL JOIN, 옵티마이저(RBO/CBO)** |
| **정의** | 릴레이션 연산을 정의하는 절차적 언어 관계대수와 SQL 논리·물리 JOIN 알고리즘, 그리고 선언형 SQL을 최소 비용 실행계획으로 변환하는 옵티마이저 체계이다. |
| **키워드** | 순수관계연산(σ/π/⋈/÷), NL/Sort-Merge/Hash Join, RBO/CBO, 카디널리티 추정, 힌트(Hint) |
| **개념도** | `[관계대수(σ·π·⋈·÷)] → [SQL 파싱] → [옵티마이저(변환→비용추정→플랜선택)]`<br>`→ {소량+인덱스: NL Join} / {대용량 등가: Hash Join} / {비등가·정렬: Sort Merge Join}` |
| **구성요소** | 1. **관계대수**: 순수관계연산(σ·π·⋈·÷) + 일반집합연산(∪·∩·-·×)<br>2. **논리 JOIN**: Inner·Left/Right/Full Outer·Cross·Self·Equi/Non-Equi<br>3. **물리 조인(NL·SM·해)**: NL(소량 Driving+인덱스·Random I/O) / Sort-Merge(정렬 후 병합·비등가 유리) / Hash(소량 Build 해시맵+Probe·등가 대용량 OLAP)<br>4. **옵티마이저(변·비·플)**: 쿼리변환(뷰머징·서브쿼리해제)→비용추정(통계·NDV·히스토그램)→최소비용 플랜 선택 |
| **비교** | **RBO vs CBO**<br>- RBO: 고정 규칙(1~15순위), 통계 불필요, 현대 DBMS 폐기(Oracle 10g 공식 폐기) / CBO: 통계정보 기반 비용 계산(현대 DBMS 기본)<br><br>**NL vs Sort-Merge vs Hash Join**<br>- NL(OLTP·소량·인덱스 필수) / SM(비등가·Sequential I/O) / Hash(등가 전용·OLAP·작업메모리 PGA/`work_mem` 수용 중요) |
| **차별화** | 1. **[실무 패턴] 통계·Driving 최적화**: 대량 변경 후 히스토그램·NDV 갱신으로 카디널리티 오판 방지, NL 시 소량 테이블 Driving 및 불필요한 Outer Join 지양<br>2. **[확장 제언] 분산 엔진 연계**: Spark SQL·Trino도 Predicate Pushdown·조인 재정렬 등 동일 관계대수 최적화 적용 |
