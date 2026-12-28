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

## 1. 개요 및 3페이지 목차

- **정의**: IP 백본에서 라우팅(OSPF/IS-IS·BGP), IPv6 포워딩, ms 절체(BFD·FRR·SRv6·VRRP/LACP), 경로 검증(RPKI)을 통합한 고가용성 아키텍처.
- **핵심 논지**: `40B IPv6 전환 → BFD+FRR/ECMP/SRv6(50ms↓) → RPKI(ROA/ROV)` 3계층 회복탄력성이 필수.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 주소 고갈·장애 파급·BGP 하이재킹 | 0.4p |
| II. 라우팅·RPKI | OSPF/IS-IS vs BGP, RPKI(ROA/ROV) | 0.8p |
| III. IPv6·전환 | 40B 8필드, SLAAC/NDP, Dual-Stack·NAT64 | 0.8p |
| IV. 회복탄력성·쟁점 | VRRP/LACP/BFD/FRR/SRv6, 보안·MTU 개선 | 0.8p |
| V. 결론 | IPv6·SRv6·RPKI 단계적 도입 로드맵 | 0.2p |

## 2. 핵심 도식

```text
[IPv6 40B(8필드)] Ver(4b)|TC(8b)|Flow(20b)|Len(16b)|NextHdr(8b)|Hop(8b)|Src(16B)|Dst(16B)
[백본] [SW]=(LACP)=▶[VRRP]─(BFD<50ms)─▶[PE1:OSPF/IS-IS+SRv6]=(ECMP/TI-LFA)=[PE2]
                                         ├(eBGP+RPKI ROV)─▶[외부AS]  └(NAT64/DS-Lite)─▶[IPv4]
```

## 3. 핵심 전개

### 3.1 IGP/EGP 및 RPKI 검증

- **IGP**: 단일 AS, Link-State(Dijkstra), Cost. OSPF(IP 89·Area) vs IS-IS(L2·Level).
- **EGP(BGP-4, RFC 4271)**: AS 간 Path-Vector(TCP 179), `Weight→Local_Pref→AS_Path→Origin→MED`.
- **RPKI(RFC 6811/8210)**: **ROA**(AS·Prefix·MaxLength 서명) + **ROV**(RTR 대조 → `Valid`/`Invalid` 드롭/`Unknown`).

### 3.2 IPv6 전환 및 회복탄력성 계층

- **IPv6**: ICMPv6 `RS/RA/NS/NA` SLAAC·`DAD`(`RA-Guard` 필수). 전환: **Dual-Stack**·**DS-Lite**(AFTR)·**NAT64/DNS64**(`64:ff9b::/96`).

| 기술 | 계층 | 핵심 역할 | 절체 목표 |
| :--- | :---: | :--- | :---: |
| **LACP / VRRP** | L2/L3 | 링크 집계(802.3ad) / 가상 게이트웨이 이중화 | 수백ms / ~3s(BFD ms) |
| **BFD / ECMP** | L2/L3 | 고속 탐지(RFC 5880) / 동일비용 분산 | **10~50 ms** / 실시간 |
| **TI-LFA / SRv6** | L3/SR | 사전계산 우회 / **SRH** Stateless TE(RFC 8986) | **< 50 ms** |

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **BGP 하이재킹·Leak** | 신뢰 기반 허위 프리픽스 전파 | **RPKI** Invalid 드롭, `Max-Prefix`, **MANRS** |
| **NDP 스푸핑·스플릿 브레인** | 악성 RA·컨트롤 단절 양측 Active | **RA-Guard·SEND**, BFD·Dual-Active Detection |
| **SRv6 MTU 오버헤드** | 128b SID 증가·파싱 부담 | **uSID** 압축, 백본 점보프레임(MTU 9000+) |

## 5. 차별화 및 결론

- **차별화**: ① IPv6 **40B·8필드·체크섬 제거** 및 단편화 단말 이관(PMTUD) 대비 ② SRv6 Stateless TE로 **TI-LFA(<50ms)**·**Flex-Algo** 동시 구현 ③ RPKI **Invalid만 드롭·Unknown 허용** 단계 원칙 제시.
- **결론**: Dual-Stack→NAT64 전환, RPKI Invalid 차단, BFD+TI-LFA 50ms 미만 복구를 백본 표준으로 정착해야 한다.

## 연계 서브노트

- [라우팅 프로토콜 분류 및 알고리즘]({{< relref "/docs/subnotes/05_Networks/routing-protocol" >}})
- [IPv6 헤더구조와 IPv4 전환 방안]({{< relref "/docs/subnotes/05_Networks/ipv6" >}})
- [서버·네트워크 이중화 실무 (L4/SW/공공망 사례)]({{< relref "/docs/subnotes/04_ComputerSystems/server-network-redundancy" >}})
