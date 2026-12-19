---
title: "Agile·DevOps·SRE·플랫폼 엔지니어링"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "Agile·DevOps·SRE·플랫폼 엔지니어링"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/agile-sw-development", "/docs/subnotes/02_SoftwareEngineering/devops-sre-platform", "/docs/subnotes/02_SoftwareEngineering/observability-logs-metrics-traces"]
---

# Agile·DevOps·SRE·플랫폼 엔지니어링

> **출제 포인트**: 개발속도와 운영신뢰성을 조직·자동화·플랫폼 관점에서 어떻게 양립할 것인가

## 1. 답안 개요

**정의**: Agile·DevOps·SRE·플랫폼 엔지니어링은 고객 피드백, 개발운영 협업, 신뢰성 공학, 셀프서비스 플랫폼을 연결해 빠르고 안정적인 가치흐름을 만드는 접근이다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 흐름, 신뢰성 | 0.8p |
| III. 적용·운영 | 관측성, 플랫폼 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [흐름] → [신뢰성] → [관측성] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 흐름 | 작은 배치·WIP 제한·CI/CD·빠른 피드백 |
| 2. 신뢰성 | SLI/SLO·오류예산·Toil·Postmortem |
| 3. 관측성 | 로그·메트릭·트레이스와 서비스 의존성 |
| 4. 플랫폼 | IDP·Golden Path·셀프서비스·DevEx |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 속도만 강조 | 오류예산으로 기능·신뢰성 균형 |
| 도구 난립 | 가치흐름과 표준 플랫폼 |
| 인지부하 증가 | 팀 토폴로지와 Golden Path |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

빠른 배포와 높은 신뢰성은 상충하지 않으며, 측정 가능한 SLO와 개발자 경험을 제공하는 플랫폼이 두 목표를 연결한다.

## 연계 서브노트

- [agile-sw-development]({{< relref "/docs/subnotes/02_SoftwareEngineering/agile-sw-development" >}})
- [devops-sre-platform]({{< relref "/docs/subnotes/02_SoftwareEngineering/devops-sre-platform" >}})
- [observability-logs-metrics-traces]({{< relref "/docs/subnotes/02_SoftwareEngineering/observability-logs-metrics-traces" >}})
