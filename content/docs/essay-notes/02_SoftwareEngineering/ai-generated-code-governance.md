---
title: "AI 생성 코드·오픈소스 거버넌스"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "AI 생성 코드·오픈소스 거버넌스"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/ai-generated-code-license-risk", "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom", "/docs/subnotes/02_SoftwareEngineering/ai-sw-testing"]
---

# AI 생성 코드·오픈소스 거버넌스

> **출제 포인트**: 생성형 AI 개발생산성을 활용하면서 보안·품질·라이선스·책임 위험을 어떻게 통제할 것인가

## 1. 답안 개요

**정의**: AI 생성 코드 거버넌스는 코드 생성·검토·검증·출처·사용권·운영책임 기준을 정해 AI 보조개발의 위험을 관리하는 체계이다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 정책, 품질 | 0.8p |
| III. 적용·운영 | 보안, 라이선스 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [정책] → [품질] → [보안] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 정책 | 허용도구·데이터 입력금지·코드 소유권·책임 |
| 2. 품질 | Human Review·테스트·정적분석·성능검증 |
| 3. 보안 | 비밀·취약패턴·의존성·Prompt/Model 공급망 |
| 4. 라이선스 | 유사코드·저작권·SBOM·고지의무 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 무검토 병합 | 보호브랜치·필수 리뷰·품질게이트 |
| 기밀 유출 | 승인 모델·DLP·입력정책 |
| 출처 불명 | 생성기록·SCA·SBOM·법무 예외 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

AI가 코드를 생성해도 품질과 법적 책임은 조직에 남으므로 기존 SDLC 통제에 AI 특유의 출처·데이터·모델 위험을 추가해야 한다.

## 연계 서브노트

- [ai-generated-code-license-risk]({{< relref "/docs/subnotes/02_SoftwareEngineering/ai-generated-code-license-risk" >}})
- [opensource-license-sbom]({{< relref "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom" >}})
- [ai-sw-testing]({{< relref "/docs/subnotes/02_SoftwareEngineering/ai-sw-testing" >}})
