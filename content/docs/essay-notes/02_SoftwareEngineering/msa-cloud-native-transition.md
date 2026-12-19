---
title: "MSA·클라우드 네이티브 전환 전략"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "MSA", "클라우드네이티브", "DDD", "StranglerFig"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/msa-architecture", "/docs/subnotes/08_EmergingTech/cloudnative-serverless"]
---

# MSA·클라우드 네이티브 전환 전략

> **출제 포인트**: MSA를 기술 유행이 아니라 독립 배포가 필요한 비즈니스 경계와 조직 운영모델의 변화로 설명한다.

## 1. 답안 개요

**정의**: MSA는 비즈니스 역량별로 작고 자율적인 서비스를 구성해 독립 개발·배포·확장하는 아키텍처이며, 클라우드 네이티브는 컨테이너·오케스트레이션·DevOps·관측성으로 이를 운영한다.

## 2. 전환 도식

```text
[모놀리스 분석]
  → 도메인/변경결합도/트랜잭션 분석
  → Bounded Context·서비스 경계
  → Strangler API·이벤트 분리
  → 데이터 소유권 분리
  → 독립 CI/CD·SRE 운영
```

## 3. 권장 목차

1. 전환 배경과 목표: 출시속도·확장성·장애격리
2. 목표 아키텍처: API Gateway, Service Mesh, Event Bus, 서비스별 DB
3. 단계적 전환: 후보선정→추출→동기화→트래픽 전환→레거시 제거
4. 난제: 분산 트랜잭션·관측성·테스트·조직 인지부하
5. 거버넌스: 플랫폼 엔지니어링·Golden Path·FinOps

## 4. 핵심 설계 결정

| 쟁점 | 선택지 | 판단 기준 |
| :--- | :--- | :--- |
| 서비스 경계 | DDD Bounded Context | 변경 결합도·팀 책임 |
| 통신 | REST/gRPC vs Event | 즉시응답·결합도·재처리 |
| 트랜잭션 | Saga·Outbox·보상 | 일관성 요구·실패 복구 |
| 데이터 | 서비스별 DB | 자율성·중복·분석 요구 |
| 배포 | K8s·Serverless | 제어수준·부하패턴·운영역량 |

## 5. 실패 패턴과 개선

- 분산 모놀리스 → DB·릴리스·조직 책임까지 분리
- 과도한 서비스 세분화 → 팀 인지부하와 변경빈도로 크기 조정
- 동기 호출 사슬 → 이벤트·캐시·비동기와 Timeout/Circuit Breaker
- 관측 불가능 → 로그·메트릭·트레이스와 상관 ID 표준화
- 플랫폼 복잡도 전가 → IDP와 셀프서비스 Golden Path 제공

## 6. 결론

MSA 전환의 목표는 서비스 개수 증가가 아니라 변경의 독립성과 장애의 국소화다. 비즈니스 경계, 데이터 소유권, 팀 구조, 운영 자동화를 함께 전환해야 효과가 난다.

## 연계 서브노트

- [MSA 아키텍처]({{< relref "/docs/subnotes/02_SoftwareEngineering/msa-architecture" >}})
- [클라우드 네이티브·서버리스]({{< relref "/docs/subnotes/08_EmergingTech/cloudnative-serverless" >}})
