---
title: "DNSSEC·TLS·무선 보안"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "DNSSEC_DoQ", "TLS13_RFC8446", "WiFi7_MLO", "WPA3_8021X"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/05_Networks/dns-dnssec", "/docs/subnotes/05_Networks/tls-1-2-vs-1-3", "/docs/subnotes/05_Networks/wifi7-standard"]
---

# DNSSEC·TLS·무선 보안

> **출제 포인트**: DNS 무결성·기밀성 보호(DNSSEC·DoT/DoH/DoQ), TLS 1.3(RFC 8446/9325)의 성능·보안 개선, Wi-Fi 7(IEEE 802.11be)의 핵심 기술(MLO·320MHz·4K-QAM) 및 무선 보안(WPA3·802.1X EAP)을 연계하여 E2E 보안 통신 아키텍처를 논하라.

## 1. 답안 개요

**정의**: DNSSEC·TLS·무선 보안은 사용자가 도메인 질의(DNS)를 시작해 무선 구간(Wi-Fi 7/WPA3)을 통과하고 서버와 종단 간 암호 통신(TLS 1.3)을 맺기까지 전 구간의 **인증(Authentication)·무결성(Integrity)·기밀성(Confidentiality)·가용성(Availability)**을 다층으로 보호하는 핵심 프로토콜 보안 체계다.

**핵심 논지**: TLS 1.3으로 전송 구간이 강력히 암호화되어도 **DNS 응답 위조(Cache Poisoning)**나 **무선 접속 구간(Evil Twin·KRACK)**이 뚫리면 전체 신뢰 사슬이 무너지므로, **DNSSEC(응답 서명)+DoT/DoH/DoQ(질의 암호화) → WPA3(SAE/PMF)+802.1X → TLS 1.3(PFS·1-RTT)**의 연속적 방어선 구축이 필수다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 이름 해석·전송·무선 구간의 연쇄적 위협과 다층 방어 필요성 | 0.4p |
| II. DNS 보안: DNSSEC 및 DoT/DoH/DoQ | RRSIG/DNSKEY/DS/NSEC3 신뢰사슬, DoT(RFC 7858)·DoH(8484)·DoQ(9250) 비교 | 0.8p |
| III. TLS 1.3 (RFC 8446/9325) 보안·성능 혁신 | TLS 1.2 취약점 제거, 1-RTT/0-RTT(재전송 공격 주의), PFS 필수화 | 0.7p |
| IV. Wi-Fi 7(802.11be) 및 WPA3·802.1X 보안 | MLO·320MHz·4K-QAM·Multi-RU, WPA3(SAE/PMF)·802.1X EAP, 실무 쟁점 | 0.9p |
| V. 결론 | 암호화 가시성 균형 및 차세대 무선·전송 보안 제언 | 0.2p |

## 3. 핵심 도식

```text
[DNS → 무선 접속(Wi-Fi 7/WPA3) → 종단 간 TLS 1.3 E2E 신뢰 사슬]

  [단말] ──(1) DNS 질의(암호화: DoT 853 / DoH 443 / DoQ QUIC 853)──► [Recursive Resolver]
    │         응답 서명 검증: Root(.) ─DS─► .kr ─DS─► example.kr (DNSKEY + RRSIG)
    │
    ├──(2) 무선 접속(Wi-Fi 7 / 802.11be)
    │      • MLO(2.4+5+6GHz 동시 결합) · 320MHz · 4K-QAM
    │      • 보안: WPA3(SAE 핸드셰이크, PMF 의무) + 802.1X(EAP-TLS)
    ▼
  [AP / WLC] ──(3) 전송 암호화(TLS 1.3, RFC 8446)──────────────────► [서비스 서버]
                  • 1-RTT(ECDHE 키합의 + PFS 필수) · 0-RTT(멱등 요청만 허용)
                  • 제거: RSA 키교환, SHA-1, RC4, CBC, 정적 DH, 재협상
```

## 4. 상세 전개

### 4.1 DNS 보안 계층: DNSSEC(무결성) + DoT/DoH/DoQ(기밀성)

- **DNSSEC 핵심 레코드 (RFC 4033~4035)**: `RRSIG`(RRset 전자서명), `DNSKEY`(ZSK/KSK 공개키), `DS`(상위 존에 등록된 하위 KSK 해시, 신뢰사슬 연결), `NSEC/NSEC3`(존재하지 않는 도메인 부재 증명, NSEC3는 Zone Walking 방지).
- **DNS 암호화 프로토콜 비교**:

| 프로토콜 | RFC | 전송 / 포트 | 장점 | 운영·보안 고려사항 |
| :--- | :---: | :---: | :--- | :--- |
| **DoT** (DNS over TLS) | **RFC 7858** | TCP **853** (TLS) | 전용 포트로 방화벽·네트워크 정책 관리 용이 | 포트 차단·트래픽 식별 쉬움 |
| **DoH** (DNS over HTTPS) | **RFC 8484** | TCP **443** (HTTP/2·3) | 일반 웹 트래픽과 혼용되어 검열·차단 우회 우수 | 기업 내 악성 C2 탐지·DNS 필터링 무력화 우려 |
| **DoQ** (DNS over QUIC) | **RFC 9250** | UDP **853** (QUIC) | 1-RTT/0-RTT 저지연, **HoL 블로킹 제거**, 연결 마이그레이션 | 일부 방화벽 UDP 853 차단 환경 폴백 필요 |

### 4.2 TLS 1.2 vs TLS 1.3 (RFC 8446 · BCP 195 / RFC 9325)

