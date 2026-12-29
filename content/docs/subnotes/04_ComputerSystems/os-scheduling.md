---
title: "운영체제 스케줄링 (CPU·디스크)"
date: 2026-09-07T23:11:52+09:00
tags: ["컴퓨터시스템", "운영체제", "CPU스케줄링", "디스크스케줄링", "SJF", "HRN", "SSTF", "RM", "EDF", "실시간스케줄링", "서브노트"]
draft: false
past_exam_refs: ["PEIM 137회·PECS 135회·PECS 138회 (os-scheduling)", "PECS 140회 (hrn-scheduling)", "PECS 137회 (starvation-deadlock)"]
core_topic_refs: ["caos/topic6-2", "caos/topic6-1"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 운영체제 스케줄링 (CPU·디스크·실시간) 서브노트

> **두음 머리에 박기 🧠**
> - **F·S·H·R·M** (CPU: **F**CFS·**S**JF/SRT·**H**RN(`(대기+서비스)/서비스`)·**R**R·**M**LFQ)
> - **SSTF vs SLTF / RM vs EDF** (디스크: 탐색 vs 회전지연 / 실시간: 주기 69.3% vs 마감 100%)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **운영체제 스케줄링 (CPU·디스크·실시간 RM/EDF)** |
| **정의** | 한정된 CPU·디스크 자원을 프로세스와 I/O에 배분하는 정책으로, CPU 대기·응답 최적화, 디스크 탐색·회전지연 최소화, 실시간 마감(RM·EDF) 준수를 목표로 한다. |
| **키워드** | SJF/HRN/SRT, RR/MLFQ, SSTF/SLTF, 기아/Aging, RM/EDF, WCET |
| **개념도** | `[CPU] FCFS → SJF(비선점) → HRN(응답률) → SRT(선점) → RR/MLFQ`<br>`[디스크] SSTF(탐색 최소) → SLTF(회전지연 최소)` · `[실시간] RM(주기 고정) / EDF(마감 동적)` |
| **구성요소** | 1. **CPU**: SJF(최단·기아), HRN(`(대기+서비스)/서비스`, Aging), SRT(선점), RR·MLFQ<br>2. **디스크**: SSTF(탐색 최소 트랙, 기아), SLTF(동일 트랙 회전지연 최소 섹터)<br>3. **실시간 RM**: 주기 T↓ 정적 우선순위↑, `U ≤ n(2^(1/n)-1)` (≈69.3%), WCET 분석 용이<br>4. **실시간 EDF**: 마감 임박 동적 우선순위, $D_i=T_i$ 조건 $U=\sum(C_i/T_i)\le 1$ (100% 최적) |
| **비교** | **RM(정적)**: 주기 기반 고정 / 최대 ~69.3% / Hard RT(항공·자율주행 ECU, 예측성↑)<br><br>**EDF(동적)**: 마감 기반 동적 / 최대 100%($D_i=T_i$) / Firm·Soft RT(Linux `SCHED_DEADLINE`) |
| **차별화** | 1. **[실무 패턴] MLFQ vs Linux CFS·EEVDF**: MLFQ는 다단계 피드백 큐이며, 현대 Linux CFS·EEVDF는 **RB-tree Fair-share**로 구현<br>2. **[표준·권고] 기아 방지·RM 채택**: SJF·SSTF 기아는 Aging/HRN 보완, ISO 26262 ASIL-D는 WCET 예측성으로 RM 선호 |
