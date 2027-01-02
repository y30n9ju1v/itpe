---
title: "TCP/UDP/SCTP 전송계층 프로토콜 비교"
date: 2026-07-12T18:13:12+09:00
tags: ["네트워크", "TCP", "UDP", "SCTP", "멀티스트리밍", "멀티호밍", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: ["nw/topic8-1", "nw/topic8-6"]
source_status: "핵토 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] TCP/UDP/SCTP 전송계층 프로토콜 비교 서브노트

> **두음 머리에 박기 🧠**
> - **스·호·보·메** (SCTP 4대 특징: 멀티**스**트리밍, 멀티**호**밍, **보**안 4-Way+Cookie, **메**시지 경계 Chunk)
> - **I·I·C·C** (SCTP 4-Way: **I**NIT → **I**NIT-ACK(Cookie) → **C**OOKIE-ECHO → **C**OOKIE-ACK)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **TCP / UDP / SCTP(RFC 9260) 전송계층 프로토콜** |
| **정의** | TCP는 순서 있는 바이트 스트림을 제공하고 UDP는 전달·순서를 보장하지 않는 데이터그램을 보낸다. SCTP는 메시지 경계를 유지하며 멀티스트리밍으로 스트림 간 대기를 줄이고 멀티호밍으로 경로 장애에 대응한다. |
| **키워드** | 3-Way vs 4-Way+Cookie, 멀티스트리밍, 멀티호밍(HEARTBEAT), Chunk, 5G N2(NGAP) |
| **개념도** | `[SCTP]` 독립 스트림(스트림 간 HoL 완화) + 다중 IP(경로 장애 시 절체)<br>`[4-Way]` INIT → INIT-ACK(Cookie) → COOKIE-ECHO → COOKIE-ACK |
| **구성요소** | 1. **TCP vs UDP**: TCP(3-Way·슬라이딩윈도우, 신뢰성) vs UDP(8B·비연결, DNS/RTP)<br>2. **멀티스트리밍**: 1 Association 내 독립 스트림으로 전송계층 HoL Blocking 해소<br>3. **멀티호밍**: 복수 IP 바인딩 + `HEARTBEAT` 감시로 장애 시 자동 Failover<br>4. **4-Way+Cookie·Chunk**: HMAC Cookie(상태 미저장)로 INIT Flooding 방어, 12B 헤더+Chunk(DATA/SACK/HEARTBEAT) |
| **비교** | **TCP / UDP**<br>- TCP: 20~60B, 3-Way, 바이트스트림(HoL) / UDP: 8B, 비연결·실시간 미디어<br><br>**SCTP (RFC 9260)**<br>- 12B+Chunk, 4-Way+Cookie, 멀티스트리밍·호밍 / 5G N2(NGAP)·IMS (N4는 PFCP/UDP) |
| **차별화** | 1. **[표준 권고] 5G·VoIP 역할 분리**: 5G N2(AMF-gNB)는 SCTP 멀티호밍 이중화, VoIP는 시그널링(TCP/SCTP)·미디어(RTP/UDP) 분리<br>2. **[표준 권고] SCTP vs QUIC**: SCTP는 통신사 신호망 다중 NIC 페일오버, QUIC(HTTP/3)은 웹·모바일 저지연 멀티스트리밍 담당 |
