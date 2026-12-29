---
title: "API 보안과 AIoT 보안"
date: 2026-07-12T15:25:55+09:00
tags: ["정보보안", "API보안", "OWASPAPITop10", "AIoT보안", "IoT보안", "서브노트"]
draft: false
past_exam_refs: ["PEIM 134회 (open-api)"]
core_topic_refs: ["security/topic25-1", "security/topic25-3", "security/topic25-2"]
source_status: "기출+핵토 통합"
priority: "C"
verified_at: "2026-12-13"
weight: 3
---

# [C] API 보안과 AIoT 보안 서브노트

> **두음 머리에 박기 🧠**
> - **BOLA·BFLA·BOPLA·SSRF** (OWASP API Top 10:2023 핵심 위협: 객체수준인가 취약 **BOLA**(API1), 기능수준인가 취약 **BFLA**(API5), 객체속성수준인가 취약 **BOPLA**(API3), 서버측요청위조 **SSRF**(API7))
> - **인·입·전·속·로** (API 보안 대응 5대 영역: **인**증·인가, **입**력 검증, **전**송 보안, **속**도 제한, **로**깅·모니터링)
> - **분·이·자·물** (AIoT 환경 특성 4가지: **분**산성, **이**기종성, **자**원 제약, **물**리적 접근 취약)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **API 보안(OWASP API Security Top 10)과 AIoT(AI+IoT) 융합 환경 보안** |
| **정의** | 클라우드·MSA 전환으로 노출이 급증한 API(REST·GraphQL·gRPC)의 인증·인가·데이터 유출을 막는 API 보안과, IoT·엣지에 AI 추론이 결합되며 생기는 계층별 위협을 다루는 AIoT 보안이다. |
| **키워드** | OWASP API Security Top 10, BOLA/BFLA, API Gateway, OAuth 2.0+PKCE, Shadow API, 적대적 예제(Adversarial Example), TPM/PUF/TEE, mTLS, OTA 보안 업데이트 |
| **개념도** | **[ API 요청 흐름과 게이트웨이 보안 ]**<br>`클라이언트 → [API Gateway: 인증(OAuth) · 인가(RBAC) · Rate Limiting · WAF · TLS종료 · 로깅 · 응답마스킹] → 백엔드 서비스`<br><br>**[ AIoT 4계층 위협 구조 ]**<br>`디바이스(백도어·기본자격증명) → 통신(평문전송·MITM) → AI모델(적대적예제·모델탈취·데이터포이즈닝) → 클라우드(API취약점·데이터유출)` |
| **구성요소** | 1. **API 유형별 보안 포인트**: REST(HTTPS·JWT·CORS) · GraphQL(쿼리복잡도 제한·인트로스펙션 비활성화) · gRPC(mTLS·서비스메시) · 웹훅(HMAC 서명검증)<br>2. **OWASP API Security Top 10:2023 핵심위협**: API1 BOLA(객체수준 인가취약, 리소스ID 조작) · API2 취약한 인증 · API3 **BOPLA**(Broken Object Property Level Authorization, 구 과다노출·Mass Assignment 통합) · API4 무제한 리소스소비 · API5 BFLA(기능수준 인가취약) · API7 SSRF · API8 보안설정 오류 · API9 부적절한 인벤토리 관리(Shadow API)<br>3. **API 게이트웨이 보안기능**: OAuth Token/Key 검증 → RBAC 인가 → Rate Limiting → WAF 연계(SQLi/XSS 필터링) → TLS 종료 → 감사로깅 → 응답 민감필드 마스킹<br>4. **AIoT 계층별 위협**: 디바이스(하드웨어 백도어·JTAG 노출·물리변조) · 통신(평문전송·취약 페어링·MITM) · AI모델(적대적예제·모델탈취·데이터포이즈닝) · 클라우드(API취약점·개인정보유출)<br>5. **AIoT 디바이스 보안기술**: 하드웨어(TPM·Secure Boot·HSM·PUF·디버그포트 비활성화) · 통신(경량TLS1.3·DTLS·CoAP+DTLS·mTLS) · AI모델(암호화·Federated Learning·적대적훈련·TEE/TrustZone) · 수명주기(제조→설치→운영OTA→폐기 키삭제) |
| **비교** | **API 보안(서비스 연계 계층)**<br>- 위협대상: 인증/인가 우회, 데이터 과다노출, Shadow API<br>- 대응축: API 게이트웨이 중앙통제, OAuth2+PKCE, OAS기반 자동보안테스트(DAST·Fuzzing)<br><br>**AIoT 보안(디바이스·엣지 계층)**<br>- 위협대상: 하드웨어 변조, 적대적예제, 모델탈취, 자원제약형 암호화 미흡<br>- 대응축: 하드웨어 신뢰루트(TPM·Secure Boot), 경량암호화(DTLS), 연합학습·TEE로 모델보호 |
| **차별화** | **금융 오픈뱅킹 API 및 스마트홈 AIoT 보안 내재화 로드맵**<br>1. **[일반적 실무 패턴] API Security by Design**: OAS 작성단계 리소스별 접근권한·최소응답 원칙 명시 → CI/CD에 DAST·API퍼징 통합 → 배포 전 취약점 자동탐지·차단<br>2. **[표준·공식 권고] 오픈뱅킹 Stepped-Up Authentication**: OAuth2 Authorization Code+PKCE 의무화, 토큰수명 15분 이내, 고액거래 시 FIDO 재인증, 금보원 가이드라인 준수심사 연1회<br>3. **[일반적 실무 패턴] API 스프롤 방지**: 팀별 독립개발로 인한 정책 불일치 → 중앙 API 게이트웨이(Kong 등)로 인증·속도제한·로깅 일괄처리<br>4. **[표준·공식 권고] 스마트홈 AIoT 공급망 보안**: 제조단계 랜덤 고유자격증명·Secure Boot·OTA 자동업데이트 의무화, ETSI EN 303 645 준수(보안업데이트 기간 명시·장기 지원), 홈게이트웨이 IoT전용 VLAN 분리 → 측면이동 차단 |
