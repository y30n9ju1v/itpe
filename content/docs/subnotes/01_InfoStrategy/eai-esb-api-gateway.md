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
---

# 시스템 통합 솔루션의 진화: EAI, ESB, API Gateway 서브노트

> **두음 머리에 박기 🧠**
> - **EAI·ESB·APIGW** (대표 통합 기술 3축: 허브(**EAI**) · 버스(**ESB**) · 게이트웨이(**API Gateway**))

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **EAI(Enterprise Application Integration), ESB(Enterprise Service Bus), API Gateway** |
| **정의** | EAI는 기업 애플리케이션 통합의 목적·접근을, ESB는 SOA 기반 메시지 중개를, API Gateway는 API 단일 진입점과 정책 집행을 담당한다. 세 기술은 시대·범위가 다르며 공존할 수 있다. |
| **키워드** | 어댑터/메시지큐, SOAP/WSDL/BPEL, REST/gRPC, OAuth2/JWT, SPOF, MSA |
| **개념도** | `[ EAI: 통합 범위·접근 ]`<br>&nbsp;&nbsp;`├─ Point-to-Point / Hub-and-Spoke / Bus 등`<br>&nbsp;&nbsp;`├─ [ ESB: SOA 메시지 중개·변환·오케스트레이션 ]`<br>&nbsp;&nbsp;`└─ [ API Gateway: API 라우팅·인증·트래픽 정책 ]`<br>`※ 대체 순서가 아닌 공존 가능한 역할·패턴` |
| **구성요소** | 1. **EAI**: 어댑터·MQ·데이터변환으로 이기종 앱 통합 → P2P/허브/버스 등 구현 패턴 선택<br>2. **ESB**: 메시지라우팅·프로토콜변환·오케스트레이션 → SOA 서비스 중개, 배치·트랜잭션 통합<br>3. **API Gateway**: API 단일진입점 → 라우팅·인증/인가·Rate Limiting·관측성 정책<br>4. **공통 가용성 고려**: 중앙 배치 시 SPOF 가능 → 다중화·분산배치·장애격리 적용 |
| **비교** | **EAI**<br>- 초점: 기업 내 이기종 앱·데이터·프로세스 통합<br>- 형태: P2P·허브·버스 등 복수 패턴<br><br>**ESB**<br>- 초점: SOA 서비스 중개·변환·오케스트레이션<br>- 형태: 논리 버스, 구현은 중앙·분산 가능<br><br>**API Gateway**<br>- 초점: 외부/클라이언트 API 진입점·정책 집행<br>- 형태: REST/gRPC 등 API 트래픽, 수평확장 가능 |
| **차별화** | **레거시-MSA 공존 환경 통합 아키텍처 전략**<br>1. **[답안 제언] 단계적 전환(Strangler Fig)**: 레거시 일괄전환 대신 신규서비스부터 API Gateway 경유 개발 → 점진적 레거시 연동 이관<br>2. **[답안 제언] ESB·API Gateway 병행운영**: 사내 대규모 배치·트랜잭션은 ESB 오케스트레이션 유지, 대외·모바일 연동은 API Gateway 분리운영 → 강점 병행활용<br>3. **[특정 제품 구현] 서비스 메시(Service Mesh) 확장**: API Gateway 남-북(N-S) 제어 넘어 서비스간 동-서(E-W) 트래픽까지 Istio 등으로 확장 → MSA 내부통신 인증·모니터링 세분화 |
