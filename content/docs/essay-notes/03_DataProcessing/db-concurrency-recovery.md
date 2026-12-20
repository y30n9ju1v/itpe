---
title: "DB 동시성 제어와 회복"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "동시성제어", "2PL", "격리수준", "ARIES"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/03_DataProcessing/db-concurrency-control", "/docs/subnotes/03_DataProcessing/db-recovery-aries", "/docs/subnotes/03_DataProcessing/db-integrity-constraints"]
---

# DB 동시성 제어와 회복

> **출제 포인트**: ACID 트랜잭션 보장을 위한 동시성 제어(2PL·Strict 2PL·MVCC), ANSI SQL 4대 격리수준과 이상현상(Write Skew 포함), 그리고 Steal/No-Force 기반 ARIES 3단계 회복 알고리즘을 통합 설명하라.

## 1. 답안 개요

**정의**: DB 동시성 제어는 다중 트랜잭션의 병행 실행 시 직렬 가능성(Serializability)과 무결성을 보장하는 메커니즘(Locking·MVCC·Timestamp)이며, 회복(Recovery)은 시스템·매체 장애 발생 후 로그 기반으로 원자성(Atomicity)과 영속성(Durability)을 복원하는 기법(ARIES)이다.

**핵심 논지**: 높은 처리량과 엄격한 정합성은 본질적으로 트레이드오프 관계이므로 `2PL/Strict 2PL + MVCC 기반 격리수준 적정 선정(Write Skew·Phantom 방어) → WAL·Steal/No-Force 정책 → ARIES 3단계 회복(Analysis·Redo·Undo)`을 맞물려 성능과 무결성을 균형화해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | ACID 4대 특성, 병행 실행 이상현상과 회복 필요성 | 0.4p |
| II. 동시성 제어 및 4대 격리수준 | 2PL vs Strict 2PL, MVCC, ANSI 4대 격리수준 + Write Skew | 0.8p |
| III. 버퍼 정책 및 ARIES 3단계 회복 | Steal/No-Force, WAL 원칙, ARIES Analysis→Redo→Undo·CLR | 0.9p |
| IV. 쟁점·개선방안 | Lock 경합/교착상태, MVCC Bloat(Vacuum), 복구시간 단축 및 KPI | 0.7p |
| V. 결론 | 워크로드별 격리수준 최적화와 예측 가능한 장애 회복 제언 | 0.2p |

## 3. 핵심 도식

```text
[동시성 제어: Strict 2PL]               [버퍼 정책: Steal / No-Force + WAL]
 락 수 ▲                                  • Steal   : 미커밋 페이지 디스크 기록 허용 → Undo 필요
       │   Growing    ┌─────┐             • No-Force: 커밋 시 데이터 즉시 쓰기 생략 → Redo 필요
       │   (획득만)   │유지 │             • WAL     : 데이터 쓰기 전 로그(LSN) 먼저 디스크 기록
       │  ╱           │     │
       └─╱────────────┴─────┴───▶ 시간  [ARIES 3단계 회복 알고리즘]
                      ▲ Commit/Rollback   1. Analysis (체크포인트→로그 끝)
                        (전체 락 일괄해제)   Dirty Page Table(DPT)·Active Tx Table(ATT) 복원
                                          2. Redo (Repeating History: 가장 작은 recLSN부터)
                                             커밋/미커밋 불문 모든 변경 재실행(LSN 비교)
                                          3. Undo (역방향 순회: 미커밋 Tx 롤백)
                                             CLR(보상로그레코드) 기록 → 회복 중 재장애 방어
```

## 4. 상세 전개

### 4.1 ANSI SQL 4대 격리수준 및 이상현상 비교

| 격리수준 | Dirty Read | Non-Repeatable Read | Phantom Read | Write Skew (Snapshot Isolation) |
| :--- | :---: | :---: | :---: | :---: |
| **Read Uncommitted** | 발생 | 발생 | 발생 | 발생 |
| **Read Committed** *(Oracle·PG 기본)* | 방지 | 발생 | 발생 | 발생 |
| **Repeatable Read** *(MySQL InnoDB 기본)* | 방지 | 방지 | ANSI: 발생 *(InnoDB Next-Key Lock으로 방지)* | **발생 가능** |
| **Serializable** | 방지 | 방지 | 방지 | **방지** *(SSI/Strict 2PL)* |

