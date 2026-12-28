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

## 1. 개요 및 3페이지 목차

- **정의**: DB 동시성 제어는 병행 트랜잭션의 직렬 가능성과 무결성을 보장하는 기법(2PL·MVCC)이며, 회복은 장애 시 로그로 원자성·영속성을 복원하는 기법(ARIES).
- **핵심 논지**: `Strict 2PL·MVCC 격리수준 선정(Write Skew 방어) → WAL + Steal/No-Force → ARIES 3단계(Analysis·Redo·Undo)`로 성능·무결성을 균형화해야 함.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | ACID 4대 특성, 이상현상과 회복 필요성 | 0.4p |
| II. 동시성 제어·격리수준 | Strict 2PL, MVCC, 4대 격리수준+Write Skew | 0.8p |
| III. 버퍼 정책·ARIES | Steal/No-Force, WAL, Analysis→Redo→Undo·CLR | 0.9p |
| IV. 쟁점·개선방안 | Write Skew, 교착/Bloat, MTTR 단축·PITR | 0.7p |
| V. 결론 | 워크로드별 격리수준·예측 가능 회복 제언 | 0.2p |

## 2. 핵심 도식

```text
[Strict 2PL] Growing(획득) ─▶ 유지 ─▶ Commit/Rollback 일괄 해제(연쇄복귀 차단)
[WAL + Steal/No-Force] 로그(LSN) 선기록 │ Steal(Undo) · No-Force(Redo)
   ▼ (Crash)
[ARIES] 1.Analysis(DPT·ATT) → 2.Redo(Repeating History) → 3.Undo(역방향 롤백+CLR)
```

## 3. 핵심 전개

### 3.1 ANSI SQL 4대 격리수준 및 이상현상

| 격리수준 | Dirty | Non-Repeatable | Phantom | Write Skew(SI) |
| :--- | :---: | :---: | :---: | :---: |
| **RU** | 발생 | 발생 | 발생 | 발생 |
| **RC** *(Oracle·PG)* | 방지 | 발생 | 발생 | 발생 |
| **RR** *(InnoDB)* | 방지 | 방지 | ANSI 발생*(Next-Key 방지)* | **발생 가능** |
| **Serializable** | 방지 | 방지 | 방지 | **방지** *(SSI/Strict 2PL)* |

- **Write Skew**: Snapshot Isolation에서 서로 다른 행 수정으로 공통 불변 조건 위반 → **`FOR UPDATE`**·**Serializable(SSI)** 방어. **Strict 2PL**은 커밋까지 락 유지로 연쇄 복귀 차단.

### 3.2 버퍼 정책과 ARIES 구조

- **Steal**(미커밋 디스크 쓰기→**Undo**) + **No-Force**(커밋 시 미강제→**Redo**) + **WAL**(로그 선기록).
- **ARIES**: **LSN·PageLSN**·**DPT**(Dirty Page)·**ATT**(Active Tx)·**CLR**(Undo 중 재장애 시 중복 롤백 방지).

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **Write Skew·재고 음수** | RC/RR 조건 체크-갱신 경합 | 원자적 UPDATE(`stock>=qty`), **`FOR UPDATE`**, `@Version`·SSI |
| **교착·MVCC Bloat** | 장기 TX 락 점유 / Dead Tuple 누적 | TX 최소 범위·락 순서 통일 + **Autovacuum**/**Undo Purge** 튜닝 |
| **복구 지연·매체 장애** | 체크포인트 과다 / 디스크 손상 | **Fuzzy Checkpoint**·병렬 Redo + **WAL 기반 PITR** 정기 훈련 |

## 5. 차별화 및 결론

- **차별화**: ① Strict 2PL·4대 격리수준 외 MVCC 맹점 **Write Skew**·방어책 명시 ② **WAL+Steal/No-Force**와 **ARIES 3단계** 인과 연결 ③ **Repeating History·CLR** 원리 및 엔진 기본값(PG=RC, MySQL=RR) 정합성 검증 제언.
- **결론**: 격리수준·락 경합 통제와 WAL·ARIES·PITR 검증을 결합해 무결성과 고처리량을 동시 달성해야 한다.

## 연계 서브노트

- [DB 동시성 제어 및 격리수준]({{< relref "/docs/subnotes/03_DataProcessing/db-concurrency-control" >}})
- [DB 회복 기법 및 ARIES]({{< relref "/docs/subnotes/03_DataProcessing/db-recovery-aries" >}})
- [DB 무결성 제약조건 및 참조 무결성]({{< relref "/docs/subnotes/03_DataProcessing/db-integrity-constraints" >}})
