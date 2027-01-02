---
title: "DB 동시성 제어 및 격리수준"
date: 2026-07-11T11:16:54+09:00
tags: ["자료처리", "데이터베이스", "동시성제어", "격리수준", "2PL", "MVCC", "서브노트"]
draft: false
past_exam_refs: ["PEIM 134회·PEIM 137회 (transaction-isolation-level)", "PEIM 135회 (phantom-conflict)"]
core_topic_refs: ["db/topic14-1", "db/topic14-2"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2027-01-02"
weight: 1
---

# [A] DB 동시성 제어 및 격리수준 서브노트

> **두음 머리에 박기 🧠**
> - **갱·오·반·팬** — 갱신 손실·오염 읽기·반복 불가능 읽기·팬텀 읽기
> - **2PL·MVCC** — 2단계 잠금·다중 버전 동시성 제어

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **트랜잭션 동시성 제어와 격리수준** |
| **정의** | 동시성 제어는 여러 트랜잭션의 읽기·쓰기가 충돌할 때 데이터의 일관성을 유지하는 기법이다. 격리수준은 다른 트랜잭션의 변경을 어디까지 관찰할 수 있는지와 허용되는 이상 현상을 정한다. |
| **키워드** | 격리수준, 잠금, MVCC, 스냅숏, 직렬화 실패 |
| **개념도** | `[동시 트랜잭션] → [버전 선택·충돌 검사] → [커밋 또는 중단·재시도]` |
| **구성요소** | 1. **Read Uncommitted** — 표준상 미커밋 변경 관찰 가능<br>2. **Read Committed** — 오염 읽기 방지<br>3. **Repeatable Read** — 동일 행 재조회 변화 방지, 표준상 팬텀 허용<br>4. **Serializable** — 성공한 실행 결과가 어떤 직렬 실행과 동등 |
| **비교** | **2PL** — 잠금 획득·해제 단계 분리, 교착 가능<br>**MVCC** — 버전별 가시성 관리, 쓰기 충돌 별도 처리 |
| **차별화** | [특정 제품 구현] PostgreSQL의 Repeatable Read는 팬텀도 방지. 직렬화 실패 시 트랜잭션 전체 재시도 설계 |

**근거 자료**　[PostgreSQL 격리수준](https://www.postgresql.org/docs/18/transaction-iso.html)