- **Write Skew (쓰기 스큐)**: Snapshot Isolation 하에서 두 트랜잭션이 서로 다른 행을 수정하지만 **공통 읽기 전제(불변 조건)** 를 동시 깨뜨리는 이상현상(예: 최소 1명 당직 유지 규칙에서 2명 모두 각자 행을 오프로 변경) → 방어: **`SELECT ... FOR UPDATE`(비관적 락)** 또는 **Serializable(SSI)**.
- **2PL vs Strict 2PL**: 일반 2PL(확장·축소 단계 분리)은 직렬 가능성을 보장하나 연쇄 복귀(Cascading Rollback) 발생 가능 → **Strict 2PL**(모든 Exclusive/Shared Lock을 커밋·철회 시까지 유지)로 연쇄 복귀와 오손 읽기 원천 차단.

### 4.2 버퍼 관리 정책과 ARIES 회복 핵심 요소

| 정책 조합 | 설명 | 회복 요구 |
| :--- | :--- | :--- |
| **Steal / No-Steal** | 미커밋 페이지 디스크 반영 허용 여부 | Steal 채택 시 **Undo 필수** |
| **Force / No-Force** | 커밋 시 수정 페이지 즉시 디스크 강제 반영 여부 | No-Force 채택 시 **Redo 필수** |

- **ARIES 핵심 구조**: **LSN**(Log Sequence Number: 로그 일련번호), **PageLSN**(페이지 최신 반영 로그), **DPT**(Dirty Page Table), **ATT**(Active Transaction Table), **CLR**(Compensation Log Record: Undo 도중 재장애 시 동일 Undo 반복 방지).

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **Write Skew·이중 결제/재고 음수 사고** | 기본 격리수준(RC/RR)에서 조건 체크-갱신 경합 | 원자적 조건 UPDATE(`stock >= qty`), **`FOR UPDATE`**, 낙관적 락(Version) 또는 Serializable 적용 |
| **장기 트랜잭션으로 교착상태·Lock 대기 폭주** | 사용자 응답·외부 API 호출을 트랜잭션 내부에 포함 | 트랜잭션 **최소 범위 유지**, 일관된 락 획득 순서, Lock Timeout 및 Deadlock 탐지 모니터링 |
| **MVCC 버전 폭증(Bloat)·성능 저하** | 잦은 UPDATE/DELETE로 Dead Tuple 누적 | PostgreSQL **Autovacuum 튜닝** / MySQL **Undo Log Purge** 감시, 장기 읽기 쿼리 격리 |
| **장애 후 회복(MTTR) 지연** | 체크포인트 간격 과다·로그 폭증 | 주기적 **Fuzzy Checkpoint** 튜닝, 병렬 Redo, 고가용성 복제본(HA Standby) 자동 승격 |
| **데이터 파일 손상(매체 장애)** | 디스크 장애·랜섬웨어·실수 DROP | 정기 풀/증분 백업 + **WAL/Archive Log 기반 PITR(시점 복구)** 정기 복원 훈련 |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: **2PL vs Strict 2PL(연쇄 복귀 방지)**, **ANSI SQL 4대 격리수준** 뿐 아니라 현대 MVCC DBMS의 핵심 맹점인 **Write Skew(Snapshot Isolation 이상현상)** 와 해결책(FOR UPDATE·SSI)을 정확히 구분한다.
- **일반적 실무 패턴**: **WAL(Write-Ahead Logging) + Steal/No-Force** 가 왜 성능(랜덤 I/O 최소화)을 극대화하면서 **ARIES 3단계(Analysis·Redo·Undo)** 를 필연적으로 요구하는지 인과관계로 설명한다.
- **답안 제언**: ARIES의 **Repeating History**(미커밋 트랜잭션까지 Redo 후 Undo)와 **CLR(Undo 중 재장애 방지)** 원리를 명확히 서술하고, DB 엔진 기본값(PG=RC, MySQL=RR)에 따른 애플리케이션 정합성 테스트를 제언한다.

## 7. 결론

동시성 제어와 회복은 DBMS 신뢰성의 양대 기둥이다. Strict 2PL·MVCC와 격리수준의 특성을 정확히 이해해 Write Skew와 락 경합을 함께 통제하고, WAL·Steal/No-Force 기반의 ARIES 회복 메커니즘과 정기 PITR 검증을 결합해야 무결성과 고처리량을 동시에 달성할 수 있다.

## 연계 서브노트

- [DB 동시성 제어 및 격리수준]({{< relref "/docs/subnotes/03_DataProcessing/db-concurrency-control" >}})
- [DB 회복 기법 및 ARIES]({{< relref "/docs/subnotes/03_DataProcessing/db-recovery-aries" >}})
- [DB 무결성 제약조건 및 참조 무결성]({{< relref "/docs/subnotes/03_DataProcessing/db-integrity-constraints" >}})
