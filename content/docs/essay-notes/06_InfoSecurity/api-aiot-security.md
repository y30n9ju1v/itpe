---
title: "API·AIoT 보안"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "OWASP_API_2023", "BOLA_BFLA", "AIoT_ASCON_LEA", "NHI수명주기"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/api-aiot-security", "/docs/subnotes/05_Networks/open-api-soap-rest", "/docs/subnotes/06_InfoSecurity/non-human-identity"]
---

# API·AIoT 보안

> **출제 포인트**: OWASP API Security Top 10:2023(BOLA/Broken Auth/BOPLA/BFLA/SSRF)을 웹 보안(OWASP Top 10:2025)과 구분해 정리하고, 자원 제약 AIoT 단말의 경량암호(ASCON·LEA) 및 비인간 신원(NHI) 수명주기 통제 전략을 논하라.

## 1. 답안 개요

**정의**: API·AIoT 보안은 마이크로서비스·오픈API 호출 구간의 논리·인가 취약점(BOLA·BOPLA·BFLA 등)을 방어하고, 저전력·저사양 AIoT 디바이스의 경량암호(ASCON·LEA) 및 폭증하는 비인간 신원(NHI: API 키·토큰·서비스계정·IoT 인증서)을 전 수명주기에 걸쳐 통제하는 보안 아키텍처다.

**핵심 논지**: API는 인간 사용자보다 **서비스·기기·AI 에이전트 등 비인간 신원(NHI)**의 자동 호출이 지배적이며, 기존 시그니처 WAF로는 BOLA/BFLA 같은 **객체·속성 단위 인가 오류**를 탐지할 수 없으므로 **API 게이트웨이(Schema·Rate Limit·OAuth) + 서버측 세밀 인가 + AIoT 경량암호(ASCON/LEA) + 단명 NHI 관리**가 결합되어야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 마이크로서비스·AIoT 확산에 따른 API 공격 표면 급증과 NHI 폭발 | 0.4p |
| II. OWASP API Top 10:2023 핵심 위협 | BOLA/Broken Auth/BOPLA/BFLA/SSRF 및 웹 Top 10:2025와의 구분 | 0.8p |
| III. AIoT 경량암호 및 단말 보안 | ASCON(NIST 경량암호 표준)·LEA(국산 경량 블록암호), Secure Boot·TPM/SE | 0.8p |
| IV. NHI(비인간 신원) 수명주기 관리 및 쟁점 | 발급→저장→회전→폐기, 고아(Orphan) 키·시크릿 유출 대응, 개선방안 | 0.8p |
| V. 결론 | API·AIoT 통합 신뢰 체계 제언 | 0.2p |

## 3. 핵심 도식

```text
[API · AIoT · 비인간 신원(NHI) 통합 보안 아키텍처]

  ┌─────────────────┐     mTLS / 단명 JWT (DPoP)      ┌──────────────────────────┐
  │ AIoT 엣지 단말   │ ─────────────────────────────► │     API Gateway / WAAP   │
  │ • 경량암호:     │   (REST/JSON · gRPC · MQTT)    │  • OpenAPI 스키마 검증    │
  │   ASCON / LEA   │                                │  • Rate Limit / Quotas   │
  │ • TPM / SE      │     ┌────────────────────┐     │  • 섀도우/좀비 API 탐지   │
  │ • 모델 서명 검증 │     │ Secret Vault / PKI │◄───►│  • OAuth 2.1 / 토큰 검증 │
  └─────────────────┘     │ (NHI 자동 회전)    │     └────────────┬─────────────┘
                          └────────────────────┘                  │
                                                                  ▼
                                                     ┌──────────────────────────┐
                                                     │   백엔드 마이크로서비스    │
                                                     │ • 객체별 BOLA 인가 검증   │
                                                     │ • 속성별 BOPLA Allowlist  │
                                                     │ • 기능별 BFLA RBAC/ABAC   │
                                                     │ • SSRF Egress 차단       │
                                                     └──────────────────────────┘
```

## 4. 상세 전개

### 4.1 OWASP API Security Top 10:2023 주요 항목 (웹 Top 10:2025와 구분)

> **기준 구분**: **OWASP Web Top 10:2025**(SQLi·XSS·미스컨피그·공급망 등 일반 웹 앱 중심)와 달리, **OWASP API Security Top 10:2023**은 API 고유 인가·자원·인벤토리 취약점에 집중한다.

| 코드 | 위협명 | 핵심 공격 메커니즘 | 핵심 방어 대책 |
| :---: | :--- | :--- | :--- |
| **API1** | **BOLA** (Broken Object Level Auth.) | `/orders/{id}`의 ID 변조로 타인 데이터 열람·수정 | 모든 엔드포인트 서버측 **소유권·객체 권한 검증**, UUIDv4 사용 |
| **API2** | **Broken Authentication** | 약한 JWT(`alg:none`), 장기 만료 토큰, 무제한 로그인 | 단명 액세스 토큰, 비대칭 서명(RS256/EdDSA), MFA·Rate Limit |
| **API3** | **BOPLA** (Broken Object Property Level Auth.) | 과다 데이터 노출(Excessive Exposure) + Mass Assignment | 응답 DTO 필터링 + 입력 **Allowlist 스키마** 적용 |
| **API4** | Unrestricted Resource Consumption | 페이지네이션 미제한, 대용량 페이로드로 DoS/비용 유발 | Rate Limit, 쿼터, `page_size` 상한, 타임아웃 |
| **API5** | **BFLA** (Broken Function Level Auth.) | 일반 사용자가 관리자용 `DELETE /admin/users` 호출 | HTTP 메서드·기능 단위 RBAC/ABAC 거부 기본(Default Deny) |
| **API7** | **SSRF** (Server-Side Request Forgery) | 웹훅/URL 입력으로 내부 메타데이터(`169.254.169.254`) 호출 | 허용 도메인 Allowlist, IMDSv2 강제, 내부 IP 대역 Egress 차단 |
| **API9** | Improper Inventory Management | 구버전(`/v1`)·테스트 API(Zombie/Shadow API) 방치 | OpenAPI 명세 자동 발견, 폐기 API 게이트웨이 차단 |

