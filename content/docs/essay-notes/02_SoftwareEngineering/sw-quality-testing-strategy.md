---
title: "SW 품질보증·테스트 통합 전략"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "SQA", "테스트", "품질모델", "ShiftLeft"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/sw-testing-fundamentals", "/docs/subnotes/02_SoftwareEngineering/iso-25010", "/docs/subnotes/02_SoftwareEngineering/sw-quality-assurance-inspection"]
---

# SW 품질보증·테스트 통합 전략

> **출제 포인트**: 품질을 테스트 조직의 사후 검출이 아니라 요구·설계·코드·운영 전 과정의 예방 활동으로 제시한다.

## 1. 답안 개요

**정의**: SW 품질보증은 품질 목표·표준·프로세스를 수립하고 검토·테스트·측정·개선을 통해 제품과 프로세스가 요구수준을 충족하도록 보증하는 활동이다.

## 2. 품질 내재화 구조

```text
요구 → 설계 → 구현 → 통합 → 배포 → 운영
 품질속성  ATAM   리뷰/SAST  자동테스트  품질게이트  SLI/SLO
    └────── 결함 예방·조기 제거·피드백 ──────┘
```

## 3. 답안 목차

| 구간 | 핵심 내용 |
| :--- | :--- |
| 품질계획 | 이해관계자 품질속성·측정기준·수용기준 |
| 정적 검증 | 요구검토·인스펙션·정적분석·아키텍처 평가 |
| 동적 테스트 | 단위·통합·시스템·인수, 기능·비기능 |
| 자동화 | Test Pyramid, CI 품질게이트, 회귀테스트 |
| 운영품질 | 관측성, SLO, 결함 피드백, 지속개선 |

## 4. 테스트 전략

- 위험 기반으로 업무영향×발생가능성에 따라 자원 우선 배분
- 단위 테스트 다수, 서비스/통합 테스트 선별, E2E 최소화
- 성능·보안·복구·접근성 등 비기능 요구를 초기 명세
- 테스트 데이터의 대표성·개인정보·재현성 확보
- 결함제거효율(DRE), Escape Rate, 커버리지, MTTR 공동 관리

## 5. 주요 문제와 개선

| 문제 | 개선 |
| :--- | :--- |
| 요구의 비검증성 | Given-When-Then·수용기준 정량화 |
| 테스트 후반 집중 | Shift-Left+운영 Shift-Right |
| 자동화 취약성 | 테스트 격리·결정성·Flaky Test 관리 |
| 커버리지 맹신 | 위험·변이테스트·결함유형과 결합 |
| 개발-품질 책임 분리 | Quality Engineering·공동 KPI |

## 6. 결론

품질은 결함 수가 아니라 사용자 가치와 위험 관점에서 정의해야 한다. 예방 중심의 정적 검증, 위험 기반 동적 테스트, 운영 피드백을 하나의 품질 폐루프로 연결하는 것이 핵심이다.

## 연계 서브노트

- [SW 테스팅 기본]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-testing-fundamentals" >}})
- [ISO/IEC 25010]({{< relref "/docs/subnotes/02_SoftwareEngineering/iso-25010" >}})
