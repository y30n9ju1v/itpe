---
title: "블록체인·Web3·CBDC"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "블록체인·Web3·CBDC"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/08_EmergingTech/blockchain-consensus", "/docs/subnotes/08_EmergingTech/web3-decentralized-web", "/docs/subnotes/04_ComputerSystems/cbdc"]
---

# 블록체인·Web3·CBDC

> **출제 포인트**: 분산원장과 Web3 및 CBDC의 구조·신뢰모델·적용기준을 비교 논하라

## 1. 답안 개요

**정의**: 분산원장은 합의와 암호로 다수 참여자의 공유상태를 유지하며 Web3와 CBDC는 각각 탈중앙 서비스와 공공 디지털화폐에 이를 응용한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 원장, 합의 | 0.8p |
| III. 적용·운영 | 응용, CBDC | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [원장] → [합의] → [응용] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 원장 | Block·Hash·Merkle·Node |
| 2. 합의 | PoW·PoS·BFT |
| 3. 응용 | Smart Contract·DID·Token |
| 4. CBDC | 발행구조·중개·프라이버시 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 확장성 | L2·Sharding·권한형 |
| 계약 취약점 | 검증·감사·업그레이드 |
| 프라이버시 | 선택적 공개·정책통제 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

탈중앙화가 목적이 아니라 참여자 간 신뢰비용과 공공통제 요구에 맞는 구조를 선택해야 한다.

## 연계 서브노트

- [blockchain-consensus]({{< relref "/docs/subnotes/08_EmergingTech/blockchain-consensus" >}})
- [web3-decentralized-web]({{< relref "/docs/subnotes/08_EmergingTech/web3-decentralized-web" >}})
- [cbdc]({{< relref "/docs/subnotes/04_ComputerSystems/cbdc" >}})
