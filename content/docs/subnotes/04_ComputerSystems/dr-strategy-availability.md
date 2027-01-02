---
title: "재해복구 전략과 고가용성 목표지표 (DR Strategy, RTO/RPO, Five Nines)"
date: 2026-09-07T23:11:52+09:00
tags: ["컴퓨터시스템", "인프라아키텍처", "재해복구", "RTO", "RPO", "FiveNines", "가용성", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (five-nines-availability)", "PEIM 140회 (rto-rpo)", "PEIM 140회 (dr-strategy-active-passive-pilot-light)", "PEIM 137회·PEIM 139회 (multi-region-active-active)", "PEIM 138회·PECS 135회 (fts-ha)"]
core_topic_refs: ["mgmt/topic10-1"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2027-01-02"
weight: 1
---

# [A] 재해복구 전략과 고가용성 목표지표 (DR Strategy, RTO/RPO, Five Nines) 서브노트

> **두음 머리에 박기 🧠**
> - **RTO·RPO** — 복구까지의 목표 시간·복원할 데이터의 목표 시점
> - **P·W·A** — Pilot Light·Warm Standby·Active-Active

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **재해복구 전략(DR)과 고가용성(HA)** |
| **정의** | 재해복구는 업무 영향 분석에서 정한 시간 안에 서비스를 복구하고 허용된 데이터 손실 범위를 지키기 위한 체계다. 고가용성은 장애 시에도 서비스를 계속 제공할 수 있도록 구성하는 설계 목표다. |
| **키워드** | BIA, RTO, RPO, 장애 전환, Five Nines |
| **개념도** | `[업무별 손실 허용치] → [복제·대기 자원 결정] → [전환·복귀·정합성 검증]` |
| **구성요소** | 1. **Pilot Light** — 핵심 자원 상시 유지, 재해 시 확장<br>2. **Warm Standby** — 축소 운영 환경 대기<br>3. **Active-Active** — 복수 환경 동시 서비스, 충돌 조정 필요 |
| **비교** | **RTO** — 장애부터 서비스 복구까지의 목표<br>**RPO** — 장애 직전 어느 시점까지 데이터를 복원할지 정한 목표 |
| **차별화** | [답안 제언] 365일 시간 가용성 99.999%의 중단 예산은 525,600분 × 0.00001 = 5.256분. 개별 재해의 복구 목표와 분리 |
