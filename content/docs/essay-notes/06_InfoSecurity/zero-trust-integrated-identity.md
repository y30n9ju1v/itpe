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

## 1. 답안 개요

**정의**: 제로트러스트·통합인증 아키텍처는 "절대 신뢰하지 말고 항상 검증하라(Never Trust, Always Verify)"는 원칙 아래, **NIST SP 800-207(PE·PA·PEP)**과 국내 **제로트러스트 가이드라인 2.0(6대 핵심요소)**을 기반으로 모든 사용자·단말·워크로드(SPIFFE/SPIRE)의 접근을 동적으로 검증·통제하는 보안 모델이다.

**핵심 논지**: 경계형 보안(성곽 모델)은 원격근무·클라우드·내부 측면이동을 방어하지 못하므로, **① Control Plane(PE+PA)과 Data Plane(PEP) 분리 및 XACML(PDP/PIP) 정합, ② 제로트러스트 2.0 6대 요소 + N²SF(C/S/O 등급) 차등 통제, ③ 인간(OAuth 2.1/FIDO2)+비인간 워크로드(SPIFFE/SPIRE) 통합 신원**으로 구현해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 경계 기반 보안 붕괴와 제로트러스트 전환 배경 | 0.4p |
| II. NIST SP 800-207 구조 및 XACML 매핑 | PE·PA·PEP 분리 구조, PDP/PIP 데이터 소스, SDP/ZTNA 연계 | 0.8p |
| III. 제로트러스트 가이드라인 2.0(6대 요소) & N²SF 연계 | 6대 핵심요소 성숙도 모델, C/S/O 등급별 차등 적용 | 0.9p |
| IV. 통합인증(OAuth 2.1 · SPIFFE/SPIRE) 및 도입 쟁점 | 서비스 간 mTLS·SVID, 레거시/지연시간/문화 쟁점 개선 | 0.7p |
| V. 결론 | 단계적 제로트러스트 전환 로드맵 및 기술사 제언 | 0.2p |

## 3. 핵심 도식

```text
[NIST SP 800-207 제로트러스트 논리 아키텍처 + XACML(PDP/PIP) 매핑]

  [신뢰 입력원 = XACML PIP (Policy Information Point)]
  CDM(단말상태) · ID관리(IdP) · 위협인텔리전스 · SIEM · PKI · 데이터 분류(N²SF C/S/O)
                            │
                            ▼
  ┌────────────────── Control Plane (제어 평면) ──────────────────┐
  │  ┌─────────────────────────┐    ┌──────────────────────────┐  │
  │  │  PE (Policy Engine)     │───►│ PA (Policy Administrator)│  │
  │  │  [= XACML PDP]          │    │ • 세션/임시 토큰 생성·폐기│  │
  │  │  신뢰점수 산출·접근결정  │    │ • PEP에 연결 허가/차단 명령│  │
  │  └─────────────────────────┘    └────────────┬─────────────┘  │
  └──────────────────────────────────────────────┼────────────────┘
                                                 │ 제어 채널 (SPA/mTLS)
  ┌────────────────── Data Plane (데이터 평면) ───▼────────────────┐
  │ [사용자/워크로드] ────────► [ PEP (Policy Enforcement Point) ] ─► [핵심 리소스]
  │  • 인간: FIDO2/OAuth 2.1     • 연결 수립·모니터링·차단 집행     (API/DB/SaaS)
  │  • 비인간: SPIFFE/SPIRE SVID • 세션별 최소 권한 적용
  └───────────────────────────────────────────────────────────────┘
```

## 4. 상세 전개

### 4.1 NIST SP 800-207 컴포넌트 및 XACML 매핑

| 컴포넌트 | 평면 | XACML 대응 | 핵심 역할 |
| :--- | :---: | :---: | :--- |
| **PE** (Policy Engine) | Control | **PDP** (일부) | 정책 + 신뢰 알고리즘으로 최종 **허용/거부/단계상향 결정** |
| **PA** (Policy Administrator) | Control | PDP 집행부 | 결정에 따라 사용자↔리소스 **통신 경로 생성/차단, 세션 토큰 발급** |
| **PEP** (Policy Enforcement Point) | Data | **PEP** | 실제 트래픽 관문(ZTNA 게이트웨이/Envoy), PA 명령에 따라 연결 중계/종료 |
| **CDM / IdP / SIEM / TI 등** | 외부 입력 | **PIP** | 단말 보안성, 신원, 행위 위험도, 자산 등급 등 **판단 근거 속성 제공** |

### 4.2 제로트러스트 가이드라인 2.0 (6대 핵심요소) & N²SF 연계

