---
title: "DDoS 대응·서비스 회복탄력성"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "DDoS방어", "RTBH_Flowspec", "사이버대피소", "SYN_Cookie"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/ddos-attack-defense", "/docs/subnotes/05_Networks/cdn", "/docs/subnotes/05_Networks/traffic-policing-shaping"]
---

# DDoS 대응·서비스 회복탄력성

> **출제 포인트**: L3/L4(볼륨·프로토콜) 및 L7(애플리케이션) DDoS 공격 유형을 분류하고, ISP 상위 차단(RTBH·BGP Flowspec), KISA 사이버대피소, Anycast CDN 스크러빙, 장비 수준 방어(SYN Cookie·Rate Limiting)를 결합한 다층 회복탄력성 아키텍처를 설계하라.

## 1. 답안 개요

**정의**: DDoS 대응·서비스 회복탄력성은 대역폭 고갈(Volumetric)·프로토콜 자원 소진(Protocol)·응용 계층 과부하(L7 Application) 공격을 계층별·구간별로 분산·흡수·차단하여 공격 중에도 정상 사용자의 핵심 서비스 가용성을 유지하고 신속히 복구하는 방어 체계다.

**핵심 논지**: Tbps급 볼륨 공격은 기업 내부 방화벽·DDoS 장비가 수신하는 순간 이미 회선이 포화되므로, **상위 ISP/클라우드 계층(RTBH·BGP Flowspec·Anycast CDN 스크러빙)에서 대용량 쓰레기 트래픽을 선제 흡수**하고, **온프레미스(SYN Cookie·Rate Limiting·WAF)에서 정밀 L7 공격을 차단**하는 하이브리드 다층 방어가 필수다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 대규모 봇넷·증폭·L7 API 남용 DDoS 트렌드와 내부 방어의 한계 | 0.4p |
| II. DDoS 공격 계층별 분류 | L3/L4 Volumetric·Protocol vs L7 App (증폭 배수·특징) | 0.7p |
| III. 다층 방어 아키텍처 | RTBH/BGP Flowspec, KISA 사이버대피소, Anycast CDN, SYN Cookie/Policing | 1.0p |
| IV. 운영 대응 및 실무 쟁점 | 오탐(정상 트래픽 차단), Origin IP 노출, DR·모의훈련 개선방안 | 0.7p |
| V. 결론 | SLA 기반 회복탄력성 확보 전략 및 기술사 제언 | 0.2p |

## 3. 핵심 도식

```text
[하이브리드 다층 DDoS 방어 및 스크러빙 아키텍처]

  [정상 사용자 + 대규모 봇넷]
              │
              ▼
  ┌─────────────────────────────────────────────────────────────────────┐
  │ Layer 1: ISP 백본 / 클라우드 스크러빙 / KISA 사이버대피소 (Tbps 대응) │
  │  • BGP Anycast 분산 흡수      • RTBH(블랙홀: 대상 IP 전면 드롭)      │
  │  • BGP Flowspec(RFC 8955): IP/포트/패킷크기 기반 정밀 필터링        │
  └──────────────────────────┬──────────────────────────────────────────┘
                             │ 정제 트래픽 (Clean Pipe / GRE 터널)
                             ▼
  ┌─────────────────────────────────────────────────────────────────────┐
  │ Layer 2: CDN / 엣지 WAF (L7 HTTP Flood·봇 방어)                      │
  │  • 정적 콘텐츠 오프로드  • JS/TLS 지문(JA4) 검증  • Rate Limiting     │
  └──────────────────────────┬──────────────────────────────────────────┘
                             │ Origin 보호 (비공개 IP / mTLS 허용)
                             ▼
  ┌─────────────────────────────────────────────────────────────────────┐
  │ Layer 3: 온프레미스 Anti-DDoS / L4 / 서버 (최종 방어선)              │
  │  • SYN Cookie(상태 미할당)  • Traffic Policing/Shaping  • Keep-Alive │
  └─────────────────────────────────────────────────────────────────────┘
```

## 4. 상세 전개

### 4.1 DDoS 공격 유형 계층별 비교

| 계층/분류 | 대표 공격 기법 | 피해 자원 / 단위 | 주요 방어 기법 |
| :--- | :--- | :--- | :--- |
| **L3/L4 Volumetric** | UDP/ICMP Flood, DNS/NTP/Memcached 증폭 | 회선 대역폭 (bps) | Anycast 스크러빙, **RTBH·BGP Flowspec**, RRL |
| **L3/L4 Protocol** | **SYN Flood**, ACK/RST Flood, Smurf, Ping of Death | 상태 테이블·CPU (pps) | **SYN Cookie**, TCP Reset 검증, 방화벽 비연결 차단 |
| **L7 Application** | HTTP Get/Post Flood, **Slowloris**, R.U.D.Y, API 남용 | 웹 스레드·DB 커넥션 (rps) | **Rate Limiting**, WAF·봇 챌린지, CDN 캐싱, Keep-Alive 단축 |

