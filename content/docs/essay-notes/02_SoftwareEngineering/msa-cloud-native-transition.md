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

## 1. 답안 개요

**정의**: MSA(Microservices Architecture)는 비즈니스 도메인 단위로 독립 개발·배포·확장 가능한 소규모 서비스의 조합이며, 클라우드 네이티브는 컨테이너·오케스트레이션·서버리스·CI/CD·관측성을 결합해 탄력성과 회복탄력성을 극대화하는 아키텍처 패러다임이다.

**핵심 논지**: 조직·데이터 경계 없이 서비스만 쪼개면 '분산 모놀리스'로 실패하므로 `Conway의 법칙·DDD Bounded Context 분해 → Strangler Fig 점진 전환 → Saga·Transactional Outbox·CQRS 정합성 확보 → Circuit Breaker·Bulkhead·Retry 회복탄력성 내장`의 체계적 전환이 필수적이다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 모놀리식 한계, MSA·클라우드 네이티브 정의 및 12-Factor/CNCF 요소 | 0.4p |
| II. 서비스 분해 및 전환 전략 | Conway's Law, 역Conway 전략, DDD Bounded Context, Strangler Fig 패턴 | 0.8p |
| III. 분산 정합성 및 회복탄력성 | 2PC vs Saga(Choreography/Orchestration), CQRS·Event Sourcing, CB/Bulkhead/Retry | 0.9p |
| IV. 쟁점·개선방안 | 분산 모놀리스, 지연·비용 증가, 관측성 공백, DB 분리 로드맵 및 KPI | 0.7p |
| V. 결론 | 업무 복잡성·조직 성숙도에 비례한 실용적 MSA/모듈러 모놀리스 제언 | 0.2p |

## 3. 핵심 도식

```text
                [클라이언트 / 모바일·웹]
                          │
                          ▼  (Strangler Fig: 경로별 점진 라우팅)
             ┌─────────────────────────┐
             │ [API Gateway / Ingress] │──▶ (구 모놀리식 레거시: 단계 축소)
             └────────────┬────────────┘
         ┌────────────────┼────────────────┐
         ▼                ▼                ▼
┌────────────────┐ ┌─────────────┐ ┌──────────────────┐
│ 주문 Service   │ │ 결제 Service│ │ 배송 Service     │  [Service Mesh]
│ (Circuit Brk · │ │ (Saga 참여) │ │ (Bulkhead·Retry) │  mTLS · Trace ·
│  Outbox Table) │ └──────▲──────┘ └────────▲─────────┘  Timeout 제어
└───────┬────────┘        │                 │
        ▼ (Event 발행)    │                 │
  [Order DB] ──▶ [Event Broker (Kafka)] ────┘  (Choreography / Orchestration)
                      │
                      ▼  (CQRS Read Model Projection)
               [조회 전용 DB / 검색엔진]
```

## 4. 상세 전개

### 4.1 분산 트랜잭션: 2PC vs Saga 패턴 비교

| 구분 | 2PC (Two-Phase Commit) | Saga — Choreography | Saga — Orchestration |
| :--- | :--- | :--- | :--- |
| **정합성 모델** | **강한 일관성(ACID)** | 최종 일관성(BASE) | 최종 일관성(BASE) |
| **동작 방식** | Prepare → Commit 락 대기 | 도메인 이벤트 발행·구독 연쇄 | **중앙 오케스트레이터** 상태·보상 지시 |
| **장점** | 단일 트랜잭션처럼 단순 구현 | 서비스 결합도 낮음·단순 흐름 유리 | **복잡한 흐름·보상·모니터링 명확** |
| **단점** | 코디네이터 SPOF·락 경합·확장성↓ | 순환 의존·흐름 추적 어려움 | 오케스트레이터 집중화 위험 |

- **Transactional Outbox + 멱등성**: DB 갱신과 이벤트 발행을 동일 로컬 트랜잭션으로 Outbox 테이블에 기록 후 CDC/릴레이로 브로커 전송, 소비자는 `Idempotency Key`로 중복 처리 방지.
- **CQRS & Event Sourcing**: 쓰기(Command)와 읽기(Query) 모델·DB를 분리해 대규모 조회·분석 부하를 격리하고, 상태 대신 불변 이벤트 로그를 저장해 감사 추적·시점 복원·재투영을 지원.

