---
title: "FIDO 패스워드리스·지속 인증"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "FIDO2_Passkeys", "CAEP_SSF", "OAuth21_DPoP", "NIST800-63-4"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/fido-passwordless", "/docs/subnotes/06_InfoSecurity/continuous-authentication", "/docs/subnotes/06_InfoSecurity/oauth-saml"]
---

# FIDO 패스워드리스·지속 인증

> **출제 포인트**: FIDO2(WebAuthn·CTAP2) 및 Passkeys(동기화 vs 기기귀속), OAuth 2.1(PKCE·DPoP), 지속 인증(CAEP/SSF), 그리고 NIST SP 800-63-4 최신 인증 보증등급을 통합한 피싱 저항형(Phishing-Resistant) 통합 인증 아키텍처를 설계하라.

## 1. 답안 개요

**정의**: FIDO 패스워드리스·지속 인증은 비밀번호를 공개키 암호 기반 인증(FIDO2/Passkeys)으로 대체해 최초 로그인 시 **피싱 저항성**을 확보하고, 세션 유지 중에도 **행동·맥락 기반 무자각 지속 인증 및 CAEP/SSF 실시간 신호 공유**로 세션 탈취를 차단하는 차세대 IAM 아키텍처다.

**핵심 논지**: 기존의 "1회 로그인 = 세션 만료 시까지 무조건 신뢰" 모델과 SMS OTP는 **AiTM(Adversary-in-the-Middle) 피싱 및 쿠키 탈취**에 취약하므로, **① FIDO2/Passkeys(Origin 바인딩) + ② OAuth 2.1(PKCE·DPoP 토큰 결합) + ③ CAEP/SSF(실시간 세션 회수) + ④ NIST SP 800-63-4 정합성**으로 전환해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 비밀번호·SMS OTP 한계(AiTM 피싱·크리덴셜 스터핑)와 패스워드리스 전환 배경 | 0.4p |
| II. FIDO2(WebAuthn·CTAP2) 및 Passkeys | 공개키 등록/인증 흐름, Synced vs Device-bound Passkeys 비교 | 0.8p |
| III. OAuth 2.1(PKCE·DPoP) · 지속 인증(CAEP/SSF) | Bearer 탈취 방어(DPoP), SSF/CAEP 세션 이벤트 공유, 리스크 기반 Step-up | 0.9p |
| IV. NIST SP 800-63-4 및 전환 쟁점 | IAL/AAL/FAL 보증등급, Synced Passkey 정책·계정 복구·프라이버시 개선 | 0.7p |
| V. 결론 | 사용자 경험(UX)과 피싱 저항성을 양립하는 인증 전략 제언 | 0.2p |

## 3. 핵심 도식

```text
[FIDO2/Passkeys + OAuth 2.1(DPoP) + CAEP/SSF 지속 인증 통합 아키텍처]

  [사용자 / 인증기(TPM·Secure Enclave)]
        │ (1) WebAuthn + CTAP2: 도메인(Origin) 바인딩 서명 (피싱 사이트 시 서명 거부!)
        ▼
  [IdP (인증 서버)] ──(2) OAuth 2.1 + PKCE + DPoP(발급자 키 바인딩 토큰)──► [리소스 API]
        │                                                                      ▲
        │◄──(3) CAEP / SSF 실시간 위험 신호 (OpenID Shared Signals) ────────────┤
        │    • 단말 EDR 위험/OS 변조/IP 급변/행동 이상(타자·마우스 리듬)        │
        │    • session-revoked / credential-change 이벤트 즉시 전파!           │
        └──► 위험 점수 상승 시: [Step-up 재인증] 또는 [즉시 세션 강제 종료] ────┘
```

## 4. 상세 전개

### 4.1 FIDO2 (WebAuthn + CTAP2) 및 Passkeys 비교

- **FIDO2 구성**: **WebAuthn**(W3C, 브라우저↔RP 서버 공개키 API) + **CTAP2**(FIDO Alliance, 브라우저↔외부 보안키/플랫폼 인증기 NFC·USB·BLE 프로토콜). 개인키는 기기 내부(SE/TPM)에만 보관되며 **생체정보는 서버로 전송되지 않고 로컬 매칭**만 수행.
- **피싱 저항성 원리**: 브라우저가 실제 접속 도메인(**Origin/RP ID**)을 `clientDataJSON`에 담아 서명하므로 가짜 피싱 도메인에서는 검증이 원천 실패.

| 비교 항목 | Device-bound Passkeys (기기 귀속) | Synced Passkeys (동기화 패스키) |
| :--- | :--- | :--- |
| **개인키 저장 위치** | 단일 보안 하드웨어(YubiKey·TPM) 외부 추출 불가 | 클라우드 키체인(iCloud·Google·1Password) E2E 암호화 동기화 |
| **보안성 / AAL3 적합성** | **최고 (NIST AAL3 충족 가능)**, 복제 불가 | 높음(피싱 저항), 단 클라우드 계정 탈취 시 간접 리스크 |
| **UX / 기기 분실 복구** | 기기 분실 시 백업 키 별도 등록 필수 | **매우 우수**, 신규 기기 자동 동기화로 도입 장벽 낮음 |
| **권장 적용 대상** | 관리자·금융 고위험 거래·국방/공공 핵심망 | 일반 임직원·대국민/B2C 서비스 |

