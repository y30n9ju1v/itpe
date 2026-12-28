---
title: "AI 위험관리 표준 통합 적용"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "인공지능기본법_2026", "EU_AI_Act_GPAI", "ISO42001_AIRMF", "AI윤리원칙2026"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/08_EmergingTech/ai-risk-governance-standards", "/docs/subnotes/08_EmergingTech/ai-impact-assessment"]
---

# AI 위험관리 표준 통합 적용

> **출제 포인트**: 인공지능기본법(2026.1.22 최초 / 2026.7.21 개정 통합본, 고영향 AI 10대 영역), EU AI Act(GPAI 10²⁵ FLOPs), 2026 AI 윤리원칙(3·7 vs 2020 3·10), ISO/IEC 42001(인증·HLS) vs NIST AI RMF(비인증)를 통합한 다층 AI 위험관리 거버넌스를 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: 국내외 법제(인공지능기본법·EU AI Act), 국가 윤리원칙(2026), 인증 표준(ISO/IEC 42001), 자율 프레임워크(NIST AI RMF)를 중복 없이 계층화하는 AI 거버넌스다.
- **핵심 논지**: `3층(NIST RMF+2026 윤리원칙) → 2층(ISO/IEC 42001 인증) → 1층(인공지능기본법·EU AI Act)`의 통합 운영이 필수다.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | AI 환각·편향 확대와 글로벌 규제 파편화 과제 | 0.4p |
| II. 국내외 법제 | 인공지능기본법(2026.1.22/7.21) vs EU AI Act(GPAI 10²⁵ FLOPs) | 0.9p |
| III. 42001 vs RMF·윤리 | HLS·PDCA 인증 vs G·M·M·M 비인증, 2020(3·10) vs 2026(3·7) | 0.9p |
| IV. 영향평가·쟁점 | MLOps 생명주기 편입, 중복 증적·형식화 개선 | 0.6p |
| V. 결론 | 규제 준수와 혁신 양립 로드맵 제언 | 0.2p |

## 2. 핵심 도식

```text
[1층 법적 규제] 인공지능기본법(2026.1.22/7.21, 고영향 10대) · EU AI Act(GPAI 10²⁵ FLOPs)
       ▲ 증빙 매핑
[2층 대외 인증] ISO/IEC 42001(AIMS): HLS 10조항 · PDCA · Annex A · 제3자 인증
       ▲ 실행 내재화
[3층 자율·윤리] NIST AI RMF(GOVERN→MAP·MEASURE·MANAGE) + 2026 AI 윤리원칙(3가치·7원칙)
```

## 3. 핵심 전개

### 3.1 인공지능기본법(2026) vs EU AI Act

| 구분 | 인공지능기본법 (대한민국) | EU AI Act |
| :--- | :--- | :--- |
| **시행·분류** | **2026.1.22 / 7.21 개정**, **고영향 AI 10대 영역** | 단계 시행, 4단계 위험 + **GPAI `10²⁵ FLOPs`** |
| **의무·제재** | 표시·고지, 위험관리·설명, **영향평가 노력** / 계도·과태료 | 적합성 평가·CE·적대적 테스트 / 매출 최대 7% 과징금 |

### 3.2 ISO/IEC 42001 vs NIST AI RMF & 2026 윤리원칙

| 구분 | ISO/IEC 42001 (AIMS) | NIST AI RMF (1.0) |
| :--- | :--- | :--- |
| **성격·구조** | **제3자 인증** / HLS 10조항·PDCA·Annex A(38통제) | **자율·비인증** / **G·M·M·M** 4함수(7특성) |
| **활용** | 고객·입찰·규제 당국 대외 신뢰 증빙 | 내부 위험 식별·측정·문화 정착 실무 도구 |

- **윤리원칙**: 2020년 **3원칙·10요건** → **2026년 3대 가치(인간존엄성·공동선·인류의 지속가능성)·7대 원칙**으로 압축·실행력 강화.

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **규제·표준 중복 심사** | 기본법·EU·42001·NIST 문서 체계 상이 | **통합 AI Risk Register·Model Card** 크로스매핑 |
| **고영향 경계 모호** | 범용 LLM의 채용·의료 미세 적용 판정 혼선 | **Use-case 기반 영향평가**·윤리위원회 판정 |
| **영향평가 형식화·비용** | 출시 직전 서류화, 중소기업 인증 부담 | **MLOps/CI·CD 배포 게이트 연동**, 단계 인증 |

## 5. 차별화 및 결론

- **차별화**: ① 2026 수치(`2026.1.22/7.21`, 고영향 10대, `10²⁵ FLOPs`, `3·7 vs 3·10`) 정확 기재 ② ISO 42001(PDCA) 내부에 NIST RMF(G·M·M·M) 매핑 ③ 영향평가의 MLOps 편입 제시.
- **결론**: 법제·인증·자율 표준을 계층 통합하고 정량 영향평가를 MLOps에 내재화해야 한다.

## 연계 서브노트

- [AI 리스크·윤리·거버넌스 표준 (AI RMF·GPAI·ISO 42001·AI윤리기준·AI신뢰성)]({{< relref "/docs/subnotes/08_EmergingTech/ai-risk-governance-standards" >}})
- [인공지능 영향평가(AI Impact Assessment) 총론과 수행 단계]({{< relref "/docs/subnotes/08_EmergingTech/ai-impact-assessment" >}})
