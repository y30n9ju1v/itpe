---
title: "재해복구 전략과 고가용성 목표지표 (DR Strategy, RTO/RPO, Five Nines)"
date: 2026-09-07T23:11:52+09:00
tags: ["컴퓨터시스템", "인프라아키텍처", "재해복구", "RTO", "RPO", "FiveNines", "가용성", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (five-nines-availability)", "PEIM 140회 (rto-rpo)", "PEIM 140회 (dr-strategy-active-passive-pilot-light)", "PEIM 137회·PEIM 139회 (multi-region-active-active)", "PEIM 138회·PECS 135회 (fts-ha)"]
core_topic_refs: ["mgmt/topic10-1"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 재해복구 전략과 고가용성 목표지표 (DR Strategy, RTO/RPO, Five Nines) 서브노트

> **두음 머리에 박기 🧠**
> - **P·W·A / 글·분·충** (DR: **P**ilot Light·**W**arm Standby·**A**ctive-Active / 멀티리전: **글**로벌LB·**분**산DB·**충**돌해결)
> - **단·연·소·네** (위협: **단**일장애점(SPOF)·**연**쇄장애·**소**프트웨어·**네**트워크파티션)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **재해복구 전략(DR), RTO/RPO, Five Nines** |
| **정의** | **RTO/RPO** 기준 DR 전략(Pilot·Warm·Active-Active), **FTS·HA**, 연 5.26분(99.999%) **Five Nines** 고가용성 체계이다. |
| **키워드** | RTO/RPO, Pilot/Warm/Active-Active, FTS/HA, Five Nines, CRDT/LWW |
| **개념도** | `[Backup] → [Pilot Light] → [Warm Standby] → [Active-Active]` (`A=MTTF/(MTTF+MTTR)`, `99.999%=5.26m/년`) |
| **구성요소** | 1. **RTO/RPO·FTS/HA**: 복구시간·손실시점, FTS(HW 무중단) vs HA(신속 Failover)<br>2. **DR 3전략(P·W·A)**: Pilot(DB 최소) / Warm(축소 상시) / Active-Active(양방향, near-zero)<br>3. **멀티리전(글·분·충)**: 글로벌 LB(Anycast), 분산DB(Spanner/CockroachDB), LWW/CRDT<br>4. **위협(단·연·소·네)**: 계층 이중화 + Split-brain·연쇄장애를 카오스엔지니어링 검증 |
| **비교** | **Pilot / Warm Standby**: 핵심DB·축소 대기 / RTO 수분~수시간 / 비용 낮음~중<br><br>**Active-Active**: 양방향 동시 수신 / near-zero 목표 / 비용 최고 |
| **차별화** | 1. **[실무 패턴] Tier별 차등 DR**: 결제=Active-Active, 일반=Warm/Pilot로 과잉투자 방지<br>2. **[실무 패턴] 카오스 DR 훈련**: 서킷브레이커·장애주입으로 실측 RTO 검증 |
