---
title: "다중 접근 프로토콜"
date: 2026-07-12T18:13:12+09:00
tags: ["네트워크", "CSMA/CD", "CSMA/CA", "TDMA", "FDMA", "CDMA", "OFDMA", "서브노트"]
draft: false
past_exam_refs: ["PEIM 140회 (cdma)", "PEIM 140회 (csma-ca)", "PEIM 140회 (tdma)"]
core_topic_refs: ["nw/topic10-1"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 다중 접근 프로토콜 서브노트

> **두음 머리에 박기 🧠**
> - **임·제·채** (3대 분류: **임**의 접근 Random, **제**어 접근 Controlled, **채**널화 Channelization)
> - **F·T·C·O** (채널화 4방식: **F**DMA 주파수, **T**DMA 시간, **C**DMA 코드, **O**FDMA 직교주파수)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **다중 접근 프로토콜(Multiple Access Protocol)** |
| **정의** | 공유 매체를 다수 장치가 공정·효율적으로 쓰도록 채널 접근을 조율하는 데이터링크 프로토콜로, 임의·제어·채널화 3방식으로 나뉜다. |
| **키워드** | ALOHA, CSMA/CD, CSMA/CA(RTS/CTS), Token/Polling, TDMA/CDMA/OFDMA |
| **개념도** | `공유 채널 → 임의(ALOHA·CSMA/CD·CA) │ 제어(Polling·Token) │ 채널화(FDMA·TDMA·CDMA·OFDMA)` |
| **구성요소** | 1. **CSMA/CD(802.3)**: 충돌 감지 → Jam Signal → Binary Exponential Backoff 후 재전송<br>2. **CSMA/CA(802.11)**: DIFS·랜덤백오프·ACK, 은닉노드(Hidden Node)는 RTS/CTS로 완화<br>3. **제어 접근**: Token Ring·Polling으로 충돌 없이 결정론적 지연 보장<br>4. **채널화**: FDMA(1G)·TDMA(슬롯·동기, 2G)·CDMA(Walsh코드·전력제어·소프트핸드오프, 3G)·OFDMA(부반송파, 5G/Wi-Fi 6) |
| **비교** | **임의 접근**<br>- 충돌 가능·비결정론적 / Pure ALOHA 18.4%, Slotted 36.8%, 고부하 효율 급락<br><br>**제어 / 채널화**<br>- 충돌 없음 / 제어(중간효율·예측지연) vs 채널화(고효율·일정 지연) |
| **차별화** | 1. **[표준 권고] Wi-Fi 6(802.11ax)**: OFDMA+MU-MIMO로 충돌 완화, BSS Coloring으로 간섭 구분<br>2. **[실무 패턴] 산업·5G 분리**: PLC는 결정론적 Profinet/EtherCAT, 5G는 gNB **5QI** 기반 OFDMA 동적 할당 |
