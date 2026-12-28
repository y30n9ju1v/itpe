---
title: "제로트러스트·통합인증 아키텍처"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "NIST800_207", "제로트러스트2_0", "N2SF연계", "SPIFFE_OAuth21"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/zero-trust-architecture", "/docs/subnotes/06_InfoSecurity/oauth-saml"]
---

# 제로트러스트·통합인증 아키텍처

> **출제 포인트**: NIST SP 800-207 논리 아키텍처(PE·PA·PEP 및 XACML PDP/PIP 매핑), 국내 제로트러스트 가이드라인 2.0(6대 핵심요소), 국가 망 보안체계 N²SF(C/S/O) 연계, 그리고 워크로드 신원(SPIFFE/SPIRE)·OAuth 2.1 통합인증 체계를 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: "Never Trust, Always Verify" 원칙 아래 **NIST SP 800-207(PE·PA·PEP)**과 국내 **제로트러스트 2.0(6대 핵심요소)**으로 사용자·단말·워크로드(SPIFFE/SPIRE) 접근을 동적 검증하는 보안 모델.
- **핵심 논지**: 경계형 보안의 측면이동 한계 극복을 위해 `Control(PE+PA)/Data(PEP)·XACML 정합 + 가이드라인 2.0·N²SF(C/S/O) 차등통제 + 인간(OAuth 2.1/FIDO2)·비인간(SPIFFE/SPIRE) 통합 신원`이 필수임.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 경계 보안 붕괴와 제로트러스트 전환 배경 | 0.4p |
| II. NIST 800-207 & XACML | PE·PA·PEP 분리, PDP/PIP 매핑, ZTNA 연계 | 0.8p |
| III. 가이드라인 2.0·N²SF·인증 | 6대 핵심요소, N²SF C/S/O, OAuth 2.1·SPIFFE | 0.9p |
| IV. 쟁점과 개선방안 | 레거시 통합, PE/PA 병목, 재인증 UX·분류 미흡 | 0.7p |
| V. 결론 | 단계적 제로트러스트 전환 로드맵 제언 | 0.2p |

## 2. 핵심 도식

```text
[입력(XACML PIP): CDM·IdP·TI·SIEM·PKI·N²SF(C/S/O)]
        ▼
[Control] PE(PDP, 신뢰점수·결정) ─► PA(세션토큰·경로 제어명령) ─(SPA/mTLS)─┐
[Data]    [사용자(FIDO2/OAuth 2.1) · 워크로드(SPIFFE SVID)] ─► [PEP(ZTNA)] ─► [리소스]
```

## 3. 핵심 전개

### 3.1 NIST SP 800-207 컴포넌트 & XACML 매핑

| 컴포넌트 | 평면/XACML | 핵심 역할 |
| :--- | :---: | :--- |
| **PE** (Policy Engine) | Control/**PDP** | 정책+신뢰 알고리즘으로 허용·거부·단계상향 결정 |
| **PA** (Policy Admin) | Control/집행 | PE 결정 기반 통신경로 생성·차단, 세션 토큰 발급 |
| **PEP** (Enforcement) | Data/**PEP** | 트래픽 관문(ZTNA/Envoy), PA 명령 따라 중계·종료 |
| **CDM·IdP·SIEM·TI** | 입력/**PIP** | 단말 무결성·신원·위험도·자산 등급 속성 제공 |

### 3.2 가이드라인 2.0(6대 요소) · N²SF · 통합인증

- **6대 핵심요소**: ① 식별자·신원 ② 기기·엔드포인트 ③ 네트워크 ④ 시스템 ⑤ 응용·워크로드 ⑥ 데이터 *(횡단: 가시성·분석, 자동화·오케스트레이션)*.
- **N²SF 연계**: 물리 망분리를 **C(기밀)/S(민감)/O(공개)** 등급으로 분류 후 6대 요소 통제 강도 차등 적용.
- **통합인증**: 인간/API는 **OAuth 2.1**(PKCE 의무·Implicit 폐기·DPoP)+**FIDO2**, 워크로드는 **SPIFFE/SPIRE**(`spiffe://...` URI + 자동회전 단명 SVID mTLS).

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **레거시 통합 난항** | OAuth 2.1/mTLS 미지원 노후 ERP·OT 설비 | **IAP 프록시**·ZTNA 전단 배치 + 마이크로 세그멘테이션 |
| **PE/PA 병목·SPOF** | 중앙 검증 집중으로 지연·장애 시 전사 불통 | 엣지 PEP 분산 + **정책 캐싱·PE/PA HA**·Fail-Closed 절차 |
| **UX 저하·분류 미흡** | 잦은 MFA로 Shadow IT, 분류 부재로 정책 붕괴 | 위험기반 인증(**FIDO2·CAEP/SSF**) + **N²SF·DSPM 자동분류** |

## 5. 차별화 및 결론

- **차별화**: ① **PA(세션·경로 제어명령)** 명시 분리 및 **XACML PDP/PIP** 매핑 ② 가이드라인 2.0(6대 요소)+**N²SF(C/S/O)** 정책 시너지 ③ 인간(FIDO2/OAuth 2.1)+비인간(**SPIFFE/SPIRE**) 통합 신원.
- **결론**: N²SF 자산 분류를 선행하고 PE·PA·PEP 아키텍처와 인간·워크로드 통합 신원을 단계 전환해야 UX와 보안을 함께 달성한다.

## 연계 서브노트

- [제로 트러스트 보안 모델 및 ZTNA]({{< relref "/docs/subnotes/06_InfoSecurity/zero-trust-architecture" >}})
- [OAuth 2.0 및 SAML 싱글사인온]({{< relref "/docs/subnotes/06_InfoSecurity/oauth-saml" >}})
