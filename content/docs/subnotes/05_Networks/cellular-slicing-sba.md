---
title: "5G/6G 이동통신 아키텍처"
date: 2026-07-11T11:26:36+09:00
tags: ["네트워크", "이동통신", "5G", "6G", "SBA", "네트워크슬라이싱", "UPF", "MEC", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (5g-network-slicing)", "PEIM 135회·PEIM 138회 (ai-native-network-6g)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 5G/6G 이동통신 아키텍처 서브노트

> **두음 머리에 박기 🧠**
> - **광·저·다 / A·S·U·N** (5G 3대 요건: 초**광**대역 eMBB·초**저**지연 URLLC·**다**연결 mMTC / SBA 핵심 NF: **A**MF·**S**MF·**U**PF·**N**RF)
> - **티·헤·삼** (6G 물리 규격: **T**bps 속도, **THz**(300GHz~3THz) 대역, **3**차원 위성 입체망)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **5G/6G 이동통신 SBA 코어망 및 네트워크 슬라이싱** |
| **정의** | 코어망 제어평면을 마이크로서비스화해 HTTP/2 REST API로 연동하는 **SBA**와, 단일 물리망을 SDN/NFV로 가상 분할해 광·저·다 SLA를 보장하는 **네트워크 슬라이싱**이다. |
| **키워드** | eMBB/URLLC/mMTC, SBA(AMF/SMF/UPF/NRF), Network Slicing, CUPS, THz/LEO |
| **개념도** | `[단말] → [RAN] → [물리망(SDN/NFV)]`<br>`├─ URLLC 슬라이스 → [분산 UPF] → [MEC(초저지연)]`<br>`└─ eMBB/mMTC 슬라이스 → [중앙 UPF] → [CDN / IoT 서버]` |
| **구성요소** | 1. **SBA(Service-Based Architecture)**: 모놀리식 코어 탈피, 제어평면을 독립 NF 단위 모듈화·REST 연동<br>2. **AMF / SMF**: AMF(단말 인증·접속·이동성 관리) / SMF(IP 할당·세션 제어·과금·UPF 라우팅 제어)<br>3. **UPF / NRF**: UPF(CUPS 기반 사용자 패킷 고속 포워딩·캡슐화) / NRF(NF 인스턴스 등록·발견 레지스트리)<br>4. **네트워크 슬라이싱**: SDN/NFV 기반 물리망 논리 분할 → eMBB·URLLC·mMTC별 독립 QoS/보안 격리 |
| **비교** | **5G (IMT-2020)**<br>- 20Gbps / 1ms, Sub-6GHz·mmWave(28GHz) / SBA, 슬라이싱, CUPS<br><br>**6G (IMT-2030)**<br>- 1Tbps / 0.1ms, THz(300GHz~3THz, 100~300GHz sub-THz) / AI-Native, LEO 3차원 입체통신 |
| **차별화** | 1. **[실무 패턴] 분산 UPF+MEC 오프로딩**: UPF를 RAN 인접 엣지로 전진배치해 백홀 왕복 없이 MEC로 바이패스 → URLLC 2ms 이내 구현<br>2. **[표준 권고] SBA 보안(3GPP TS 33.501)**: NF 간 HTTP/2 JSON 가로채기·스푸핑 방지를 위해 mTLS(TLS 1.2/1.3) + OAuth 2.0 토큰 인가 적용 |
