---
title: "SW 비용산정·공수·용량계획"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "SW 비용산정·공수·용량계획"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/sw-cost-estimation", "/docs/subnotes/02_SoftwareEngineering/agile-estimation", "/docs/subnotes/02_SoftwareEngineering/hw-capacity-planning"]
---

# SW 비용산정·공수·용량계획

> **출제 포인트**: 불확실한 초기 요구에서 비용·일정·자원·인프라 규모를 어떻게 합리적으로 추정할 것인가

## 1. 답안 개요

**정의**: SW 추정은 규모·생산성·복잡도·위험을 바탕으로 공수·기간·비용과 운영 용량을 예측하고 진행 중 실적으로 보정하는 활동이다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 규모, 산정 | 0.8p |
| III. 적용·운영 | 일정, 용량 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [규모] → [산정] → [일정] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 규모 | FP·Story Point·Use Case·기능/비기능 범위 |
| 2. 산정 | COCOMO·유사/상향식·3점추정·생산성 |
| 3. 일정 | 의존성·Critical Path·팀 속도·버퍼 |
| 4. 용량 | TPS·동시사용자·성장률·N+1·부하시험 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 단일값 확정 | 범위와 신뢰구간 제시 |
| 낙관 편향 | Reference Class·위험예비비 |
| 초기 추정 고정 | Rolling Wave 재추정 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

추정은 약속이 아니라 현재 정보에 기반한 확률적 예측이며, 가정과 오차범위를 공개하고 실적으로 지속 갱신해야 한다.

## 연계 서브노트

- [sw-cost-estimation]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-cost-estimation" >}})
- [agile-estimation]({{< relref "/docs/subnotes/02_SoftwareEngineering/agile-estimation" >}})
- [hw-capacity-planning]({{< relref "/docs/subnotes/02_SoftwareEngineering/hw-capacity-planning" >}})
