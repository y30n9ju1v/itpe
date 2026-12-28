---
title: "요구공학·추적성·변경관리"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "요구공학", "ISO29148", "RTM", "변경관리"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/requirements-engineering", "/docs/subnotes/02_SoftwareEngineering/configuration-management-baseline"]
---

# 요구공학·추적성·변경관리

> **출제 포인트**: ISO/IEC/IEEE 29148 기반의 요구사항 명세·품질 검증(SMART·INVEST·FURPS+)과 3대 기준선·양방향 추적 매트릭스(RTM)·변경통제위원회(CCB)를 연계한 요구공학 전 주기 체계를 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: 요구공학은 이해관계자 요구를 추출·분석·명세·확인하고, 기준선 이후 변경을 추적·통제해 '올바른 시스템(Right System)' 구축을 보장하는 활동이다.
- **핵심 논지**: 요구 결함은 후반 수정 비용이 급증(Boehm 비용곡선)하므로 `ISO/IEC/IEEE 29148(SMART·INVEST·FURPS+) → 3대 기준선 → 양방향 RTM → CCB/과업심의`로 Scope Creep을 차단해야 함.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | Boehm 비용곡선, 요구 개발 4단계·관리 개요 | 0.4p |
| II. 29148·명세 품질 | 구 IEEE 830→29148, FURPS+·SMART·INVEST 비교 | 0.8p |
| III. RTM·기준선·변경관리 | 양방향 추적, 3대 기준선, 검증 4기법·CCB 절차 | 0.9p |
| IV. 쟁점·개선방안 | 모호성·Scope Creep, 수기 RTM, 애자일·공공 계약 조화 | 0.7p |
| V. 결론 | 계약 분쟁 예방·가치 보장형 요구공학 제언 | 0.2p |

## 2. 핵심 도식

```text
[요구 개발: 추출→분석→명세(29148)→확인] ─▶ [3대 기준선: 기능(SRS)→배분(설계)→제품(배포)]
               │                                           │ 변경요청(CR)
               ▼                                           ▼
     [양방향 RTM(목표↔요구↔설계↔코드↔테스트)] ◀─── [CCB / 과업심의위원회]
```

## 3. 핵심 전개

### 3.1 ISO/IEC/IEEE 29148 및 품질 기준 비교

- **ISO/IEC/IEEE 29148 (구 IEEE 830 통합)**: 명확성·완전성·일관성·검증/추적가능성 및 StRS·SyRS·SRS 명세 정의.

| 프레임워크 | 적용 대상 | 핵심 항목 |
| :--- | :--- | :--- |
| **FURPS+** | 기능·비기능 | Functionality·Usability·Reliability·Performance·Supportability + 제약 |
| **SMART** | 정량 명세 | Specific·Measurable·Achievable·Relevant·Time-bound |
| **INVEST** | 애자일 스토리 | Independent·Negotiable·Valuable·Estimable·Small·Testable |

### 3.2 3대 기준선 및 검증(Verification) 4대 기법

- **3대 기준선**: **기능**(SRS 승인) → **배분**(아키텍처·상세설계 승인) → **제품**(인수시험·배포 승인).
- **검증 4기법**: **검사**(정적 검토) · **분석**(용량 모델링) · **시연**(정상 동작 확인) · **시험**(정량 합/불 계측).

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **모호 명세·NFR 누락** | 언어 괴리 / 화면 수 위주 협상 | **BDD(Given-When-Then)**·정량 임계치 + **FURPS+·ISO 25010:2023** 명문화 |
| **Scope Creep·수기 RTM** | 구두 변경 / 엑셀 방치 | **CR + CCB(과업심의위원회)** 승인 + ALM(Jira·Git·Test) ID 자동 연동 |
| **애자일·고정 계약 충돌** | Fixed-Scope vs 변경 백로그 | 핵심 범위 기준선 고정, 세부 기능은 **에픽 내 Swap** 유연화 |

## 5. 차별화 및 결론

- **차별화**: ① 구 IEEE 830을 대체한 **ISO/IEC/IEEE 29148**과 SMART·INVEST·FURPS+ 대비 ② 검증 4기법·3대 기준선을 **SW진흥법 제50조 과업심의위원회**와 결속 ③ LLM은 모호어·누락 NFR 탐지 보조, 기준선·계약 승인은 인간 수행.
- **결론**: 요구공학은 전 주기 가치·범위 수호 체계이며, 29148 명세·자동 RTM·3대 기준선·CCB 통제가 재작업과 계약 분쟁을 근절한다.

## 연계 서브노트

- [요구사항 공학]({{< relref "/docs/subnotes/02_SoftwareEngineering/requirements-engineering" >}})
- [형상관리와 기준선]({{< relref "/docs/subnotes/02_SoftwareEngineering/configuration-management-baseline" >}})
