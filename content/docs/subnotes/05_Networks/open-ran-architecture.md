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
weight: 1
---

# [A] Open RAN (개방형 무선 접속망) 서브노트

> **두음 머리에 박기 🧠**
> - **개·분·가·지** (4대 핵심: **개**방형 인터페이스, 기능 **분**리 RU-DU-CU, **가**상화 vRAN, AI **지**능화 RIC)
> - **알·디·씨·릭** (4대 요소: **R**U 무선, **D**U 분산, **C**U 중앙, **RIC** 지능형 제어기)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **Open RAN (개방형 무선 접속망)** |
| **정의** | 벤더 종속적 폐쇄형 기지국(RAN)을 HW·SW로 분리하고, 개방형 표준 인터페이스와 AI 기반 RIC를 도입해 멀티벤더 상호운용성을 확보한 차세대 무선망이다. |
| **키워드** | O-RAN Alliance, O-RU/O-DU/O-CU, Open Fronthaul(7.2x), RIC(Near-RT/Non-RT), xApp/rApp |
| **개념도** | `[SMO (Non-RT RIC/rApp)] ─(A1)→ [Near-RT RIC(xApp)] ◀─(E2)─▶ [O-DU / O-CU]`<br>`[O-RU(무선)] ─(Open FH 7.2x)→ [O-DU(실시간)] ─(F1)→ [O-CU(상위)] (SMO↔전체: O1)` |
| **구성요소** | 1. **기능 분리**: O-RU(안테나/RF), O-DU(하위 L1/L2), O-CU(상위 L2/L3)로 모듈화<br>2. **개방 인터페이스**: Open Fronthaul(7.2x split), E2, O1, A1 표준화로 이기종 장비 연동<br>3. **RIC 지능 제어**: Non-RT RIC(rApp, >1s)와 Near-RT RIC(xApp, 10ms~1s)로 AI 자동 최적화<br>4. **가상화(vRAN)**: 전용 HW 대신 범용 서버(COTS) 기반 클라우드 네이티브 구현 |
| **비교** | **전통 RAN (폐쇄형)**<br>- HW·SW 일체형, 단일 벤더 Lock-in, 높은 구축비<br><br>**Open RAN (개방형)**<br>- HW·SW 분리+표준 인터페이스, 멀티벤더 경쟁, AI 자동화·유연성 극대화 |
| **차별화** | 1. **[표준 권고] 개방 보안·프론트홀 지연**: E2/O1/A1·FH 공격표면 확대 → O-RAN 제로트러스트 인증·암호화 및 실시간 동기(PTP) 필수<br>2. **[답안 제언] 6G AI-Native 기반**: RIC+xApp/rApp 구조가 6G 자율 네트워크 제어의 핵심 인프라로 진화 |
