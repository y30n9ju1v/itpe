---
title: "OT/ICS 보안 — 파듀(Purdue) 모델과 ISA/IEC 62443"
date: 2026-07-12T15:25:55+09:00
tags: ["정보보안", "파듀모델", "ISA-IEC62443", "OT보안", "ICS보안", "SCADA", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: ["security/topic24-4", "security/topic24-5"]
source_status: "핵토 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] OT/ICS 보안 — 파듀(Purdue) 모델과 ISA/IEC 62443 서브노트

> **두음 머리에 박기 🧠**
> - **기·사·운·감·기·물** (파듀 L5~L0: **기**업망·**사**업계획·**운**영제어·**감**시제어·**기**본제어·**물**리공정)
> - **일·정·시·컴 / 비·의·정·국** (62443: 1**일**반·2**정**책·3**시**스템·4**컴**포넌트 / SL1~4: **비**의도·**의**도·**정**교·**국**가APT)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **OT/ICS 보안 — 파듀(Purdue) 모델과 ISA/IEC 62443** |
| **정의** | 산업제어시스템(ICS) 네트워크를 6계층으로 분리해 IT-OT 경계를 정의하는 파듀 모델과, 산업자동화 보안을 정책·시스템·컴포넌트로 체계화한 ISA/IEC 62443 결합 아키텍처이다. |
| **키워드** | Purdue Model(L0~L5), ISA/IEC 62443, Zone/Conduit, Security Level(SL1~4), 데이터 다이오드, SCADA/PLC |
| **개념도** | `L5 기업망(IT) ↔ [DMZ/Conduit] ↔ L4 사업계획(ERP)·L3 운영제어(MES/히스토리안)`<br>`↔ [방화벽·데이터다이오드] ↔ L2 감시(SCADA/HMI) · L1 기본(PLC/RTU) · L0 물리(센서·SIS, SL3~4)` |
| **구성요소** | 1. **파듀 6계층**: L5(기업망)·L4(ERP)·L3(MES·히스토리안)·L2(SCADA·HMI)·L1(PLC·RTU)·L0(센서·액추에이터)<br>2. **ISA/IEC 62443 4시리즈**: 1.x(일반)·2.x(정책·절차, Asset Owner)·3.x(시스템, Zone/Conduit·위험평가)·4.x(컴포넌트·SDL)<br>3. **Zone & Conduit**: 동일 보안요건 자산그룹(Zone)과 Zone 간 통제 채널(Conduit: 방화벽·단방향 게이트웨이)<br>4. **보안레벨(SL1~4)**: Zone별 목표 SL 설정(비의도적 위반 ~ 국가 수준 APT 방어) |
| **비교** | **IT 보안**<br>- 기밀성 우선, 신속 패치·재기동 허용, EDR·백신 직접 적용<br><br>**OT/ICS 보안**<br>- 가용성·안전 최우선, 15~30년 레거시 패치불가 → 가상패치·OT전용 가시성(Claroty/Dragos) |
| **차별화** | 1. **[실무 패턴] 데이터 다이오드 + 가상패치**: L3-L4 단방향 전송으로 OT 노출 차단, 무중단 공정에 네트워크 IPS 가상패치 적용<br>2. **[표준 권고] 62443-2-4 벤더 통제 + SIS 에어갭**: 공급망 벤더 보안요건 계약 명시 및 SL4 안전계장(SIS) 물리 격리 |
