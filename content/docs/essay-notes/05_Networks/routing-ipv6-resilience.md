---
title: "라우팅·IPv6·네트워크 회복탄력성"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "OSPF_BGP", "IPv6전환", "SRv6_FRR", "RPKI보안"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/05_Networks/routing-protocol", "/docs/subnotes/05_Networks/ipv6", "/docs/subnotes/04_ComputerSystems/server-network-redundancy"]
---

# 라우팅·IPv6·네트워크 회복탄력성

> **출제 포인트**: IGP(OSPF/IS-IS)와 EGP(BGP)·RPKI(ROA/ROV), IPv6 8필드 고정 헤더·전환 기법(NAT64/DNS64·DS-Lite), 무중단 회복탄력성 기술(VRRP·LACP·BFD·FRR·ECMP·SRv6)을 통합하여 고가용성 백본 네트워크를 설계하라.

## 1. 답안 개요

**정의**: 라우팅·IPv6·네트워크 회복탄력성은 대규모 IP 백본에서 최적 경로 계산(OSPF/IS-IS·BGP), 주소 고갈 해소 및 간소화된 포워딩(IPv6), 장애 발생 시 밀리초(ms) 단위 절체(BFD·FRR·SRv6·VRRP/LACP), 그리고 경로 하이재킹 방어(RPKI)를 통합해 서비스 연속성을 보장하는 핵심 인프라 아키텍처다.

**핵심 논지**: 현대 백본망은 단일 프로토콜 이중화만으로는 대규모 트래픽 폭주·BGP 오설정·광케이블 단절에 대응할 수 없으므로, **① 40B 고정 IPv6 헤더와 단계적 전환, ② BFD(ms 탐지)+FRR/ECMP/SRv6(50ms 미만 우회), ③ RPKI(ROA/ROV) 기반 경로 무결성 검증**의 3계층 회복탄력성 설계가 필수다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 주소 고갈·장애 파급·BGP 하이재킹 위협과 고가용성 백본 요구 | 0.4p |
| II. 라우팅 프로토콜(OSPF/IS-IS vs BGP) 및 RPKI | IGP/EGP 비교, BGP 경로 선택 속성, RPKI(ROA/ROV) 검증 절차 | 0.8p |
| III. IPv6 8필드 헤더·SLAAC/NDP 및 전환 기술 | IPv6 vs IPv4 헤더, SLAAC/NDP/DAD, Dual-Stack·NAT64/DNS64·DS-Lite | 0.8p |
| IV. 회복탄력성 아키텍처 및 쟁점 | VRRP/LACP/BFD/FRR/ECMP/SRv6 연계, 전환·보안·운영 쟁점 개선 | 0.8p |
| V. 결론 | 단계적 IPv6·SRv6·RPKI 도입 로드맵 및 기술사 제언 | 0.2p |

## 3. 핵심 도식

```text
[IPv6 고정 헤더 (40 Byte, 정확히 8개 필드)]
┌────────┬───────────────┬───────────────────────────────┐
│Version │ Traffic Class │          Flow Label           │  4B
│ (4bit) │    (8bit)     │           (20bit)             │
├────────┴───────────────┼───────────────┬───────────────┤
│     Payload Length     │  Next Header  │   Hop Limit   │  4B
│        (16bit)         │    (8bit)     │    (8bit)     │
├────────────────────────┴───────────────┴───────────────┤
│                 Source Address (128bit)                │ 16B
├────────────────────────────────────────────────────────┤
│              Destination Address (128bit)              │ 16B
└────────────────────────────────────────────────────────┘

[고가용성 라우팅·RPKI·회복탄력성 백본 구조]
 [접속 스위치] ══(LACP 802.3ad)══► [L3 게이트웨이: VRRP Active/Standby]
                                            │
                       ┌──────────(BFD < 50ms 장애탐지)──────────┐
                       ▼                                         ▼
              [코어 PE-1: OSPF/IS-IS + SRv6] ══(ECMP/TI-LFA FRR)══ [코어 PE-2]
                       │
                       ├──(eBGP + RPKI ROV 검증: Valid/Invalid/Unknown)──► [외부 AS / ISP]
                       └──(NAT64/DNS64 or DS-Lite)──────────────────────► [레거시 IPv4 망]
```

