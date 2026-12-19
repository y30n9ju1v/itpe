---
title: "IBN·ZSM 자율 네트워크 운영"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "IBN", "ZSM", "AIOps", "폐루프자동화"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/05_Networks/zsm-ibn-autonomous-network", "/docs/subnotes/05_Networks/sdn-nfv-architecture"]
---

# IBN·ZSM 자율 네트워크 운영

> **출제 포인트**: 자연어 의도를 바로 장비에 적용하는 것이 아니라 번역·검증·보증·폐루프 제어 단계를 거친다는 점을 설명한다.

## 1. 답안 개요

**정의**: IBN은 비즈니스 의도를 네트워크 정책으로 번역·검증·배포·보증하는 운영 방식이며, ZSM은 서비스 전 도메인의 관리와 오케스트레이션을 폐루프로 자동화하는 체계이다.

## 2. 폐루프 구조

```text
Intent → Translate → Validate → Orchestrate → Enforce
  ↑                                             ↓
  └──── Analyze/AI ← Observe/Telemetry ← Assure ┘
             Human Guardrail·Policy·Audit
```

## 3. 권장 목차

1. 복잡성·동적 서비스·운영인력 한계
2. IBN의 의도 변환·활성화·보증
3. ZSM의 도메인·E2E 폐루프 구조
4. AI/ML·Telemetry·Digital Twin 적용
5. 안전한 자동화 성숙도 로드맵

## 4. 핵심 구성요소

| 구성 | 역할 |
| :--- | :--- |
| Intent Model | 목표·제약·SLA의 선언적 표현 |
| Knowledge/Context | 토폴로지·정책·서비스 상태 |
| Analytics/AI | 이상탐지·원인추론·예측 |
| Orchestrator | 도메인 간 자원·서비스 조정 |
| Assurance | 의도 충족 검증·드리프트 탐지 |

## 5. 도입 로드맵

1. 수작업 표준화와 Telemetry 품질 확보
2. 권고형 분석·티켓 자동화
3. 제한된 Runbook 자동복구
4. 정책범위 내 폐루프 제어
5. 다중 도메인 E2E 자율운영

변경 영향 예측, 사전 시뮬레이션, 승인 임계치, 자동 롤백, 감사로그를 Guardrail로 둔다.

## 6. 결론

자율 네트워크는 무인 운영이 아니라 명시적 의도와 안전경계 안에서 반복 업무를 자동화하는 것이다. 데이터 품질과 검증 가능한 정책이 AI 모델보다 선행되어야 한다.

## 연계 서브노트

- [IBN·ZSM]({{< relref "/docs/subnotes/05_Networks/zsm-ibn-autonomous-network" >}})
- [SDN·NFV]({{< relref "/docs/subnotes/05_Networks/sdn-nfv-architecture" >}})
