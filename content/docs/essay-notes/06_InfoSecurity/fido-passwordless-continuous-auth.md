---
title: "FIDO 패스워드리스·지속 인증"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "FIDO 패스워드리스·지속 인증"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/fido-passwordless", "/docs/subnotes/06_InfoSecurity/continuous-authentication", "/docs/subnotes/06_InfoSecurity/oauth-saml"]
---

# FIDO 패스워드리스·지속 인증

> **출제 포인트**: 피싱 저항형 패스워드리스와 위험기반 지속 인증체계를 설계하라

## 1. 답안 개요

**정의**: 패스워드리스 인증은 공개키 기반 FIDO로 공유비밀을 제거하고 지속 인증은 행위·환경 위험을 세션 중 계속 평가한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 등록, 인증 | 0.8p |
| III. 적용·운영 | 연합, 지속성 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [등록] → [인증] → [연합] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 등록 | Authenticator·Attestation·Binding |
| 2. 인증 | Challenge·서명·RP 검증 |
| 3. 연합 | OAuth/OIDC·SAML·Token |
| 4. 지속성 | Risk Signal·Step-up·세션통제 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 기기 분실 | 복구·다중 Authenticator |
| Token 탈취 | 수명·Binding·회전 |
| 사용자 마찰 | 위험기반 단계 인증 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

비밀번호 제거와 세션 전 과정의 위험평가를 결합해야 실질적인 계정탈취 저항성을 얻는다.

## 연계 서브노트

- [fido-passwordless]({{< relref "/docs/subnotes/06_InfoSecurity/fido-passwordless" >}})
- [continuous-authentication]({{< relref "/docs/subnotes/06_InfoSecurity/continuous-authentication" >}})
- [oauth-saml]({{< relref "/docs/subnotes/06_InfoSecurity/oauth-saml" >}})
