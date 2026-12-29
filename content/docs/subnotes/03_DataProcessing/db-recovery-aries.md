---
title: "DB 회복 기법 및 ARIES"
date: 2026-07-11T11:16:54+09:00
tags: ["자료처리", "데이터베이스", "회복기법", "ARIES", "REDO", "UNDO", "WAL", "서브노트"]
draft: false
past_exam_refs: ["PECS 135회 (db-transaction-recovery)"]
core_topic_refs: ["db/topic13-1", "db/topic13-2"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] DB 회복 기법 및 ARIES 서브노트

> **두음 머리에 박기 🧠**
> - **분·리·언** (ARIES 3단계: **분**석 Analysis → **리**도 Redo → **언**도 Undo)
> - **스·노** (버퍼 정책: **S**teal(커밋 전 디스크 쓰기→Undo 필요) / **No**-Force(커밋 시 미강제→Redo 필요))

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **DB 회복 기법(Recovery) 및 ARIES 알고리즘** |
| **정의** | 트랜잭션 장애 시 WAL(Write-Ahead Logging) 원칙과 비휘발성 로그를 활용해 장애 이전의 일관된 상태(ACID 지속성)로 복구하는 기술과 표준 알고리즘(ARIES)이다. |
| **키워드** | WAL, Steal/No-Force, ARIES(분·리·언), Dirty Page Table, LSN, CLR(보상 로그) |
| **개념도** | `[WAL: 로그 선기록 → 버퍼 플러시] ──(Crash)──▶ [ARIES 3단계]`<br>`1.Analysis(활성TX·Dirty페이지 식별) → 2.Redo(RecLSN부터 정방향 재실행) → 3.Undo(미완료TX 역방향 취소·CLR)` |
| **구성요소** | 1. **WAL & LSN**: 데이터 디스크 쓰기 전 로그 선기록 원칙 / 로그 순차 고유번호(LSN)<br>2. **Dirty Page Table**: 미플러시 수정 페이지와 최초 수정 LSN(RecLSN) 추적<br>3. **ARIES 3단계**: Analysis(Undo/Redo 대상 파악)→Redo(Repeating History)→Undo(역방향 롤백)<br>4. **CLR(Compensating Log)**: Undo 수행 기록 보상 로그, 복구 중 재크래시 시 중복 롤백 방지 |
| **비교** | **즉시 갱신 (Immediate / Steal)**<br>- 커밋 전 수시 디스크 반영 → 장애 시 **REDO + UNDO** 모두 필요(ARIES 기본)<br><br>**지연 갱신 (Deferred / No-Steal)**<br>- 커밋 완료 후 디스크 반영 → **UNDO 불필요, REDO만** 수행(버퍼 제약·성능 한계) |
| **차별화** | 1. **[실무 패턴] Fuzzy Checkpoint**: 체크포인트 시 활성 TX·Dirty Page 테이블만 기록하고 즉시 플러시 대기 생략 → Stop-the-world 지연 차단<br>2. **[인프라 최적화] WAL 디스크 물리 분리**: 데이터 파일과 WAL 로그를 별도 고속 스토리지(NVMe)에 분리해 쓰기 I/O 경합 제거 및 RTO 단축 |
