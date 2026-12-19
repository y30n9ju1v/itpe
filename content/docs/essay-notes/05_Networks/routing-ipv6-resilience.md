---
title: "라우팅·IPv6·네트워크 회복탄력성"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "라우팅·IPv6·네트워크 회복탄력성"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/05_Networks/routing-protocol", "/docs/subnotes/05_Networks/ipv6", "/docs/subnotes/04_ComputerSystems/server-network-redundancy"]
---

# 라우팅·IPv6·네트워크 회복탄력성

> **출제 포인트**: IPv6 전환과 동적 라우팅을 기반으로 확장 가능하고 회복탄력적인 네트워크를 설계하라

## 1. 답안 개요

**정의**: 라우팅은 목적지까지 최적 경로를 선택하고 IPv6는 확장된 주소와 자동설정을 제공하며 이중화·수렴으로 장애를 복구한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 주소, 경로 | 0.8p |
| III. 적용·운영 | 전환, 회복 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [주소] → [경로] → [전환] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 주소 | IPv6 Prefix·SLAAC·ND |
| 2. 경로 | IGP·BGP·Metric·Policy |
| 3. 전환 | Dual Stack·Tunneling·Translation |
| 4. 회복 | ECMP·BFD·Fast Reroute |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 전환 복잡성 | 단계적 Dual Stack·IPAM |
| 경로 누출 | Filter·RPKI·검증 |
| 수렴 지연 | BFD·요약·튜닝 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

주소 전환과 라우팅 정책, 장애수렴을 하나의 종단 아키텍처로 관리해야 한다.

## 연계 서브노트

- [routing-protocol]({{< relref "/docs/subnotes/05_Networks/routing-protocol" >}})
- [ipv6]({{< relref "/docs/subnotes/05_Networks/ipv6" >}})
- [server-network-redundancy]({{< relref "/docs/subnotes/04_ComputerSystems/server-network-redundancy" >}})
