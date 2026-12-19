---
title: "기능안전·V모델·안전성 검증"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "기능안전·V모델·안전성 검증"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/functional-safety-iso26262", "/docs/subnotes/02_SoftwareEngineering/sil-hil-testing", "/docs/subnotes/02_SoftwareEngineering/mcdc-coverage"]
---

# 기능안전·V모델·안전성 검증

> **출제 포인트**: 안전중요 SW의 위험을 요구에서 시험까지 어떻게 추적·검증할 것인가

## 1. 답안 개요

**정의**: 기능안전은 전기·전자 시스템의 오동작으로 인한 위험을 허용 수준으로 낮추기 위해 위험분석·안전요구·체계적 개발·독립 검증을 수행하는 공학 활동이다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 위험분석, 요구 | 0.8p |
| III. 적용·운영 | 개발, 검증 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [위험분석] → [요구] → [개발] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 위험분석 | Hazard·Severity·Exposure·Controllability와 안전등급 |
| 2. 요구 | Safety Goal→기능/기술 안전요구·추적성 |
| 3. 개발 | V모델·독립성·Tool Qualification·Freedom from Interference |
| 4. 검증 | SIL/HIL·Fault Injection·MC/DC·Safety Case |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 문서 준수 편향 | 위험감소 근거 중심 Safety Case |
| 후반 시험 집중 | 모델·SIL·HIL 단계 검증 |
| 변경 영향 누락 | 안전요구 양방향 추적 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

기능안전의 핵심은 시험량이 아니라 위험에서 안전요구와 검증 증거까지 끊김 없는 논리와 독립적 확인을 확보하는 것이다.

## 연계 서브노트

- [functional-safety-iso26262]({{< relref "/docs/subnotes/02_SoftwareEngineering/functional-safety-iso26262" >}})
- [sil-hil-testing]({{< relref "/docs/subnotes/02_SoftwareEngineering/sil-hil-testing" >}})
- [mcdc-coverage]({{< relref "/docs/subnotes/02_SoftwareEngineering/mcdc-coverage" >}})
