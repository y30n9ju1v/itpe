---
title: "CPU 파이프라인·캐시·성능"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "CPU 파이프라인·캐시·성능"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/04_ComputerSystems/pipeline-hazard", "/docs/subnotes/04_ComputerSystems/cache-coherence", "/docs/subnotes/04_ComputerSystems/memory-hierarchy-wall"]
---

# CPU 파이프라인·캐시·성능

> **출제 포인트**: 명령어 병렬성과 메모리 계층을 중심으로 CPU 성능향상 원리와 한계를 설명하라

## 1. 답안 개요

**정의**: CPU 성능은 파이프라인으로 명령 처리량을 높이고 캐시로 메모리 지연을 은닉하며 병목을 균형화해 개선한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 처리, 위험 | 0.8p |
| III. 적용·운영 | 메모리, 멀티코어 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [처리] → [위험] → [메모리] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 처리 | Pipeline·ILP·CPI |
| 2. 위험 | Data·Control·Structural Hazard |
| 3. 메모리 | Cache·Locality·AMAT |
| 4. 멀티코어 | Coherence·Consistency·확장성 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 분기 손실 | 예측·Speculation |
| Cache Miss | 계층·Prefetch·배치 |
| 일관성 비용 | 프로토콜·NUMA 최적화 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

성능은 클록 하나가 아니라 CPI·캐시 실패·병렬성의 균형으로 설명해야 한다.

## 연계 서브노트

- [pipeline-hazard]({{< relref "/docs/subnotes/04_ComputerSystems/pipeline-hazard" >}})
- [cache-coherence]({{< relref "/docs/subnotes/04_ComputerSystems/cache-coherence" >}})
- [memory-hierarchy-wall]({{< relref "/docs/subnotes/04_ComputerSystems/memory-hierarchy-wall" >}})
