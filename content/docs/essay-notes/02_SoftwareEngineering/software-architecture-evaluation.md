---
title: "SW 아키텍처 설계·ATAM 평가"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "SW 아키텍처 설계·ATAM 평가"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/sw-architecture-styles", "/docs/subnotes/02_SoftwareEngineering/information-hiding", "/docs/subnotes/02_SoftwareEngineering/ta-aa-architect"]
---

# SW 아키텍처 설계·ATAM 평가

> **출제 포인트**: 품질속성 간 트레이드오프를 어떻게 구조화하고 아키텍처 위험을 조기에 검증할 것인가

## 1. 답안 개요

**정의**: SW 아키텍처는 시스템의 주요 구성요소·관계·원칙이며, ATAM은 시나리오를 통해 품질속성의 민감점·트레이드오프·위험을 평가한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 요구, 설계 | 0.8p |
| III. 적용·운영 | 평가, 거버넌스 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [요구] → [설계] → [평가] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 요구 | 이해관계자·Business Driver·품질속성 시나리오 |
| 2. 설계 | 스타일·패턴·모듈화·정보은닉·ADR |
| 3. 평가 | Utility Tree·민감점·트레이드오프점·위험 |
| 4. 거버넌스 | Architecture Review·Fitness Function·진화 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 기능 중심 설계 | 측정 가능한 품질속성 시나리오 |
| Big Design Upfront | 점진 설계와 ADR |
| 평가 후 미추적 | 위험 Backlog와 Fitness Function |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

아키텍처 품질은 도식의 완성도가 아니라 중요한 품질속성의 선택 근거와 지속 검증 가능성으로 판단해야 한다.

## 연계 서브노트

- [sw-architecture-styles]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-architecture-styles" >}})
- [information-hiding]({{< relref "/docs/subnotes/02_SoftwareEngineering/information-hiding" >}})
- [ta-aa-architect]({{< relref "/docs/subnotes/02_SoftwareEngineering/ta-aa-architect" >}})