## 4. 상세 전개

### 4.1 IGP (OSPF/IS-IS) vs EGP (BGP) 비교

| 구분 | OSPF / IS-IS (IGP) | BGP-4 (EGP, RFC 4271) |
| :--- | :--- | :--- |
| **적용 범위 / 알고리즘** | 단일 AS 내부 / Link-State (Dijkstra SPF) | AS 간 연결 / Path-Vector (정책 기반) |
| **전송 / 동작 계층** | OSPF: IP 프로토콜 89 / IS-IS: L2(CLNS) 직동작 | TCP 포트 179 (신뢰 전송, 증분 업데이트) |
| **메트릭 / 경로선택** | Cost(대역폭 반비례) / Area(OSPF) vs Level(IS-IS) | Weight → Local_Pref → AS_Path → Origin → MED 등 |
| **확장성 / 용도** | 수천 노드 이하, 빠른 수렴, IPv6(OSPFv3/IS-IS) | 인터넷 전체(100만+ 프리픽스), Multi-AS 정책 제어 |

- **RPKI(Resource Public Key Infrastructure, RFC 6811/8210)**:
  - **ROA(Route Origin Authorization)**: IP 주소 보유자가 "어떤 AS가 해당 프리픽스를 광고할 권한이 있는지(Origin AS, Prefix, MaxLength)" 전자서명 등록.
  - **ROV(Route Origin Validation)**: 라우터가 BGP 경로 수신 시 ROA 캐시(RTR 프로토콜)와 대조해 **Valid(수락) / Invalid(드롭·하이재킹 차단) / Unknown(정책 판단)** 판정.

### 4.2 IPv6 주소 체계·SLAAC/NDP 및 전환 기법

- **SLAAC & NDP (ICMPv6 기반)**: ARP·DHCP 없이 라우터 광고(**RA**)와 **RS/NS/NA** 메시지로 IPv6 주소를 자동 구성하며, **DAD(Duplicate Address Detection)**로 주소 중복 검증. (보안: RA-Guard 필수)
- **IPv4 → IPv6 전환 기술 비교**:

| 전환 기술 | 동작 방식 | 장점 | 한계 / 적용 환경 |
| :--- | :--- | :--- | :--- |
| **Dual-Stack** | 장비·호스트에 IPv4/IPv6 동시 탑재 | 호환성 최고, 점진적 전환 표준 | IPv4 주소 계속 소모, 운영 이중화 |
| **DS-Lite** (RFC 6333) | IPv6 액세스망 + ISP CGNAT(AFTR)로 IPv4 터널링 | 가입자 단 IPv4 주소 불필요 | AFTR 중앙 병목·포트 고갈 관리 필요 |
| **NAT64 / DNS64** | IPv6 전용 클라이언트가 AAAA 없는 IPv4 서버 접속 시 DNS 합성(64:ff9b::/96) 및 변환 | IPv6-Only 망(모바일/데이터센터) 구현 | 리터럴 IPv4 호출·일부 앱 ALG 제약 |
| **6rd / 6to4 터널링** | 기존 IPv4 인프라 위 IPv6 패킷 캡슐화 | 코어 장비 교체 최소화 | MTU 감소(단편화 위험), 오버헤드 |

### 4.3 네트워크 회복탄력성 핵심 기술 계층

