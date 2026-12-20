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

## 1. 답안 개요

**정의**: 전송계층·혼잡제어 아키텍처는 종단 간 신뢰 전송과 흐름/혼잡 제어를 수행하는 전통 프로토콜(TCP·UDP·SCTP)에서, UDP 위에 TLS 1.3과 다중 스트림을 통합해 지연과 HoL(Head-of-Line) 블로킹을 근본적으로 제거한 **QUIC/HTTP/3** 및 **BBR 모델 기반 혼잡제어**로 진화하는 네트워크 성능 핵심 체계다.

**핵심 논지**: TCP는 고지연·고손실·이동성 환경에서 **핸드셰이크 오버헤드, 전송계층 HoL 블로킹, IP 기반 연결 단절, 패킷 손실 기반 혼잡 오판**의 4대 구조적 한계를 가지므로, **SCTP(통신 신호망 다중호밍)**와 **QUIC+HTTP/3(웹·모바일 저지연)** 및 **BBR(대역폭·RTT 기반)**의 적소 배치가 필수다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 모바일·클라우드 환경에서 TCP 구조적 한계와 차세대 전송계층 진화 배경 | 0.4p |
| II. TCP · UDP · SCTP(RFC 9260) 비교 | 바이트 vs 메시지 지향, SCTP 멀티스트리밍·멀티호밍·4-Way+Cookie | 0.7p |
| III. HTTP/3(RFC 9114) · QUIC(RFC 9000) 아키텍처 | Connection ID, TLS 1.3 내장(1-RTT/0-RTT), QPACK, UDP 443 폴백 | 0.9p |
| IV. 혼잡제어 알고리즘 비교 및 실무 쟁점 | Tahoe/Reno/CUBIC/BBR 동작 비교, BDP 공식, 방화벽 차단·CPU 부하 개선 | 0.8p |
| V. 결론 | 서비스 특성별 전송 프로토콜 선택 기준 및 기술사 제언 | 0.2p |

## 3. 핵심 도식

```text
[TCP+HTTP/2 vs QUIC+HTTP/3 계층 및 HoL 블로킹 비교]

  ┌─── HTTP/2 (TCP + TLS) ───┐             ┌─── HTTP/3 (QUIC, RFC 9000/9114) ───┐
  │  Stream A │ Stream B     │             │  Stream A │ Stream B (독립 프레임)  │
  │  HTTP/2 (HPACK 헤더압축) │             │  HTTP/3 (QPACK: 비순차 처리 지원)   │
  │  TLS 1.3 (별도 1~2RTT)   │             │  QUIC (TLS 1.3 내장 + CID + 암호화) │
  │  TCP (단일 바이트 스트림) │             │  UDP (포트 443, 유저스페이스 구현)   │
  └────────────┬─────────────┘             └─────────────────┬──────────────────┘
               ▼                                             ▼
    Stream A 1패킷 손실 시                       Stream A 1패킷 손실 시
    → Stream B까지 대기 (TCP HoL!)              → Stream B는 지연 없이 즉시 처리!

[SCTP 4-Way Handshake (RFC 9260, SYN Flooding 방어)]
  Client ──(1) INIT──► Server ──(2) INIT-ACK (State Cookie, 자원 미할당!)──► Client
  Client ──(3) COOKIE-ECHO──► Server (검증 후 자원 할당) ──(4) COOKIE-ACK──► Client
```

## 4. 상세 전개

### 4.1 TCP · UDP · SCTP (RFC 9260) 비교

| 비교 항목 | TCP | UDP | SCTP (RFC 9260) |
| :--- | :--- | :--- | :--- |
| **전송 단위 / 신뢰성** | 바이트 스트림 / 신뢰성 보장 | 데이터그램 / 비신뢰 | **메시지 경계 유지** / 신뢰성 보장 |
| **연결 수립** | 3-Way Handshake (SYN Flood 취약) | 비연결형 | **4-Way + State Cookie** (DoS 방어) |
| **멀티스트리밍** | 미지원 (HoL 발생) | 미지원 | **지원** (단일 Association 내 독립 스트림) |
| **멀티호밍** | 미지원 (단일 IP) | 미지원 | **지원** (다중 NIC/IP 경로 자동 페일오버) |
| **대표 활용** | HTTP/1.1·2, SSH, DB | DNS, VoIP, RTP, **QUIC 기반** | **5G/LTE 신호망(S1AP/NGAP/Diameter)** |

### 4.2 QUIC (RFC 9000) & HTTP/3 (RFC 9114) 핵심 메커니즘

- **Connection ID (CID, 64bit+)**: 기존 TCP의 4-Tuple `(SrcIP, SrcPort, DstIP, DstPort)` 대신 CID로 세션 식별 → Wi-Fi ↔ 5G 전환 시 **연결 마이그레이션(Connection Migration)** 무중단 유지.
- **QPACK (RFC 9204)**: HTTP/2의 HPACK은 헤더 테이블 순서 의존으로 TCP HoL이 남았으나, QPACK은 **독립 단방향 스트림**과 동적/정적 테이블 참조 분리로 비순차 도착 환경에서도 HoL 제거.
- **통합 암호화 & 1-RTT/0-RTT**: QUIC 패킷 헤더 일부와 페이로드 전체(ACK·신호 포함)를 TLS 1.3으로 암호화해 **미들박스 고착화(Ossification)** 방지.
- **UDP 443 폴백 (Alt-Svc)**: 기업 방화벽의 UDP 443 차단 시 `Alt-Svc: h3=":443"` 협상 실패를 감지해 **Happy Eyeballs 방식**으로 TCP(HTTP/2)로 자동 폴백.