### 4.2 상위 ISP 제어: RTBH vs BGP Flowspec (RFC 8955)

| 비교 항목 | RTBH (Remote Triggered Black Hole) | BGP Flowspec (RFC 8955) |
| :--- | :--- | :--- |
| **차단 입도** | 대상 **IP 프리픽스 전체** (`Next-Hop → Null0`) | **5-Tuple + 패킷 길이·플래그·ICMP 타입** 정밀 지정 |
| **정상 트래픽 영향** | 피해 IP로의 **정상 트래픽까지 전량 차단**(Collateral) | 공격 시그니처 트래픽만 선택 드롭/레이트리밋 |
| **적용 난이도 / 속도** | 단순·매우 빠름 (회선·타 고객 보호 최우선) | 라우터 TCAM 자원 소모, ISP 협의·지원 필수 |

### 4.3 주요 방어 기술·제도

- **KISA 사이버대피소**: 중소기업·비영리 대상 무료/저비용 제공. DDoS 공격 시 **DNS 변경으로 트래픽을 대피소 스크러빙 센터로 우회**해 공격 패킷 제거 후 정상 트래픽만 원 서버로 전달.
- **SYN Cookie**: 서버가 `SYN` 수신 시 TCB(세션 테이블)를 할당하지 않고 `(SrcIP, SrcPort, DstIP, DstPort, Secret, Timestamp)` 해시값을 `ISN(초기 순서번호)`에 인코딩해 `SYN-ACK` 회신. 최종 `ACK` 검증 시에만 자원 할당 → SYN Flood 완벽 방어.
- **Traffic Policing vs Shaping**: **Policing(초과 패킷 즉시 드롭/마크, DDoS 유입 차단용)** vs **Shaping(버퍼 큐잉 후 평탄화 전송, 내부 지연 허용 구간)**.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **Origin IP 직접 노출 우회** | DNS 이력·메일 헤더(`SPF`/MX)·인증서 로그로 원본 서버 IP 노출 | Origin 방화벽에서 **CDN/스크러빙 대역 외 전면 차단**, 메일 서버 분리·IP 교체 |
| **RTBH로 인한 자체 서비스 중단** | 대역폭 보호를 위해 피해 IP 전체를 Null0로 드롭 | **BGP Flowspec** 우선 적용, 정밀 필터 불가 시에만 RTBH 발동·IP 분리 설계 |
| **L7 정상/공격 트래픽 오탐** | 대형 이벤트·NAT 환경에서 정상 사용자가 과도 차단됨 | 단순 IP 차단을 **세션/API키/JA4 지문 기반 Rate Limit**으로 전환, 정적 캐시율 극대화 |
| **암호화(HTTPS) L7 Flood 증가** | TLS 핸드셰이크 CPU 연산 소모(SSL Renegotiation·대량 접속) | CDN 엣지 TLS 종단(Offloading), **TCP/TLS 하드웨어 가속**, 자동 챌린지 |

## 6. 답안 차별화 포인트

- **"장비 용량(Gbps/Mpps) vs 회선 용량" 구분**: 공격량이 회선 대역폭을 초과하면 온프레미스 수억 원대 DDoS 장비도 무용지물이 되므로, **회선 밖(Out-of-Path) ISP/Anycast 전환 조건(임계치 기반 자동 BGP 광고)**을 핵심 트리거로 제시한다.
- **DNS TTL 사전 단축(실무 필수 팁)**: KISA 사이버대피소나 클라우드 스크러빙으로 DNS 우회 시 기존 TTL(예: 3600s)이 길면 전파 지연으로 피해가 지속되므로, **평시 TTL 60~300초 관리**를 운영 수칙으로 제언한다.
- **비즈니스 연속성 통합(모의훈련)**: 연 1회 이상 "BGP 우회/대피소 전환·Origin 잠금·Read-Only 경량 페이지(Degraded Mode) 전환" 실제 드릴을 통해 RTO를 검증한다.

## 7. 결론

현대 DDoS 대응의 목표는 공격 자체의 완전 제거가 아니라 **공격 중에도 핵심 거래·정보 서비스를 유지하는 회복탄력성(Resilience)**이다. 상위 ISP의 RTBH·BGP Flowspec 및 KISA 사이버대피소/Anycast CDN, 그리고 내부 SYN Cookie·Rate Limiting·Origin 은폐를 다층 결합하고, 평시 TTL 단축과 정기 전환 훈련으로 실전 대응력을 확보해야 한다.

## 연계 서브노트

- [DDoS 공격 유형 및 방어 솔루션]({{< relref "/docs/subnotes/06_InfoSecurity/ddos-attack-defense" >}})
- [CDN 동작원리와 캐싱]({{< relref "/docs/subnotes/05_Networks/cdn" >}})
- [트래픽 폴리싱과 트래픽 쉐이핑]({{< relref "/docs/subnotes/05_Networks/traffic-policing-shaping" >}})
