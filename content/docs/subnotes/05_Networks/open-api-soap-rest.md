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
weight: 1
---

# [A] 개방형 API 및 SOAP/REST 서브노트

> **두음 머리에 박기 🧠**
> - **클·무·캐·계·균·코** (REST 6제약: **클**라이언트-서버, **무**상태, **캐**시, **계**층화, **균**일 인터페이스, **코**드 온 디맨드)
> - **BOLA·인증·속성·자원·기능** (OWASP API Top 10:2023 상위 5: API1 **BOLA**, API2 취약**인증**, API3 **BOPLA**, API4 **자원**소비, API5 **BFLA**)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **개방형 API(Open API) 및 SOAP/REST 비교** |
| **정의** | 서비스 기능을 외부에 공개하는 **Open API**와, 이를 구현하는 XML 프로토콜 **SOAP** 및 HTTP 자원 중심 아키텍처 **REST**이다. |
| **키워드** | WSDL, WS-Security, REST 6제약, OpenAPI Spec, API Gateway, OWASP API Top 10 |
| **개념도** | `[클라이언트] → [API Gateway(OAuth2.0·JWT·Rate Limit·WAF)] → [SOAP(WSDL) / REST(URI·JSON)]` |
| **구성요소** | 1. **SOAP**: XML(Envelope-Header-Body-Fault), WSDL, WS-Security·ACID 지원 → 금융·B2B<br>2. **REST**: HTTP 메서드·JSON, 6제약(클·무·캐·계·균·코), OpenAPI Spec(Swagger)<br>3. **API Gateway**: 인증/인가(OAuth2.0+JWT)·Rate Limiting·WAF 중앙 통제점<br>4. **OWASP API:2023**: API1 BOLA, API2 취약인증, API3 BOPLA, API4 자원소비, API5 BFLA |
| **비교** | **SOAP (프로토콜)**<br>- XML 전용, 다중 전송(HTTP·SMTP), Stateful·WS-Security / 무거움, 금융·레거시 B2B<br><br>**REST (아키텍처)**<br>- JSON 주, HTTP/HTTPS 전용, Stateless·HTTPS+OAuth / 경량·고속, 웹·모바일·공공포털 |
| **차별화** | 1. **[실무 패턴] API Gateway 제로트러스트**: 진입점 단일화+TLS 1.3+OpenAPI 계약 검증으로 백엔드 노출 차단<br>2. **[표준 권고] OWASP API:2023 대응**: BOLA 객체 권한검사, BOPLA 허용목록 바인딩·응답 필터링 적용 |
