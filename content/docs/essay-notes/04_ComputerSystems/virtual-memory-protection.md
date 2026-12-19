---
title: "가상메모리·메모리 보호"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "가상메모리·메모리 보호"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/04_ComputerSystems/mmu-virtual-memory", "/docs/subnotes/04_ComputerSystems/segmentation-fault-memory-protection", "/docs/subnotes/04_ComputerSystems/memory-areas-dynamic-allocation"]
---

# 가상메모리·메모리 보호

> **출제 포인트**: 가상메모리의 주소변환과 페이지 교체, 보호 메커니즘을 설명하라

## 1. 답안 개요

**정의**: 가상메모리는 논리주소를 물리주소에 매핑해 격리와 큰 주소공간을 제공하고 요구 페이징으로 제한된 메모리를 효율화한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 변환, 할당 | 0.8p |
| III. 적용·운영 | 교체, 보호 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [변환] → [할당] → [교체] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 변환 | MMU·Page Table·TLB |
| 2. 할당 | Demand Paging·Frame |
| 3. 교체 | LRU·Clock·Working Set |
| 4. 보호 | 권한 Bit·Ring·Segfault |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| Thrashing | Working Set·부하제어 |
| 단편화 | Paging·Allocator 개선 |
| 메모리 침해 | NX·ASLR·경계검사 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

가상메모리는 용량 확장뿐 아니라 프로세스 격리와 보호를 제공하는 핵심 추상화다.

## 연계 서브노트

- [mmu-virtual-memory]({{< relref "/docs/subnotes/04_ComputerSystems/mmu-virtual-memory" >}})
- [segmentation-fault-memory-protection]({{< relref "/docs/subnotes/04_ComputerSystems/segmentation-fault-memory-protection" >}})
- [memory-areas-dynamic-allocation]({{< relref "/docs/subnotes/04_ComputerSystems/memory-areas-dynamic-allocation" >}})
