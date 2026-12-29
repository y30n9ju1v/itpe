---
title: "DB 동시성 제어 및 격리수준"
date: 2026-07-11T11:16:54+09:00
tags: ["자료처리", "데이터베이스", "동시성제어", "격리수준", "2PL", "MVCC", "서브노트"]
draft: false
past_exam_refs: ["PEIM 134회·PEIM 137회 (transaction-isolation-level)", "PEIM 135회 (phantom-conflict)"]
core_topic_refs: ["db/topic14-1", "db/topic14-2"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] DB 동시성 제어 및 격리수준 서브노트

> **두음 머리에 박기 🧠**
> - **갱·현·모·이** (4대 이상현상: **갱**신손실·**현**황파악(Dirty)·**모**순성(Non-Repeatable)·**이**중분석(Phantom))
> - **미·확·반·직 / A·C·I·D** (격리수준: **미**확정·**확**정·**반**복·**직**렬화 / ACID: 원자·일관·격리·지속성)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **DB 동시성 제어(Concurrency Control) 및 트랜잭션 격리수준** |
| **정의** | 다중 트랜잭션 환경에서 갱신손실·Dirty/Non-Repeatable/Phantom Read 이상현상을 방지하는 제어 기술과, 성능·정합성 트레이드오프를 조율하는 4단계 격리수준 표준이다. |
| **키워드** | 갱·현·모·이, 격리수준(미·확·반·직), 2PL(확장·축소), MVCC(Undo), Next-Key Lock |
| **개념도** | `[2PL Lock 기반] 락 획득(Growing) → 락 해제(Shrinking) (직렬성 보장, 대기 발생)`<br>`[MVCC 버전 기반] 쓰기 시 Undo 이전 버전 유지 → 읽기 Non-Blocking 처리` |
| **구성요소** | 1. **2PL & S/X Lock**: 확장·축소 단계 분리로 직렬화 보장 / 공유락(S) vs 배타락(X)<br>2. **MVCC**: Undo 로그 다중버전 유지로 읽기-쓰기 블로킹 제거<br>3. **격리수준 4단계**: RU→RC(Dirty방지)→RR(Non-Repeatable방지, InnoDB Next-Key Lock으로 Phantom 차단)→Serializable<br>4. **ACID·상태**: 원자(Undo)·일관·격리(Lock/MVCC)·지속(WAL/Redo) / Active→Committed/Aborted |
| **비교** | **비관적 동시성 제어 (Pessimistic)**<br>- 충돌 빈번 가정 → 접근 시 S/X-Lock 선점, 타 트랜잭션 대기<br><br>**낙관적 동시성 제어 (Optimistic)**<br>- 충돌 드묾 가정 → Lock 없이 수행 후 커밋 시점 버전 충돌 검증·롤백 |
| **차별화** | 1. **[실무 패턴] InnoDB Next-Key Lock·격리수준 조율**: RR의 Gap Lock으로 범위 Deadlock 빈발 시 Read Committed 하향 검토 + 충돌 낮은 재고 차감은 `@Version` 낙관적 락 적용<br>2. **[분산 확장] Redis 분산 락**: 멀티 인스턴스 환경은 Redisson Pub/Sub 기반 분산 락으로 DB 커넥션·행 잠금 경합 완화 |