### 4.2 OAuth 2.1 (PKCE · DPoP) 및 CAEP/SSF

- **OAuth 2.1 핵심 통합**: Implicit/ROPC 그랜트 폐기, **PKCE(RFC 7636) 모든 클라이언트 의무화**, 정확한 Redirect URI 매칭, Refresh Token 회전(Sender-Constrained).
- **DPoP (Demonstrating Proof-of-Possession, RFC 9449)**: 일반 Bearer 토큰은 탈취되면 누구나 재사용 가능하지만, DPoP는 토큰에 **클라이언트 공개키 지문(`cnf.jkt`)을 바인딩**하고 API 호출마다 개인키 서명 증명을 요구해 탈취 토큰 재사용 차단.
- **SSF / CAEP (Shared Signals Framework / Continuous Access Evaluation Profile)**: IdP·EDR·SaaS 간에 표준 JSON 이벤트(`session-revoked`, `assurance-level-change`, `device-compliance-change`)를 **실시간 푸시 공유**하여, 기존 토큰 만료(TTL)를 기다리지 않고 **즉시 세션 회수**.

### 4.3 NIST SP 800-63-4 핵심 개편 사항

| 보증 축 | 핵심 내용 (SP 800-63-4, 2025 확정 기준) | 주요 특징 |
| :--- | :--- | :--- |
| **IAL** (신원확인) | 원격 신원확인 유연화, 안면/문서 진위 검증 강화 | IAL 1~3 |
| **AAL** (인증자) | **AAL2/AAL3에서 피싱 저항(Phishing-Resistant) 인증 우선·필수화**, **Synced Passkeys 허용 조건 명시(AAL2)** | SMS/PSTN 제한·비권장 |
| **FAL** (연계) | OAuth/OIDC 연합 토큰 보호, **Holder-of-Key(DPoP/mTLS)** 기반 FAL3 | 세션 탈취 방어 |

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **Synced Passkey 개인 클라우드 유출** | 기업 패스키가 개인 Apple/Google 계정으로 동기화(섀도우 키) | **Device Attestation(AAGUID)**으로 기업 승인 보안키/관리형 금고만 허용 |
| **계정 복구(Account Recovery) 약한 고리** | FIDO2 로그인 중 복구 경로가 SMS/이메일이면 전체 보안 하향 | **복구 전용 백업 보안키 2개 이상 등록**, 신원 재검증(화상/신분증) 절차 강제 |
| **무자각 행동 생체정보 프라이버시** | 지속 인증(키스트로크·마우스·위치) 수집 시 감시 논란 및 개인정보 규제 | 생체/행동 특징점 **단말 내 온디바이스 추론**, 최소 메타데이터·목적 외 이용 금지·동의 |
| **CAEP/SSF 연동 생태계 편차** | 레거시 SaaS/내부 앱이 SSF 표준 이벤트 수신 미지원 | IdP/ZTNA 게이트웨이에서 중앙 세션 차단, 고위험 앱 우선 SSF/Webhook 연동 |

## 6. 답안 차별화 포인트

- **피싱 저항성(Phishing-Resistant)의 정확한 기준**: SMS·이메일 OTP·TOTP(구글 OTP)도 AiTM 역프록시 공격에 뚫리므로 **NIST SP 800-63-4상 진정한 피싱 저항 인증은 Origin 바인딩이 되는 FIDO2/WebAuthn 및 PKI(mTLS/스마트카드)**뿐임을 명확히 구분한다.
- **"최초 인증(FIDO2) + 토큰 보호(DPoP) + 실시간 회수(CAEP/SSF)" 3각 구조**: 로그인 시점 방어만으로는 브라우저 쿠키/토큰 탈취(Infostealer)를 막을 수 없음을 지적하고 OAuth 2.1 DPoP와 CAEP/SSF의 상호보완성을 부각한다.
- **Synced vs Device-bound 정책 이원화**: "임직원=Managed/Device-bound(AAL3), 대고객=Synced Passkeys(AAL2)"의 실용적 적용 매트릭스를 제시한다.

## 7. 결론

패스워드리스와 지속 인증의 결합은 보안 강화와 사용자 편의성 저하의 전통적 트레이드오프를 해소하는 핵심 전략이다. 조직은 NIST SP 800-63-4에 맞춰 FIDO2/Passkeys를 단계적 확대하고, OAuth 2.1(PKCE·DPoP)과 CAEP/SSF 실시간 신호 공유를 연동해 최초 인증부터 세션 종료까지 피싱·탈취 없는 지속 신뢰 체계를 구축해야 한다.

## 연계 서브노트

- [생체인증 표준 FIDO 2.0 및 패스워드리스]({{< relref "/docs/subnotes/06_InfoSecurity/fido-passwordless" >}})
- [무자각 지속인증]({{< relref "/docs/subnotes/06_InfoSecurity/continuous-authentication" >}})
- [OAuth 2.0 및 SAML 싱글사인온]({{< relref "/docs/subnotes/06_InfoSecurity/oauth-saml" >}})