| 기술 | 계층 | 핵심 역할 | 수렴/절체 목표 |
| :--- | :---: | :--- | :---: |
| **LACP (IEEE 802.3ad)** | L2 | 다중 물리 링크 묶음(대역폭 합산 + 링크 단절 절체) | 수백 ms ~ 1s |
| **VRRP (RFC 5798/9568)** | L2/L3 | 가상 게이트웨이 IP 이중화 (Active/Standby) | 기본 ~3s (BFD 연동 시 ms) |
| **BFD (RFC 5880)** | L2/L3 | 경량 헬로 패킷으로 초고속 장애 탐지, OSPF/BGP/VRRP 통보 | **10~50 ms** |
| **ECMP** | L3 | 동일 비용 다중 경로로 트래픽 해시 분산 | 실시간 분산 |
| **FRR / TI-LFA** | L3/MPLS/SR | 사전 계산된 백업 경로로 장애 즉시 로컬 우회 | **< 50 ms** |
| **SRv6 (RFC 8986)** | L3/Overlay | IPv6 **SRH(Segment Routing Header)**로 상태(State) 없는 경로 제어·SFC | < 50 ms (TI-LFA) |

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **BGP 경로 하이재킹·Route Leak** | BGP 본연의 신뢰 기반 설계로 허위 프리픽스 전파 | **RPKI(ROA/ROV)** 배포 및 Invalid 드롭, `Max-Prefix` 제한, **MANRS** 준수 |
| **IPv6 NDP/RA 스푸핑·확장헤더 공격** | 악성 RA 주입, 다중 확장헤더로 방화벽 검사 우회 | 스위치 **RA-Guard·SEND**, 불필요 확장헤더 필터링 및 IPv6 보안 정책 동등 적용 |
| **VRRP/LACP 비대칭·스플릿 브레인** | 컨트롤 플레인 단절 시 양측 Active 선출로 ARP/패킷 유실 | BFD 연동 Fast Failover, Dual-Active Detection(DAD) 링크 별도 구성 |
| **SRv6 헤더 오버헤드(MTU 초과)** | SID 목록(128bit×N) 증가로 패킷 오버헤드 및 하드웨어 파싱 부담 | **uSID(Micro-SID)** 압축 기술 적용, 백본 점보프레임(MTU 9000+) 표준화 |

## 6. 답안 차별화 포인트

- **IPv6 헤더 "8개 필드·40바이트 고정·체크섬 제거" 정확 명시**: IPv4(가변 20~60B, 12필드, 체크섬·단편화 포함) 대비 라우터 ASIC 처리 성능이 향상되고 **Fragmentation을 송신 단말로 이관(Path MTU Discovery)**한 설계 철학을 대비한다.
- **SRv6의 Stateless 트래픽 엔지니어링**: 기존 RSVP-TE/LDP처럼 중간 노드에 상태를 유지하지 않고, 패킷 내 SRH에 경로 지시(SID List)를 담아 **TI-LFA(<50ms)**와 **네트워크 슬라이싱(Flex-Algo)**을 동시 구현할 수 있음을 강조한다.
- **RPKI "Valid/Invalid/Unknown" 3상태 처리 실무**: 초기 도입 시 미등록(Unknown) 프리픽스를 드롭하면 정상 트래픽까지 차단되므로, **Invalid만 드롭하고 Unknown은 허용(모니터링 병행)**하는 표준 단계적 적용 원칙을 제시한다.

## 7. 결론

대규모 백본망의 회복탄력성은 OSPF/IS-IS·BGP의 정합성, IPv6의 간결한 포워딩과 전환 안정성, BFD·FRR·SRv6의 ms급 우회, 그리고 RPKI의 경로 검증이 맞물릴 때 완성된다. 기업·기관은 Dual-Stack에서 NAT64/IPv6-Only로 점진 전환하는 동시에, RPKI ROV Invalid 차단과 BFD+TI-LFA 기반 50ms 미만 복구 체계를 표준 설계 지표로 반영해야 한다.

## 연계 서브노트

- [라우팅 프로토콜 분류 및 알고리즘]({{< relref "/docs/subnotes/05_Networks/routing-protocol" >}})
- [IPv6 헤더구조와 IPv4 전환 방안]({{< relref "/docs/subnotes/05_Networks/ipv6" >}})
- [서버·네트워크 이중화 실무 (L4/SW/공공망 사례)]({{< relref "/docs/subnotes/04_ComputerSystems/server-network-redundancy" >}})