### 4.2 회복탄력성(Resilience) 4대 핵심 패턴

| 패턴 | 핵심 메커니즘 | 방지하는 장애 |
| :--- | :--- | :--- |
| **Circuit Breaker** | 실패율 임계 초과 시 Open(즉시 실패/Fallback)→Half-Open 복구 탐지 | 느린 하위 서비스로 인한 **연쇄 장애(Cascading Failure)** |
| **Bulkhead** | 서비스/테넌트별 스레드 풀·커넥션 풀 격리 | 특정 기능 폭주가 전체 시스템 자원 고갈 |
| **Retry + Backoff + Jitter** | 지수 백오프·무작위 지연(Jitter)·최대 횟수 제한 | 일시적 네트워크 오류 복구 + 재시도 폭풍(Thundering Herd) 방지 |
| **Timeout / Deadline** | 요청별 상한 시간 강제 전파 | 무한 대기·큐 적체로 인한 지연 폭주 |

- **Conway의 법칙 & 역Conway(Inverse Conway Maneuver)**: 시스템 아키텍처는 조직의 의사소통 구조를 닮으므로, 먼저 Bounded Context 중심의 교차기능 팀(Stream-aligned)으로 조직을 재편해 건강한 서비스 경계를 유도한다.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **분산 모놀리스(성능·배포 최악화)** | 공유 DB 유지, 서비스 간 과도한 동기 체인 호출 | **Database-per-Service**, 비동기 이벤트 분리, 필요 시 과분할 대신 **모듈러 모놀리스** 유지 |
| **전환 중 대규모 장애·사업 중단** | 일괄 재구축(Big-Bang) 전환 시도 | **Strangler Fig 패턴**으로 저위험·고변동 도메인부터 점진 이관, Shadow 트래픽 검증 |
| **분산 장애 원인 추적 불가** | 수십 개 서비스로 로그·예외 분산 | **OpenTelemetry** 분산 추적(`Trace ID`), Service Mesh(mTLS·메트릭) 표준화 |
| **서버리스·MSA 운영비/클라우드 요금 급증** | 과도한 컨테이너·상시 리소스·교차 AZ 통신비 | K8s HPA/VPA·Scale-to-Zero 서버리스 혼용, **FinOps** 비용 가시화·트래픽 토폴로지 최적화 |
| **데이터 정합성 불일치 사고** | 보상 트랜잭션 실패·중복 메시지 처리 | **멱등성 보장**, DLQ(Dead Letter Queue)+재처리 자동화, 주기적 대사(Reconciliation) 배치 |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: 단순 MSA 찬양을 피하고 **CNCF 클라우드 네이티브 원칙** 및 **Conway의 법칙·DDD Bounded Context** 로 전환 타당성부터 점검하는 실무적 시각을 제시한다.
- **일반적 실무 패턴**: 분산 정합성에서 `2PC → Saga(Choreography vs Orchestration) + Transactional Outbox + 멱등성 + 보상 트랜잭션`을 빠짐없이 연결하고, 회복탄력성 패턴에 **Jitter(재시도 폭풍 방지)** 까지 언급한다.
- **답안 제언**: 모든 시스템에 MSA를 일괄 적용하지 말고 **소규모·고결합 업무는 모듈러 모놀리스로 시작**하고 변경 빈도·확장성 요구가 큰 도메인만 Strangler Fig로 분리하는 **진화적 아키텍처(Evolutionary Architecture)** 를 제언한다.

## 7. 결론

MSA와 클라우드 네이티브 전환은 컨테이너 도구를 도입하는 기술 프로젝트가 아니라 도메인 경계·조직 구조·분산 데이터 운영 방식을 재설계하는 아키텍처 혁신이다. Conway의 법칙과 DDD로 경계를 세우고 Saga·CQRS와 회복탄력성 패턴, 점진적 Strangler Fig 전환을 결합해 확장성과 안정성을 동시에 확보해야 한다.

## 연계 서브노트

- [MSA 아키텍처]({{< relref "/docs/subnotes/02_SoftwareEngineering/msa-architecture" >}})
- [클라우드 네이티브 및 서버리스]({{< relref "/docs/subnotes/08_EmergingTech/cloudnative-serverless" >}})
