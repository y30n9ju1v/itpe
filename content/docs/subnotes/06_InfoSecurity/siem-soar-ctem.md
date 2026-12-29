---
title: "SIEM/SOAR 보안운영과 CTEM 지속적 위협노출관리"
date: 2026-07-11T11:38:05+09:00
tags: ["보안", "SIEM", "SOAR", "CTEM", "보안운영", "SOC", "서브노트"]
draft: false
past_exam_refs: ["PEIM 135회 (siem-soar)", "PEIM 139회 (ctem)"]
core_topic_refs: ["security/topic24-3"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] SIEM/SOAR 보안운영과 CTEM 지속적 위협노출관리 서브노트

> **두음 머리에 박기 🧠**
> - **탐·대 / O·A·R** (SIEM=**탐**지, SOAR=**대**응 / SOAR 3요소: **O**rchestration·**A**utomation·**R**esponse)
> - **범·발·우·검·동** (CTEM 5단계: **범**위설정→**발**견→**우**선순위화→**검**증→**동**원)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **SIEM·SOAR 보안운영과 CTEM(지속적 위협노출관리)** |
| **정의** | 로그 상관분석 탐지(SIEM)와 플레이북 자동대응(SOAR)의 통합 SOC 체계, 그리고 공격 표면을 상시 평가·검증하는 CTEM(범·발·우·검·동) 프레임워크이다. |
| **키워드** | SIM+SEM, Correlation, Playbook, MTTR, CTEM(Gartner 2022), ASM/BAS |
| **개념도** | `[ CTEM: 범위→발견(ASM)→우선순위→검증(BAS)→동원 ] ──고위험 자산/취약점──┐`<br>`로그수집 → [ SIEM(정규화·상관분석·탐지) ] → [ SOAR(Playbook 자동차단·격리) ] ←┘` |
| **구성요소** | 1. **SIEM**: 로그 수집→정규화→상관분석(Correlation)→경보, ML/Rule 이상탐지·컴플라이언스 보고(ISMS-P·PCI-DSS)<br>2. **SOAR 3요소**: Orchestration(SIEM·방화벽·EDR 연계)·Automation(자동 차단·격리)·Response(Playbook 표준대응)<br>3. **CTEM 5단계**: 범위설정(Scoping)→발견(Discovery)→우선순위화(Prioritization)→검증(Validation)→동원(Mobilization)<br>4. **연계 기술**: ASM(외부 공격표면 상시탐색) + BAS(공격 시뮬레이션 실검증) |
| **비교** | **기존 취약점관리 (VM)**<br>- 분기·연간 주기 스캔, CVSS 점수 중심 우선순위, 악용 실검증 부재<br><br>**CTEM (지속적 위협노출관리)**<br>- 상시(Continuous) 평가, 악용가능성+비즈니스영향 기준, BAS·레드팀 실검증 후 조치 |
| **차별화** | 1. **[실무 패턴] CTEM↔SIEM/SOAR 연동**: 발견 자산(Shadow IT 포함)을 SIEM에 즉시 반영, 검증된 고위험 취약점은 SOAR 자동 가상패칭으로 MTTR 단축<br>2. **[답안 제언] BAS Closed-loop 튜닝**: CTEM 검증단계 공격 시뮬레이션 결과를 SIEM 상관분석 룰에 지속 피드백 |
