---
title: "시스템 통합 솔루션의 진화: EAI, ESB, API Gateway"
date: 2026-07-12T15:23:43+09:00
tags: ["정보전략", "IT경영", "EAI", "ESB", "APIGateway", "시스템통합", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: ["mgmt/topic6-1"]
source_status: "핵토 기반"
priority: "A"
verified_at: "2026-12-19"
weight: 1
---

# [A] 시스템 통합 솔루션의 진화: EAI, ESB, API Gateway 서브노트

> **두음 머리에 박기 🧠**
> - **EAI(허브) · ESB(버스) · API GW(진입점)** (통합 범위·역할 3축 — 대체가 아닌 공존 가능)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **EAI, ESB, API Gateway** |
| **정의** | EAI는 기업 내 이기종 앱 통합을, ESB는 SOA 기반 메시지 중개를, API Gateway는 API 단일 진입점과 정책 집행을 담당하는 통합 아키텍처이다. |
| **키워드** | 어댑터/MQ, SOAP/WSDL/BPEL, REST/gRPC, OAuth2/JWT, SPOF, MSA |
| **개념도** | `[ EAI: 이기종 앱 통합(P2P·허브) ] → [ ESB: SOA 메시지 버스·변환 ] → [ API GW: API 진입점·인증·정책 ]` |
| **구성요소** | 1. **EAI**: 어댑터·MQ·데이터변환 기반 이기종 앱 통합(P2P/허브/버스 패턴)<br>2. **ESB**: 메시지 라우팅·프로토콜 변환·오케스트레이션(SOA 배치·트랜잭션 통합)<br>3. **API Gateway**: 단일 진입점 라우팅·인증/인가(OAuth2/JWT)·Rate Limiting·관측성<br>4. **가용성 통제**: 중앙 집중 시 SPOF 위험 → 다중화·분산 배치·장애 격리 |
| **비교** | **EAI / ESB**<br>- 초점: 사내 이기종 앱·SOA 서비스 중개·변환<br>- 특징: 중앙 오케스트레이션·배치/트랜잭션 강점<br><br>**API Gateway**<br>- 초점: 대외·모바일·MSA API 진입점·정책 집행<br>- 특징: 경량 REST/gRPC, 수평 확장 용이 |
| **차별화** | 1. **[답안 제언] 병행 운영(Strangler Fig)**: 사내 대규모 배치는 ESB 유지, 신규·대외 MSA는 API Gateway로 점진 이관<br>2. **[실무 확장] Service Mesh 연계**: API Gateway(남-북 트래픽) + Istio 등 Service Mesh(동-서 트래픽)로 내부 보안·관측성 세분화 |
