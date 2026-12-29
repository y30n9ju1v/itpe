---
title: "HDLC 데이터링크 프로토콜"
date: 2026-07-11T11:38:00+09:00
tags: ["네트워크", "HDLC", "데이터링크", "프레임구조", "동작모드", "서브노트"]
draft: false
past_exam_refs: ["PECS 134회 (hdlc-protocol)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] HDLC 데이터링크 프로토콜 서브노트

> **두음 머리에 박기 🧠**
> - **플·주·제·데·프·플** (HDLC 6필드: **플**래그, **주**소, **제**어, **데**이터, **프**레임검사시퀀스(FCS), **플**래그)
> - **I·S·U / N·A·A** (프레임 3유형: **I**/S/U-Frame / 동작모드 3종: **N**RM·**A**RM·**A**BM)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **HDLC (High-level Data Link Control) 프로토콜** |
| **정의** | ISO 13239 비트 지향 동기식 데이터링크 프로토콜로, 전·반이중 링크에서 오류·흐름·순서 제어를 제공하며 PPP·X.25·Frame Relay의 기반이 된다. |
| **키워드** | Flag(0x7E), 비트 스터핑, I/S/U-Frame, N(S)/N(R), NRM/ARM/ABM, FCS(CRC) |
| **개념도** | `│ Flag(0x7E) │ Address(8b+) │ Control(8/16b) │ Data(가변) │ FCS(16/32b) │ Flag(0x7E) │`<br>`Control 첫 비트: 0 → I-Frame / 10 → S-Frame / 11 → U-Frame` |
| **구성요소** | 1. **Flag·비트 스터핑**: 경계 구분자 `01111110`(0x7E), 데이터 내 연속 `1` 5개 뒤 `0` 삽입해 Flag 오인 방지<br>2. **I-Frame(정보)**: 데이터 전송 + 피기배킹 ACK 동시 수행, 순서번호 `N(S)`·`N(R)` 포함<br>3. **S-Frame(감시)**: `RR`·`RNR`·`REJ`·`SREJ`로 흐름제어 및 ARQ 오류제어 수행<br>4. **U-Frame(비번호)**: `SABM`·`UA`·`DISC` 등으로 링크 연결 설정·해제 및 동작모드 전환 |
| **비교** | **NRM (정규 응답 모드)**<br>- 주국(Primary) 폴링 허락 후 종국(Secondary) 전송, 멀티포인트 환경 적합<br><br>**ARM / ABM (비동기·균형 모드)**<br>- ARM: 종국 자발 응답(P2P) / ABM: 양측 동등 Combined 전이중 자유전송(X.25·ISDN·PPP 표준) |
| **차별화** | 1. **[표준 권고] ARQ·슬라이딩 윈도우 연계**: S-Frame `REJ`(GBN)·`SREJ`(SR)로 오류 재전송, `N(S)/N(R)`+`RR/RNR`로 버퍼 오버플로 방지<br>2. **[표준 권고] 상위 WAN 프로토콜 기반**: PPP가 HDLC 프레이밍·ABM 모드를 차용해 WAN P2P 캡슐화 구현 |
