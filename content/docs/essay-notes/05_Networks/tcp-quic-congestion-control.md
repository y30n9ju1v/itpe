---
title: "TCP·QUIC·혼잡제어"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "TCP·QUIC·혼잡제어"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/05_Networks/transport-tcp-udp-sctp", "/docs/subnotes/05_Networks/sliding-window-congestion", "/docs/subnotes/05_Networks/http-quic"]
---

# TCP·QUIC·혼잡제어

> **출제 포인트**: 신뢰성 전송과 혼잡제어의 원리 및 QUIC의 개선점을 비교 설명하라

## 1. 답안 개요

**정의**: 전송계층은 순서·재전송·흐름 및 혼잡제어를 제공하며 QUIC은 UDP 위에서 보안과 스트림 다중화를 통합한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 신뢰성, 제어 | 0.8p |
| III. 적용·운영 | 혼잡, QUIC | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [신뢰성] → [제어] → [혼잡] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 신뢰성 | Sequence·ACK·ARQ |
| 2. 제어 | Sliding Window·Flow Control |
| 3. 혼잡 | Slow Start·AIMD·CUBIC/BBR |
| 4. QUIC | TLS 1.3·0-RTT·Stream 격리 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 혼잡 붕괴 | 종단 혼잡제어·AQM |
| HOL Blocking | 독립 Stream·QUIC |
| 0-RTT Replay | 멱등 요청·정책 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

전송 프로토콜 선택은 지연·손실·보안·중간장비 환경을 종합해 결정해야 한다.

## 연계 서브노트

- [transport-tcp-udp-sctp]({{< relref "/docs/subnotes/05_Networks/transport-tcp-udp-sctp" >}})
- [sliding-window-congestion]({{< relref "/docs/subnotes/05_Networks/sliding-window-congestion" >}})
- [http-quic]({{< relref "/docs/subnotes/05_Networks/http-quic" >}})
