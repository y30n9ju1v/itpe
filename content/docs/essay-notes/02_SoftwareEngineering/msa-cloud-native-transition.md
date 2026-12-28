---
title: "MSA·클라우드 네이티브 전환 전략"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "MSA", "클라우드네이티브", "Saga", "CQRS"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/msa-architecture", "/docs/subnotes/08_EmergingTech/cloudnative-serverless"]
---

# MSA·클라우드 네이티브 전환 전략

> **출제 포인트**: 모놀리식 레거시의 MSA·클라우드 네이티브 전환 시 Conway의 법칙·DDD 기반 분해, 분산 데이터 정합성(2PC vs Saga, CQRS/Event Sourcing), 장애 전파 차단 패턴 및 단계적 전환 전략을 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: MSA는 도메인별 독립 개발·배포·확장 가능한 소규모 서비스 조합이며, 클라우드 네이티브는 컨테이너·오케스트레이션·서버리스·CI/CD·관측성으로 탄력성을 극대화하는 아키텍처다.
- **핵심 논지**: 조직·데이터 경계 없는 분할은 '분산 모놀리스'로 실패하므로 `Conway·DDD Bounded Context 분해 → Strangler Fig 점진 전환 → Saga·Outbox·CQRS → CB·Bulkhead·Retry` 전환이 필수다.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 모놀리식 한계, MSA·클라우드 네이티브(CNCF·12-Factor) | 0.4p |
| II. 분해·전환 전략 | Conway·역Conway, DDD Bounded Context, Strangler Fig | 0.8p |
| III. 정합성·회복탄력성 | 2PC vs Saga, Outbox·CQRS, CB/Bulkhead/Retry+Jitter | 0.9p |
| IV. 쟁점·개선방안 | 분산 모놀리스, 빅뱅 위험, 관측성·FinOps·정합성 대사 | 0.7p |
| V. 결론 | 진화적 아키텍처(모듈러 모놀리스→MSA) 제언 | 0.2p |

## 2. 핵심 도식

```text
[Client] ─▶ [API Gateway (Strangler Fig)] ─▶ (구 모놀리식: 단계 축소)
               ├──▶ [주문(CB·Outbox)] ─▶ [Order DB] ─▶ [Kafka(Saga)] ─▶ [CQRS Read DB]
               └──▶ [결제(Bulkhead)] / [배송(Retry+Jitter)]  [Service Mesh: mTLS·OTel]
```

## 3. 핵심 전개

### 3.1 분산 트랜잭션: 2PC vs Saga 비교

| 구분 | 2PC | Saga — Choreography | Saga — Orchestration |
| :--- | :--- | :--- | :--- |
| **방식/정합** | ACID / Prepare→Commit 락 | BASE / 이벤트 연쇄 | BASE / **중앙 오케스트레이터** |
| **장단점** | 단순 / SPOF·확장성↓ | 저결합 / 추적 어려움 | **복잡 흐름·보상 명확** / 집중화 |

- **Transactional Outbox + 멱등성**: DB 갱신·이벤트 기록을 로컬 트랜잭션으로 묶고 CDC 릴레이 전송, `Idempotency Key`로 중복 방지.
- **CQRS & Event Sourcing**: 쓰기·읽기 모델 분리로 부하 격리, 불변 이벤트 로그로 감사·재투영 지원.

### 3.2 회복탄력성 4대 패턴 및 역Conway

- **4대 패턴**: **Circuit Breaker**(연쇄 장애 차단), **Bulkhead**(풀 격리), **Retry+Backoff+Jitter**(재시도 폭풍 방지), **Timeout**(무한 대기 차단).
- **역Conway**: Bounded Context 중심 교차기능 팀 선재편으로 건강한 서비스 경계 유도.

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **분산 모놀리스·빅뱅 장애** | 공유 DB·동기 체인 / 일괄 전환 | **Database-per-Service**·비동기 분리 + **Strangler Fig**·Shadow 검증 |
| **관측성 공백·비용 폭증** | 로그 분산 / 상시 리소스·교차 AZ | **OpenTelemetry(`Trace ID`)**·Mesh + HPA/서버리스·**FinOps** 최적화 |
| **데이터 불일치 사고** | 보상 실패·중복 메시지 | **멱등성 보장**·DLQ 재처리 + 주기적 대사(Reconciliation) 배치 |

## 5. 차별화 및 결론

- **차별화**: ① Conway·DDD Bounded Context로 전환 타당성 점검 ② `2PC → Saga + Outbox + 멱등성 + 보상`과 **Jitter** 완결 연결 ③ **모듈러 모놀리스로 시작해 고변동 도메인만 분리하는 진화적 아키텍처** 제언.
- **결론**: MSA·클라우드 네이티브 전환은 도메인 경계·조직·분산 데이터 운영 혁신이며, DDD·Saga/CQRS·회복탄력성과 Strangler Fig 결합이 핵심이다.

## 연계 서브노트

- [MSA 아키텍처]({{< relref "/docs/subnotes/02_SoftwareEngineering/msa-architecture" >}})
- [클라우드 네이티브 및 서버리스]({{< relref "/docs/subnotes/08_EmergingTech/cloudnative-serverless" >}})
