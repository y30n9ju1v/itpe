---
title: "Open RAN (개방형 무선 접속망)"
date: 2026-12-13T22:25:00+09:00
tags: ["네트워크", "OpenRAN", "O-RAN", "RIC", "RU-DU-CU", "5G", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: []
source_status: "표준·기본서 보강"
priority: "A"
verified_at: "2026-12-13"
---

# Open RAN (개방형 무선 접속망) 서브노트

> **두음 머리에 박기 🧠**
> - **개·분·가·지** (Open RAN 4대 핵심: **개**방형 인터페이스, 기능 **분**리 RU-DU-CU, **가**상화 vRAN, AI **지**능화 RIC)
> - **알·디·씨·릭** (4대 구성요소: **R**U(무선), **D**U(분산), **C**U(중앙), **RIC**(지능형 제어기))

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **Open RAN (개방형 무선 접속망)** |
| **정의** | 특정 벤더에 종속된 폐쇄형 기지국(RAN)을 하드웨어와 소프트웨어로 분리한 차세대 무선 접속망이다. 개방형 표준 인터페이스와 AI 기반 지능형 제어기(RIC)를 도입해 다수 벤더 간 상호운용성을 확보한다. |
| **키워드** | Open RAN, O-RAN Alliance, O-RU/O-DU/O-CU, RIC(Near-RT/Non-RT), 벤더 종속 해소, xApp/rApp |
| **개념도** | `[SMO (Non-RT RIC/rApp)]` ──(O1)──▶ `[O-RU / O-DU / O-CU / Near-RT RIC]`<br>`[Non-RT RIC]` ──(A1)──▶ `[Near-RT RIC (xApp)]` ◀──(E2)──▶ `[O-DU / O-CU]`<br>`[O-RU (무선)]` ──(Open Fronthaul 7.2x)──▶ `[O-DU (실시간 처리)]` ──(F1)──▶ `[O-CU (상위 계층)]` |
| **구성요소** | 1. **기능 분리(Disaggregation)**: 기지국을 O-RU(안테나/RF), O-DU(하위 L1/L2), O-CU(상위 L2/L3)로 분리<br>2. **개방형 인터페이스**: Open Fronthaul(7.2x split), E2, O1, A1 표준화로 이기종 벤더 장비 상호연동<br>3. **RIC (RAN Intelligent Controller)**: Non-RT RIC(rApp, >1초)와 Near-RT RIC(xApp, 10ms~1초)로 AI 자동 최적화<br>4. **소프트웨어 가상화**: 전용 HW 대신 범용 서버(COTS) 기반 클라우드 네이티브 vRAN 구현 |
| **비교** | **전통 RAN (폐쇄형)**<br>- 구조/벤더: HW·SW 일체형 / 단일 벤더 Lock-in, 높은 구축비<br><br>**Open RAN (개방형)**<br>- 구조/벤더: HW·SW 분리 + 표준 인터페이스 / 멀티벤더 경쟁, AI 자동화·유연성 극대화 |
| **차별화** | 1. **[표준·공식 권고] 보안·성능 과제**: 개방형 인터페이스(E2/O1/A1/Open Fronthaul) 증가로 공격표면 확대 → O-RAN 보안 권고에 따른 제로트러스트 인증·암호화 및 실시간 프론트홀 지연 보장 필수<br>2. **[답안 제언] 6G AI-Native 기반**: RIC + xApp/rApp 구조가 향후 6G 자율 네트워크 제어의 핵심 인프라로 진화 |
