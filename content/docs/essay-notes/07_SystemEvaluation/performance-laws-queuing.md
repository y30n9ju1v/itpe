---
title: "성능 법칙·대기행렬·병목분석"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "성능 법칙·대기행렬·병목분석"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/07_SystemEvaluation/littles-amdahl-law", "/docs/subnotes/07_SystemEvaluation/iops-throughput", "/docs/subnotes/04_ComputerSystems/algorithm-complexity-big-o"]
---

# 성능 법칙·대기행렬·병목분석

> **출제 포인트**: Little·Amdahl 법칙과 IOPS 지표를 활용해 시스템 병목을 분석하라

## 1. 답안 개요

**정의**: 성능 법칙은 처리량·체류시간·동시성과 병렬화 한계의 관계를 정량화해 개선 우선순위를 찾는 도구다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 수요, 서비스 | 0.8p |
| III. 적용·운영 | 법칙, 측정 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [수요] → [서비스] → [법칙] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 수요 | Arrival Rate·동시성 |
| 2. 서비스 | Latency·Service Time·Queue |
| 3. 법칙 | Little·Amdahl·Utilization |
| 4. 측정 | IOPS·Throughput·Percentile |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 평균값 의존 | P95/P99·분포 |
| 국소 최적화 | 종단 Critical Path |
| 포화구간 무시 | 부하곡선·Headroom |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

측정값을 법칙과 연결하면 병목과 투자효과를 정량적으로 설명할 수 있다.

## 연계 서브노트

- [littles-amdahl-law]({{< relref "/docs/subnotes/07_SystemEvaluation/littles-amdahl-law" >}})
- [iops-throughput]({{< relref "/docs/subnotes/07_SystemEvaluation/iops-throughput" >}})
- [algorithm-complexity-big-o]({{< relref "/docs/subnotes/04_ComputerSystems/algorithm-complexity-big-o" >}})
