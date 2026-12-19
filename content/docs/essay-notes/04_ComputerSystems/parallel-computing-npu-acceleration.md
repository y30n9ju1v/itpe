---
title: "병렬컴퓨팅·GPU/NPU 가속"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "병렬컴퓨팅·GPU/NPU 가속"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/04_ComputerSystems/parallel-computing-npu", "/docs/subnotes/04_ComputerSystems/hbm-cxl-pim", "/docs/subnotes/04_ComputerSystems/pollacks-rule-multicore"]
---

# 병렬컴퓨팅·GPU/NPU 가속

> **출제 포인트**: AI 워크로드를 위한 병렬처리 구조와 전용가속기의 성능 향상 방안을 설명하라

## 1. 답안 개요

**정의**: 병렬컴퓨팅은 작업·데이터를 동시 처리하고 GPU·NPU 등 가속기는 행렬연산과 데이터 이동을 특화해 처리량과 전력효율을 높인다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 병렬성, 가속기 | 0.8p |
| III. 적용·운영 | 메모리, 평가 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [병렬성] → [가속기] → [메모리] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 병렬성 | Task·Data·Pipeline |
| 2. 가속기 | SIMD/SIMT·Tensor Core·NPU |
| 3. 메모리 | HBM·CXL·PIM·대역폭 |
| 4. 평가 | Throughput·Latency·Utilization·Watt |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 통신 병목 | 분할·Overlap·Topology |
| 메모리 Wall | 압축·재사용·근접연산 |
| 종속성 | 표준 Runtime·이식 계층 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

가속 성능은 연산량보다 데이터 이동과 병렬 효율을 함께 최적화할 때 실현된다.

## 연계 서브노트

- [parallel-computing-npu]({{< relref "/docs/subnotes/04_ComputerSystems/parallel-computing-npu" >}})
- [hbm-cxl-pim]({{< relref "/docs/subnotes/04_ComputerSystems/hbm-cxl-pim" >}})
- [pollacks-rule-multicore]({{< relref "/docs/subnotes/04_ComputerSystems/pollacks-rule-multicore" >}})