### 4.3 혼잡제어 알고리즘 비교 및 BDP 공식

- **대역폭 지연 곱(BDP)**: `BDP = Bandwidth × RTT` (링크 파이프를 가득 채우기 위한 최적 송신 윈도우 크기). 예: `100 Mbps × 50 ms = 5 Mbit = 625 KB`.

| 알고리즘 | 혼잡 신호 | cwnd 증가/감소 방식 | 특징 및 한계 |
| :--- | :--- | :--- | :--- |
| **TCP Tahoe** | Timeout, 3-Dup ACK | Slow Start → AIMD, 손실 시 **cwnd = 1 MSS** | 초기 모델, 손실 시 처리량 급감 |
| **TCP Reno** | Timeout / 3-Dup ACK 구분 | 3-Dup ACK 시 **Fast Recovery (`cwnd = ssthresh`)** | 다중 패킷 손실 시 성능 저하 |
| **CUBIC** (Linux 기본) | 패킷 손실 | 경과 시간의 **3차 함수** `W(t) = C(t-K)³ + W_max` | RTT 공정성 우수, 버퍼블로트·무선 손실 오판 |
| **BBR** (Google) | **BtlBw(병목대역폭) + RTprop(최소RTT)** | Loss 무시, Pacing Rate로 파이프 유지 | 고손실·고지연(LFN) 압도적 성능, CUBIC과 공존 시 공정성 논쟁 |

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **UDP 443 차단·QoS 차별** | 기업 보안장비의 UDP DDoS 우려로 QUIC 차단/레이트리미팅 | **HTTP/2 자동 폴백(Happy Eyeballs)** 구성, 신뢰 대상 UDP 443 예외·DLP 연동 |
| **QUIC 유저스페이스 CPU 오버헤드** | 커널 TCP 오프로드(TSO/GSO/RSS) 미지원 시 패킷당 처리 비용 증가 | Linux **UDP GSO/GRO**, eBPF/XDP 가속, 암호화 하드웨어 오프로드(AES-NI/QAT) |
| **BBR vs CUBIC 공정성(Fairness) 충돌** | 얕은 버퍼 환경에서 BBR이 CUBIC 대역폭을 과도 선점 | **BBRv2/v3**(ECN·손실 임계치 반영) 적용 및 큐 관리(**FQ-CoDel/CAKE**) 병행 |
| **QUIC 0-RTT 증폭 공격·가시성 저하** | UDP 스푸핑 및 헤더 암호화로 IDS/IPS 패킷 검사 한계 | 서버 0-RTT 응답 크기 3배 제한(**Anti-Amplification**), **Address Validation Token** |

## 6. 답안 차별화 포인트

- **BDP 수치 예시와 "LFN(Long Fat Network)" 연결**: 단순히 알고리즘 이름을 나열하지 않고 `BDP = BW × RTT` 공식과 예시(`625KB`)로 왜 Reno의 선형 증가(`+1 MSS/RTT`)가 초고속·장거리 망에서 병목인지 설명한다.
- **QUIC Anti-Amplification(3배 규칙)**: RFC 9000의 핵심 DoS 방어 규칙인 "클라이언트 주소 검증 전까지 서버는 수신 바이트의 **3배 초과 응답 금지**"를 언급해 실무 보안 이해도를 보여준다.
- **SCTP vs QUIC 역할 경계 명확화**: SCTP는 통신사 코어·신호망의 **하드웨어/다중 NIC 페일오버(멀티호밍)**용이며, QUIC은 **모바일·웹 애플리케이션의 저지연·네트워크 핸드오버(CID)**용으로 용도가 다름을 명확히 구분한다.

## 7. 결론

전송계층은 TCP 단일 모델에서 용도 특화된 다극 체제로 전환되고 있다. 신호망은 SCTP(RFC 9260)로 무중단 다중호밍을, 웹·모바일 서비스는 QUIC/HTTP/3(RFC 9000/9114)으로 HoL 제거와 연결 마이그레이션을 확보하되, 기업망 UDP 443 폴백·GSO 가속·BBRv3 공정성 조율·3배 증폭 방어를 함께 설계해야 최적의 성능과 보안을 달성할 수 있다.

## 연계 서브노트

- [TCP/UDP/SCTP 전송계층 프로토콜 비교]({{< relref "/docs/subnotes/05_Networks/transport-tcp-udp-sctp" >}})
- [슬라이딩 윈도우 및 혼잡 제어]({{< relref "/docs/subnotes/05_Networks/sliding-window-congestion" >}})
- [HTTP 프로토콜과 QUIC]({{< relref "/docs/subnotes/05_Networks/http-quic" >}})
