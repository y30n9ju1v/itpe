---
title: "개방형 API 및 SOAP/REST"
date: 2026-07-11T11:38:00+09:00
tags: ["네트워크", "OpenAPI", "REST", "SOAP", "API보안", "서브노트"]
draft: false
past_exam_refs: ["PEIM 134회 (open-api)", "PECS 135회 (soap-vs-rest)"]
core_topic_refs: ["security/topic25-2", "security/topic25-1"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
---

# 개방형 API 및 SOAP/REST 서브노트

> **두음 머리에 박기 🧠**
> - **클·무·캐·계·균·코** (REST 6대 아키텍처 제약: **클**라이언트-서버 분리, **무**상태, **캐**시 가능, **계**층화 시스템, **균**일한 인터페이스, **코**드 온 디맨드)
> - **BOLA·인증·속성·자원·기능** (OWASP API Security Top 10:2023 상위 5대: **BOLA**(API1), 취약**인증**(API2), 객체**속성**인가(API3), 무제한**자원**소비(API4), 취약**기능**인가(API5))

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **개방형 API(Open API) 및 SOAP/REST 비교** |
| **정의** | 서비스 기능을 외부 개발자가 활용할 수 있도록 공개한 인터페이스가 **Open API**이다. 이를 구현하는 대표 축으로 XML 기반 엄격한 프로토콜 **SOAP**과 HTTP 메서드 기반 경량 아키텍처 **REST**가 있다. |
| **키워드** | WSDL, UDDI, WS-Security, JSON/XML, Stateless, OpenAPI Specification(Swagger), API Gateway, OWASP API Top 10 |
| **개념도** | **[ Open API 보안 아키텍처 ]**<br>`[ 외부 클라이언트/파트너 ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[ API Gateway ] ── 인증/인가(OAuth2.0+JWT) · Rate Limiting · WAF`<br>&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[ 백엔드 서비스 (SOAP: WSDL 계약 / REST: 자원 URI) ]` |
| **구성요소** | 1. **SOAP**: XML메시지(Envelope-Header-Body-Fault), WSDL명세, WS-Security 내장, ACID 트랜잭션지원 → 금융·엔터프라이즈B2B 적합<br>2. **REST**: JSON위주, HTTP만 사용, 무상태(Stateless)·자원중심, GET/POST/PUT/DELETE, OpenAPI Spec(Swagger) 명세<br>3. **REST 6대 제약**: 클라이언트-서버분리, 무상태, 캐시가능, 계층화, 균일한인터페이스, 코드온디맨드(선택)<br>4. **API Gateway**: 인증/인가·Rate Limiting·WAF 수행 → 중앙 보안통제지점 (Kong, AWS API Gateway 등)<br>5. **OWASP API Security Top 10:2023**: API1 BOLA(객체수준 인가 결함), API2 취약한 인증, API3 객체속성수준 인가 결함(BOPLA), API4 무제한 자원 소비, API5 기능수준 인가 결함(BFLA) 등 |
| **비교** | **SOAP (Simple Object Access Protocol)**<br>- 구분: 프로토콜 / 메시지포맷: XML만<br>- 전송: HTTP·SMTP·TCP 등 다양 / 상태: Stateful 가능<br>- 보안: WS-Security 내장 / 속도: XML파싱 오버헤드로 느림<br>- 적합: 금융결제, 레거시 B2B연동<br><br>**REST (Representational State Transfer)**<br>- 구분: 아키텍처스타일 / 메시지포맷: JSON 주, XML·HTML 가능<br>- 전송: HTTP/HTTPS만 / 상태: Stateless<br>- 보안: HTTPS+OAuth 조합 / 속도: 경량포맷 → 빠름<br>- 적합: 웹API, 모바일앱, 공공데이터포털 |
| **차별화** | **API Economy 시대 Open API 보안·거버넌스 전략**<br>1. **[일반적 실무 패턴] API Gateway 중심 제로트러스트 통제**: 외부요청 게이트웨이 단일화 → OAuth2.0+JWT 검증, Rate Limiting, WAF 일괄적용, 백엔드 직접노출 차단<br>2. **[표준·공식 권고] OWASP API Top 10:2023 대응설계**: API1 BOLA→객체별 권한검증, API3 BOPLA(구 Mass Assignment·과다노출 통합)→허용목록 바인딩·응답필터링, 인젝션→파라미터바인딩+입력검증 → 공격표면 최소화<br>3. **[표준·공식 권고] 전송계층 보안강제**: TLS 1.3 기본적용 + OpenAPI Spec 계약문서화 → 인터페이스 불일치 취약점 사전차단 |
