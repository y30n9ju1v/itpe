---
title: "DB 무결성 제약조건 및 참조 무결성"
date: 2026-07-11T11:37:51+09:00
tags: ["자료처리", "데이터모델링", "무결성", "참조무결성", "외래키", "서브노트"]
draft: false
past_exam_refs: ["PECS 134회 (db-integrity-constraints)", "PEIM 135회·PEIM 138회 (referential-integrity)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] DB 무결성 제약조건 및 참조 무결성 서브노트

> **두음 머리에 박기 🧠**
> - **도·개·참·키·컬·사** (무결성 제약 6종: **도**메인, **개**체, **참**조, **키**, **컬**럼, **사**용자 정의)
> - **R·C·S·S** (참조 무결성 위반 시 처리 옵션: **R**ESTRICT, **C**ASCADE, **S**ET NULL, **S**ET DEFAULT)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **데이터베이스 무결성 제약조건(Integrity Constraints) 및 참조 무결성(Referential Integrity)** |
| **정의** | 데이터베이스의 정확성·일관성·유효성을 DBMS 수준에서 강제 보장하는 규칙의 총칭이다. 그중 참조 무결성은 외래키(FK)가 부모 기본키(PK)에 존재하거나 NULL이 되도록 제약해 고아 레코드를 방지한다. |
| **키워드** | 도메인 무결성, 개체 무결성, 참조 무결성, RESTRICT/CASCADE/SET NULL/SET DEFAULT, 식별/비식별 관계 |
| **개념도** | `[DML 연산(INSERT/UPDATE/DELETE)] → [DBMS 제약조건 자동 검사] → {위반 시 Reject 또는 보상 동작}`<br>`[부모 삭제 시 자식 FK 처리] RESTRICT(거부) / CASCADE(연쇄삭제) / SET NULL / SET DEFAULT` |
| **구성요소** | 1. **도메인·개체 무결성**: 컬럼 타입·범위·형식 충족(도메인) / PK는 NOT NULL+UNIQUE(개체)<br>2. **참조 무결성**: FK는 부모 PK 값 존재 또는 NULL(고아 레코드 방지, R·C·S·S 옵션)<br>3. **키·컬럼 무결성**: 유일 키 존재 보장, NOT NULL·UNIQUE·CHECK 제약<br>4. **사용자 정의 무결성**: TRIGGER·CHECK·ASSERTION 기반 업무 규칙 강제 |
| **비교** | **식별 관계 (Identifying)**<br>- 자식 PK에 부모 FK 포함 → 부모 없이 자식 존재 불가(강한 결합)<br><br>**비식별 관계 (Non-identifying)**<br>- 자식 일반 속성으로 FK 보유 → NULL 허용 가능(약한 결합) |
| **차별화** | 1. **[실무 패턴] 지연검사·순환참조 대응**: 대량 배치 DML 성능 저하 시 Deferrable(지연검사)로 커밋 시점 유예, 순환 FK는 NULL 허용 후 2단계 UPDATE<br>2. **[분산 확장] MSA 참조무결성 완화**: 분산 DB 원격 조인 비용이 크므로 비정규화·이벤트 기반 결과적 일관성(Eventual Consistency)으로 대체 |
