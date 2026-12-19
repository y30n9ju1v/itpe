---
title: "제로트러스트·통합인증 아키텍처"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "제로트러스트", "IAM", "OAuth", "OIDC", "SAML"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/zero-trust-architecture", "/docs/subnotes/06_InfoSecurity/oauth-saml"]
---

# 제로트러스트·통합인증 아키텍처

> **출제 포인트**: 네트워크 위치를 신뢰하지 않고 신원·기기·자원·행위 신호를 지속 평가해 세션 단위 최소권한을 집행한다.

## 1. 답안 개요

**정의**: 제로트러스트는 모든 접근을 명시적으로 검증하고 최소권한을 부여하며 침해를 전제로 지속 모니터링하는 보안 모델이다. 통합인증은 OAuth 2.0·OIDC·SAML 등을 이용해 인증·인가와 연합 신원을 구현한다.

## 2. 목표 아키텍처

```text
User/Workload/Device → PEP(API GW·ZTNA·Proxy) → Resource
          │                  ↑ 허용/차단
          └→ [Policy Engine: Identity·Device·Risk·Context]
                         ↕
             IdP/IAM·PDP·PIP·Logs·UEBA
```

## 3. 권장 목차

1. 경계보안 한계와 제로트러스트 원칙
2. 정책 결정·집행 구조(PE/PA/PEP)
3. 인증·인가·연합 프로토콜 역할
4. 사용자·워크로드·데이터별 통제
5. 단계적 전환과 측정지표

## 4. 프로토콜 역할 구분

| 기술 | 주요 목적 | 핵심 토큰/데이터 | 대표 적용 |
| :--- | :--- | :--- | :--- |
| OAuth 2.0 | 제한된 자원 접근 위임 | Access Token | API 인가 |
| OIDC | OAuth 위 인증 계층 | ID Token | 웹·모바일 로그인 |
| SAML 2.0 | XML 기반 신원연합·SSO | Assertion | 기업 SaaS SSO |
| mTLS/Workload ID | 서비스 신원 검증 | 인증서·SPIFFE ID | 서비스 간 통신 |

## 5. 핵심 통제와 전환

- IdP 통합, MFA·패스워드리스, 위험 기반 인증
- 기기 상태·패치·EDR 신호와 접근정책 결합
- RBAC에서 ABAC·동적 정책으로 확장
- 짧은 세션·토큰, 재인증, Continuous Access Evaluation
- 마이크로세그멘테이션과 데이터 단위 권한
- 가시성 확보 → 중요 앱 ZTNA → 워크로드·데이터 확장 순으로 도입

## 6. 위험과 개선

IdP/정책엔진 집중위험은 다중화와 Break-glass 절차로, 토큰 탈취는 PKCE·발급자/대상 검증·짧은 수명으로, 과도한 정책 복잡성은 Policy as Code와 시뮬레이션으로 통제한다.

## 7. 결론

제로트러스트의 핵심은 제품 도입이 아니라 일관된 신원, 자원 분류, 정책 증적과 지속 검증이다. 사용자와 워크로드 신원을 통합하고 접근 결정의 이유를 감사 가능하게 만들어야 한다.

## 연계 서브노트

- [제로트러스트 아키텍처]({{< relref "/docs/subnotes/06_InfoSecurity/zero-trust-architecture" >}})
- [OAuth·OIDC·SAML]({{< relref "/docs/subnotes/06_InfoSecurity/oauth-saml" >}})
