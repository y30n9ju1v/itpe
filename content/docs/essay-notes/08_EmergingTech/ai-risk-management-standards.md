---
title: "AI 위험관리 표준 통합 적용"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "NISTAIRMF", "ISO42001", "AIMS", "AI위험"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/08_EmergingTech/ai-risk-governance-standards", "/docs/subnotes/08_EmergingTech/ai-impact-assessment"]
---

# AI 위험관리 표준 통합 적용

> **출제 포인트**: NIST AI RMF의 위험관리 기능과 ISO/IEC 42001의 경영시스템을 상호보완적으로 연결한다.

## 1. 답안 개요

**정의**: AI 위험관리는 AI가 개인·조직·사회에 미치는 보안·프라이버시·공정성·안전·책임 위험을 식별·측정·처리·감시하는 전 생명주기 활동이다.

## 2. 통합 매핑

```text
ISO/IEC 42001 AIMS: Context → Leadership → Plan → Support → Operate → Evaluate → Improve
                              ↕
NIST AI RMF:             GOVERN → MAP → MEASURE → MANAGE
                              ↕
AI Lifecycle:          Design → Data → Build → Validate → Deploy → Monitor
```

## 3. 권장 목차

1. AI 고유 위험과 관리 필요성
2. NIST AI RMF 4기능
3. ISO/IEC 42001 AIMS 구조
4. 영향평가·통제·증적의 통합 적용
5. 성숙도 로드맵과 KPI

## 4. 기능별 실행

| 기능 | 핵심 질문 | 실행 산출물 |
| :--- | :--- | :--- |
| GOVERN | 누가 책임지고 어떤 위험을 수용하는가 | 정책·RACI·위험선호 |
| MAP | 맥락·이해관계자·영향은 무엇인가 | 사용사례·영향평가 |
| MEASURE | 위험을 어떻게 시험·측정하는가 | 성능·편향·강건성 평가 |
| MANAGE | 무엇을 완화·수용·중단할 것인가 | 처리계획·승인·모니터링 |

## 5. 주요 통제

- AI 시스템·모델·데이터 인벤토리와 위험등급
- 데이터 대표성·권리·계보 및 모델카드
- 독립 검증·Red Team·Human Oversight
- 변경·배포 승인과 운영 드리프트 감시
- 공급자 실사·계약·감사권·사고통보
- 이용자 고지·이의제기·구제 절차

## 6. 결론

ISO 42001은 반복 가능한 경영시스템을, NIST AI RMF는 위험 식별·측정의 실무 언어를 제공한다. 두 체계를 증적 중심으로 연결해 인증 준비가 아닌 실제 위험 감소를 목표로 운영해야 한다.

## 연계 서브노트

- [AI 위험관리 표준]({{< relref "/docs/subnotes/08_EmergingTech/ai-risk-governance-standards" >}})
- [AI 영향평가]({{< relref "/docs/subnotes/08_EmergingTech/ai-impact-assessment" >}})