| 비교 항목 | TLS 1.2 | TLS 1.3 (RFC 8446) |
| :--- | :--- | :--- |
| **핸드셰이크 지연** | Full **2-RTT** / Resumption 1-RTT | Full **1-RTT** / Resumption **0-RTT** |
| **키 교환 / PFS** | RSA 정적 키교환 허용 (PFS 미보장 위험) | **ECDHE/DHE 필수 (PFS 100% 보장)** |
| **암호 스위트** | 다수 (RC4·3DES·CBC·MD5/SHA-1 레거시 잔존) | **AEAD 5종만 허용** (AES-GCM, ChaCha20-Poly1305 등) |
| **인증서 노출** | ServerHello 이후 평문 전송 | **암호화 전송** (메타데이터 노출 최소화) |
| **RFC 9325 권고** | 조건부 허용 (취약 스위트 비활성화 필수) | **표준 권장** (TLS 1.0/1.1 폐기, 0-RTT는 비멱등 차단) |

### 4.3 Wi-Fi 7 (IEEE 802.11be) 및 무선 보안 (WPA3 · 802.1X)

- **Wi-Fi 7 핵심 기술 (EHT: Extremely High Throughput, 이론 최대 ~46Gbps)**:
  - **MLO (Multi-Link Operation)**: 2.4/5/6GHz 대역을 동시에 묶거나 전환 송수신 → 처리량 증가·지연 감소·간섭 회피.
  - **320MHz 초광대역**: Wi-Fi 6/6E(160MHz)의 2배 채널폭 (6GHz 대역 활용).
  - **4K-QAM (4096-QAM)**: 심볼당 **12비트** 전송 (Wi-Fi 6 1024-QAM 10비트 대비 **+20% 효율**).
  - **Multi-RU & Preamble Puncturing**: 간섭 서브채널만 선택적 천공(Puncture)해 나머지 대역폭 유지.
- **무선 보안 강화**: **WPA3**는 PSK 사전공격에 취약한 4-way 핸드셰이크를 **SAE(Simultaneous Authentication of Equals, Dragonfly)**로 대체하고 **PMF(802.11w, 관리 프레임 보호)**를 의무화. 기업망은 **802.1X + EAP-TLS(인증서 기반 상호인증)** 및 **WPA3-Enterprise 192-bit** 적용.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **TLS 1.3·DoH 암호화 가시성 상실** | RSA 키교환 제거·HTTPS 혼용으로 기존 수동 복호화(IDS/DLP) 불가 | 브라우저/OS DoH 정책 통제(기업 내부 리졸버 강제), Inline TLS Inspection·JA4 지문 탐지 |
| **TLS 1.3 0-RTT 재전송 공격** | Early Data는 완벽한 Forward Secrecy·재전송 방어 미보장 | **멱등(Idempotent) GET 요청만 허용**, POST/결제 API 차단 및 Anti-Replay 캐시 적용 |
| **DNSSEC 증폭 공격·키 롤오버 장애** | 응답 크기 증가(UDP 단편화·증폭) 및 KSK/ZSK 교체 실패 시 도메인 불통 | **ECDSA(P-256)** 적용으로 서명 크기 축소, 자동화 키 롤오버(RFC 6781) 및 RRL 적용 |
| **Wi-Fi 7 6GHz 침투 손실·인증 혼재** | 고주파 벽면 감쇠 및 구형 단말(WPA2) 혼재 시 Transition Mode 다운그레이드 | MLO로 5GHz/6GHz 연동, 기업망 **6GHz WPA3 의무화** 및 802.1X-EAP-TLS 통합 |

## 6. 답안 차별화 포인트

- **DNSSEC과 DoT/DoH/DoQ의 직교적 역할 구분**: DNSSEC은 **"응답이 위조되지 않았음(무결성·인증)"**을 보장할 뿐 평문 질의 도청은 막지 못하며, DoT/DoH/DoQ는 **"질의 경로 기밀성"**만 보호하므로 **두 계층의 동시 적용**이 필수임을 정확히 구분한다.
- **ECH(Encrypted Client Hello) & RFC 9325 연계**: TLS 1.3에서도 SNI(도메인명)는 평문 노출되는 한계를 지적하고, **DNS HTTPS 레코드 + ECH** 및 **RFC 9325(TLS 1.0/1.1 폐기, 0-RTT 주의)** 최신 권고를 보강한다.
- **Wi-Fi 7 "4K-QAM 20% 향상" 정량 근거**: `log₂(4096)=12bit` vs `log₂(1024)=10bit` 계산을 통해 이론적 수치를 논리적으로 도출한다.

## 7. 결론

E2E 보안 통신은 이름 해석(DNSSEC+DoT/DoH/DoQ), 무선 접속(Wi-Fi 7/WPA3-SAE/802.1X), 전송 암호화(TLS 1.3)의 어느 한 고리라도 약하면 무력화된다. 조직은 RFC 9325 준수와 0-RTT 통제를 적용하는 동시에, 기업 내 DoH 우회 차단·DNSSEC ECDSA 전환·6GHz WPA3 의무화로 보안 가시성과 성능을 균형 있게 확보해야 한다.

## 연계 서브노트

- [DNS 및 DNSSEC 보안]({{< relref "/docs/subnotes/05_Networks/dns-dnssec" >}})
- [TLS 1.2 취약점과 TLS 1.3 개선사항]({{< relref "/docs/subnotes/05_Networks/tls-1-2-vs-1-3" >}})
- [WiFi 7 및 차세대 무선 표준]({{< relref "/docs/subnotes/05_Networks/wifi7-standard" >}})
