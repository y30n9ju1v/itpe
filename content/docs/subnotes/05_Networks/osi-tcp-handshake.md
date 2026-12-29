---
title: "OSI 7계층 및 TCP Handshake"
date: 2026-07-11T11:19:35+09:00
tags: ["네트워크", "OSI7계층", "TCPIP", "3WayHandshake", "4WayHandshake", "TimeWait", "Syncookies", "서비스프리미티브", "서브노트"]
draft: false
past_exam_refs: ["PECS 134회 (osi-7-layer)"]
core_topic_refs: ["nw/topic8-6"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] OSI 7계층 및 TCP Handshake 서브노트

> **두음 머리에 박기 🧠**
> - **물·데·네·전·세·표·응** (OSI 7계층 하위→상위: **물**리·**데**이터링크·**네**트워크·**전**송·**세**션·**표**현·**응**용)
> - **싱·싱아·아 / 핀·아·핀·아** (3-Way 수립: **SYN**→**SYN+ACK**→**ACK** / 4-Way 해제: **FIN**→**ACK**→**FIN**→**ACK**)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **OSI 7계층 참조 모델 및 TCP 3-Way / 4-Way Handshake** |
| **정의** | 통신 과정을 7단계로 표준화한 **OSI 7계층**과, TCP 논리 연결을 수립·해제하는 **3-Way / 4-Way Handshake**이다. |
| **키워드** | OSI 7 Layer, 서비스 프리미티브, TCP/IP 4계층, TIME_WAIT(2MSL), SYN Cookies |
| **개념도** | `[3-Way]` SYN(x) → SYN+ACK(y,x+1) → ACK(y+1) (ESTABLISHED)<br>`[4-Way]` FIN → ACK(CLOSE_WAIT) → FIN → ACK(TIME_WAIT 2MSL → CLOSED) |
| **구성요소** | 1. **OSI PDU/장비**: 물리(Bit·허브), DL(Frame·L2), 네트워크(Packet·라우터), 전송(Segment·L4), 세·표·응(Data)<br>2. **서비스 프리미티브**: SAP 경유 `Request·Indication·Response·Confirm` (TCP 3-Way=확인형)<br>3. **3-Way / 4-Way**: 시퀀스 동기화 수립 / 양방향 Half-Close 종료<br>4. **TIME_WAIT**: 최종 ACK 유실·지연 패킷(Straggler) 대비 `2×MSL` 소켓 유지 |
| **비교** | **OSI 7계층 (ISO)**<br>- 이기종 결합용 7단계 이론 참조모델 (프로토콜 표준화 전 정의)<br><br>**TCP/IP 4계층 (사실상 표준)**<br>- 실작동 TCP/IP 기반 4단계 실무스택(액세스·인터넷·전송·응용) |
| **차별화** | 1. **[실무 패턴] TIME_WAIT·Keep-Alive**: `tcp_tw_reuse` 및 HTTP Keep-Alive 최적화로 단기 커넥션 포트 고갈 방지<br>2. **[실무 패턴] SYN Cookies**: 백로그 큐 선할당 대신 시퀀스 해시 쿠키로 SYN Flood 방어 |
