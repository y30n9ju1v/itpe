---
title: "자율주행·Physical AI 안전"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "자율주행·Physical AI 안전"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/08_EmergingTech/physical-ai-vla", "/docs/subnotes/08_EmergingTech/autonomous-driving-navigation-safety", "/docs/subnotes/02_SoftwareEngineering/functional-safety-iso26262"]
---

# 자율주행·Physical AI 안전

> **출제 포인트**: Physical AI와 자율시스템의 인지·판단·제어 안전성 확보방안을 제시하라

## 1. 답안 개요

**정의**: Physical AI는 센서로 환경을 인지하고 모델이 판단해 물리 행동을 수행하므로 기능안전과 SOTIF, AI 검증을 통합해야 한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 인지, 판단 | 0.8p |
| III. 적용·운영 | 제어, 안전 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [인지] → [판단] → [제어] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 인지 | Sensor Fusion·Localization |
| 2. 판단 | VLA·Planning·불확실성 |
| 3. 제어 | Actuator·Real-time·Fallback |
| 4. 안전 | ODD·SOTIF·Safety Case |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 미지 상황 | Scenario 생성·시뮬레이션 |
| 센서 고장 | 중복·진단·최소위험 |
| 모델 오판 | Confidence·Rule Guard |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

평균 정확도보다 운행영역과 실패 시 안전상태를 명확히 증명해야 한다.

## 연계 서브노트

- [physical-ai-vla]({{< relref "/docs/subnotes/08_EmergingTech/physical-ai-vla" >}})
- [autonomous-driving-navigation-safety]({{< relref "/docs/subnotes/08_EmergingTech/autonomous-driving-navigation-safety" >}})
- [functional-safety-iso26262]({{< relref "/docs/subnotes/02_SoftwareEngineering/functional-safety-iso26262" >}})