- **6대 핵심요소** *(과기정통부·KISA, 가이드라인 2.0)*:
  1. **식별자·신원 (Identity)** — 인간·기기·워크로드 통합 인증
  2. **기기 및 엔드포인트 (Device)** — CDM·EDR 무결성 검증
  3. **네트워크 (Network)** — SDP/ZTNA·마이크로 세그멘테이션
  4. **시스템 (System)** — 앱·컨테이너·워크로드 최소권한
  5. **응용 및 워크로드 (Application & Workload)** — API 인가·CI/CD 무결성
  6. **데이터 (Data)** — 중요도 분류·암호화·DLP *(※ 가시성·분석 및 자동화·오케스트레이션은 횡단 역량)*
- **N²SF(국가 망 보안체계) 연계**: 일률적 물리 망분리를 **C(Classified 기밀) / S(Sensitive 민감) / O(Open 공개)** 3등급으로 재분류한 뒤, 각 등급의 위협 수준에 맞춰 **제로트러스트 6대 요소의 통제 강도(MFA/AAL3, ZTNA, DLP 등)를 차등 적용**.

### 4.3 통합인증: OAuth 2.1 + SPIFFE/SPIRE

- **OAuth 2.1 (인간/외부 API)**: PKCE 의무화, Implicit 폐기, 단명 JWT + DPoP로 사용자 위임·SSO 보안 강화.
- **SPIFFE / SPIRE (워크로드 신원)**: 클라우드·K8s 마이크로서비스에 고정 IP/정적 비밀키 대신 **암호학적 신원 URI(`spiffe://trust-domain/path`)와 자동 회전 단명 인증서(SVID: X.509/JWT)**를 발급해 제로트러스트 mTLS 구현.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **레거시 시스템(미지원) 통합 난항** | OAuth 2.1/OIDC/mTLS를 지원하지 않는 노후 ERP·OT 설비 | **ID 인식 리버스 프록시(IAP)**·ZTNA 게이트웨이 전단 배치, 마이크로 세그멘테이션 격리 |
| **PE/PA 성능 병목·단일 장애점** | 모든 세션 요청이 중앙 PE 검증을 거치며 지연 증가·장애 시 전사 불통 | 엣지 PEP 분산 배치, **정책 캐싱 + PE/PA 고가용성 클러스터**, Fail-Closed 원칙(예외 비상 절차) |
| **과도한 재인증에 따른 UX 저하** | 잦은 MFA 요청으로 임직원 우회 시도(Shadow IT) | 위험 기반 적응형 인증(Risk-Based Auth), **FIDO2/Passkeys + CAEP/SSF 무자각 평가** |
| **데이터 분류(C/S/O) 미흡으로 정책 붕괴** | 자산 중요도 파악 없이 제로트러스트 도입 시 일괄 차단·허용 반복 | **N²SF 기반 업무·데이터 분류 선행**, DSPM 자동 분류 도구 연계 |

## 6. 답안 차별화 포인트

- **PA(Policy Administrator)의 명시적 분리**: 많은 답안이 `PE+PEP`만 그리고 **PA**를 누락한다. **PE(판단) → PA(세션 키·경로 제어명령) → PEP(실행)**의 3자 분리와 **XACML PDP/PIP 매핑**을 정확히 도식화해 감점을 원천 차단한다.
- **가이드라인 2.0 6대 요소 + 2025 N²SF 시너지**: 국내 최신 공공 정책 흐름인 "일률적 망분리 → N²SF C/S/O 등급화 → 제로트러스트 통제 차등화"를 유기적으로 연결한다.
- **인간 신원(FIDO2/OAuth 2.1) + 비인간 신원(SPIFFE/SPIRE) 통합**: 클라우드 네이티브 서비스 간 통신까지 포함한 완전한 제로트러스트 범위를 제시한다.

## 7. 결론

제로트러스트는 단일 보안 제품을 구매해 완성하는 것이 아니라, **PE·PA·PEP 아키텍처와 6대 핵심요소 기반의 전사적 보안 성숙도 전환 여정**이다. 조직은 N²SF(C/S/O) 기반의 데이터·자산 분류를 선행하고, 인간 인증(FIDO2/OAuth 2.1)과 워크로드 신원(SPIFFE/SPIRE)을 통합하여 지연과 사용자 불편을 최소화한 단계적 전환을 추진해야 한다.

## 연계 서브노트

- [제로 트러스트 보안 모델 및 ZTNA]({{< relref "/docs/subnotes/06_InfoSecurity/zero-trust-architecture" >}})
- [OAuth 2.0 및 SAML 싱글사인온]({{< relref "/docs/subnotes/06_InfoSecurity/oauth-saml" >}})
