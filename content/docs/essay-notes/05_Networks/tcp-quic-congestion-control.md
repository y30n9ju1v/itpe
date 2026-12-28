---
title: "TCP·QUIC·혼잡제어"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "SCTP_RFC9260", "HTTP3_QUIC", "CUBIC_BBR", "혼잡제어"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/05_Networks/transport-tcp-udp-sctp", "/docs/subnotes/05_Networks/sliding-window-congestion", "/docs/subnotes/05_Networks/http-quic"]
---

# TCP·QUIC·혼잡제어

> **출제 포인트**: 전송계층 프로토콜(TCP·UDP·SCTP RFC 9260), HTTP/3(RFC 9114)·QUIC(RFC 9000)의 HoL 블로킹 해소와 연결 마이그레이션, 그리고 혼잡제어 알고리즘(Tahoe/Reno/CUBIC/BBR)의 동작 원리와 성능 최적화 방안을 비교·논하라.

## 1. 개요 및 3페이지 목차

- **정의**: 전통 전송계층(TCP·UDP·SCTP)에서 UDP 위 TLS 1.3과 독립 스트림을 통합해 HoL 블로킹·지연을 제거한 **QUIC/HTTP/3** 및 **BBR 혼잡제어**로 진화하는 체계.
- **핵심 논지**: TCP 4대 한계(핸드셰이크·HoL·IP 단절·손실 오판) 극복을 위해 **SCTP(신호망)**·**QUIC(웹/모바일)**·**BBR(대역폭·RTT)** 적소 배치가 필수.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 모바일·클라우드 TCP 4대 한계와 진화 | 0.4p |
| II. TCP·UDP·SCTP | SCTP(RFC 9260) 스트리밍·호밍·4-Way | 0.7p |
| III. HTTP/3·QUIC | CID, TLS 1.3(1/0-RTT), QPACK, 폴백 | 0.9p |
| IV. 혼잡제어·쟁점 | Tahoe/Reno/CUBIC/BBR, BDP, 차단·CPU | 0.8p |
| V. 결론 | 서비스별 전송 프로토콜 선택 기준 | 0.2p |

## 2. 핵심 도식

```text
[HTTP/2] A|B→HPACK→TLS→TCP       ⇒ A 1패킷 유실 시 B 대기(TCP HoL)
[HTTP/3] A|B→QPACK→QUIC(CID)→UDP ⇒ A 유실 시에도 B 독립 처리(HoL 제거)
[SCTP]   INIT → INIT-ACK(Cookie, 미할당) → COOKIE-ECHO → COOKIE-ACK
```

## 3. 핵심 전개

### 3.1 TCP · UDP · SCTP(RFC 9260) 및 QUIC/HTTP/3

| 구분 | TCP / UDP | SCTP (RFC 9260) | QUIC / HTTP/3 (RFC 9000/9114) |
| :--- | :--- | :--- | :--- |
| **전송/연결** | 바이트(3-Way) / 비연결 | **메시지 / 4-Way+Cookie** | 독립 스트림 / **1·0-RTT(TLS 1.3)** |
| **특화/활용** | 웹 / DNS·RTP | **멀티스트리밍·호밍** / 5G N2·IMS | **CID 마이그레이션·QPACK** / 웹·모바일 |

- **QUIC**: **CID**로 Wi-Fi↔5G 무중단 전환, **QPACK(RFC 9204)** 비순차 압축, 헤더 암호화, 차단 시 `Alt-Svc`+**Happy Eyeballs** HTTP/2 폴백.

### 3.2 혼잡제어 알고리즘 및 BDP

- **BDP**: `BW × RTT` (`100Mbps × 50ms = 625KB`), LFN 파이프 기준.

| 알고리즘 | 혼잡 신호 | 제어 방식 | 특징·한계 |
| :--- | :--- | :--- | :--- |
| **Tahoe/Reno** | Timeout/3-Dup | `cwnd=1` / Fast Recovery | 선형 증가로 LFN 병목 |
| **CUBIC** | 패킷 손실 | `W(t)=C(t-K)³+W_max` | Linux 기본, 무선 손실 오판 |
| **BBR** | **BtlBw+RTprop** | 손실 무시, Pacing 유지 | LFN 우수, CUBIC 공정성 이슈 |

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **UDP 443 차단·증폭** | 방화벽 차단 / 0-RTT 스푸핑 | **Happy Eyeballs** 폴백 + **Anti-Amplification(3배)** |
| **QUIC CPU 부하** | 커널 TSO/GSO 미지원 | Linux **UDP GSO/GRO**, eBPF/XDP, AES-NI 오프로드 |
| **BBR·CUBIC 공정성** | 얕은 버퍼서 BBR 과도 선점 | **BBRv2/v3**(ECN 반영) + **FQ-CoDel** 큐 관리 |

## 5. 차별화 및 결론

- **차별화**: ① `BDP=625KB`로 LFN Reno 병목 입증 ② RFC 9000 **Anti-Amplification 3배 규칙** 명시 ③ **SCTP(신호망 다중 NIC)** vs **QUIC(웹·모바일 CID)** 역할 구분.
- **결론**: 신호망은 SCTP, 웹·모바일은 QUIC/HTTP/3을 배치하되 폴백·GSO·BBRv3·3배 증폭 방어를 병행해야 한다.

## 연계 서브노트

- [TCP/UDP/SCTP 전송계층 프로토콜 비교]({{< relref "/docs/subnotes/05_Networks/transport-tcp-udp-sctp" >}})
- [슬라이딩 윈도우 및 혼잡 제어]({{< relref "/docs/subnotes/05_Networks/sliding-window-congestion" >}})
- [HTTP 프로토콜과 QUIC]({{< relref "/docs/subnotes/05_Networks/http-quic" >}})