### 4.2 AIoT 경량암호: ASCON · LEA 비교

| 구분 | ASCON (NIST SP 800-232) | LEA (KS X 3246, 국산) |
| :--- | :--- | :--- |
| **종류 / 표준** | **AEAD(인증암호화) + 해시**, NIST 경량암호 표준 확정 | 경량 블록암호(ARX 구조), 국내 KCMVP/KS 표준 |
| **키 / 블록 크기** | 128bit 키 / 스펀지 기반 순열 | **128 / 192 / 256bit 키** / 128bit 블록 |
| **특징** | 하드웨어 면적·전력 최소화, 부채널(마스킹) 친화 | 소프트웨어 연산 고속(AES 대비 약 1.5~2배), S-Box 없음 |
| **AIoT 적합성** | 초소형 센서·RFID·웨어러블 기밀+무결성 동시 보장 | MCU 기반 스마트홈·엣지 게이트웨이·CCTV |

### 4.3 비인간 신원(NHI: Non-Human Identity) 수명주기 통제

- **NHI 대상**: API Key, OAuth Client Secret, JWT/Service Account, Kubernetes Token, IoT X.509 인증서, AI 에이전트 위임 토큰. (실무상 인간 계정의 **10~50배** 규모로 폭증)
- **수명주기 4단계 통제**: ① **발급**(최소 권한·단명 TTL·소유자 지정) → ② **저장**(코드 하드코딩 금지·Vault/KMS/HSM 저장) → ③ **운영/회전**(자동 Key Rotation·이상 호출 행동 탐지) → ④ **폐기**(퇴사/서비스 종료 시 즉시 회수·고아 키 상시 스캔).

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **BOLA/BFLA의 WAF 탐지 한계** | 정상 HTTP 구문으로 권한 없는 객체 ID만 변조해 시그니처 회피 | 비즈니스 로직 단위 인가 미들웨어(OPA/Cedar), WAAP 기반 행위 분석, API 모의해킹 자동화 |
| **섀도우·좀비 API 방치(API9)** | 마이크로서비스 수시 배포로 문서화되지 않은 엔드포인트 잔존 | CI/CD 연동 OpenAPI 스펙 자동 등록, 트래픽 기반 미등록 API 자동 탐지·차단 |
| **AIoT 단말 물리 탈취·모델 추출** | 현장 노출 기기에서 펌웨어·온디바이스 AI 가중치 덤프 위험 | Secure Boot + **TPM/SE** 키 격리, **ASCON/LEA** 암호화, 모델 바이너리 난독화·서명 검증 |
| **NHI 과권한·장기 시크릿 유출** | Git 저장소 노출 및 영구 API 키 방치로 측면이동 악용 | Git 시크릿 스캐닝(Pre-commit), **OIDC/SPIFFE 기반 무비밀(Secretless) 단명 토큰** 전환 |

## 6. 답안 차별화 포인트

- **API 2023 vs Web 2025 혼동 방지**: 문제에서 "OWASP"가 언급될 때 **API Security Top 10:2023(BOLA/BOPLA/BFLA/SSRF)**과 **Web Top 10:2025**의 적용 범위가 다름을 명시적으로 구분해 정확성을 높인다.
- **경량암호 "AEAD(ASCON)" vs "블록암호(LEA)" 구분**: AIoT에서 기밀성만 필요한 경우와 무결성·인증까지 동시에 필요한 경우를 나누어 ASCON(NIST 경량 표준)과 LEA(국산 KCMVP 고속)의 실무 선정 기준을 제시한다.
- **Secretless(무비밀) NHI 전환**: 단순 키 회전 권고를 넘어 **Workload Identity Federation / OIDC 단명 토큰**을 도입해 "정적 시크릿 자체를 제거"하는 최신 보안 아키텍처를 제안한다.

## 7. 결론

API·AIoT 보안은 경계 방어만으로는 막을 수 없는 객체·기능 수준의 논리 인가 결함, 자원 제약 단말의 경량암호, 그리고 폭증하는 NHI 수명주기 관리가 핵심이다. OWASP API Top 10:2023 기반의 서버측 세밀 인가, ASCON/LEA 및 하드웨어 신뢰점(TPM/SE), 자동 회전·무비밀 NHI 거버넌스를 통합 적용해야 지속 가능한 연결 보안을 확보할 수 있다.

## 연계 서브노트

- [API 보안과 AIoT 보안]({{< relref "/docs/subnotes/06_InfoSecurity/api-aiot-security" >}})
- [개방형 API 및 SOAP/REST]({{< relref "/docs/subnotes/05_Networks/open-api-soap-rest" >}})
- [비인간 신원(NHI, Non-Human Identities) 보안 취약점]({{< relref "/docs/subnotes/06_InfoSecurity/non-human-identity" >}})
