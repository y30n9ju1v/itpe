---
title: "카오스 엔지니어링 (Chaos Engineering)"
date: 2026-09-07T22:56:39+09:00
tags: ["pecs", "소프트웨어공학", "운영관리", "카오스엔지니어링", "SRE", "장애복원력", "가용성"]
draft: false
exam_pecs: ["140회"]
---

## 개요

카오스 엔지니어링은 운영 중인 분산 시스템에 의도적으로 장애를 주입하여 시스템의 복원력(Resilience)을 사전에 검증하는 실천 방법론이다. Netflix가 개발한 Chaos Monkey에서 유래했으며, "장애는 필연적으로 발생한다"는 전제 하에 실제 장애 발생 전 취약점을 능동적으로 발견한다.

## 핵심 내용

### 카오스 엔지니어링 원칙

1. **정상 상태(Steady State) 정의**: 시스템의 정상 동작을 나타내는 측정 가능한 지표(응답시간, 에러율 등) 설정
2. **가설 수립**: "이 장애가 발생해도 정상 상태가 유지될 것"이라는 가설 설정
3. **실제 장애 주입(Fault Injection)**: 운영/스테이징 환경에 실제와 유사한 장애 유발
4. **결과 관찰 및 학습**: 가설과 실제 결과의 차이 분석, 시스템 개선

### 실험 유형

| 유형 | 예시 |
|------|------|
| **인프라 장애** | 인스턴스 강제 종료, AZ(가용영역) 전체 차단 |
| **네트워크 장애** | 지연 주입, 패킷 손실, 네트워크 파티션 |
| **리소스 고갈** | CPU/메모리 사용률 인위적 급증 |
| **의존성 장애** | 특정 API·서비스 응답 지연/실패 시뮬레이션 |

### 대표 도구

| 도구 | 설명 |
|------|------|
| **Chaos Monkey** | Netflix, 무작위 인스턴스 종료 |
| **Gremlin** | 상용 카오스 엔지니어링 플랫폼, 다양한 장애 시나리오 제공 |
| **Litmus Chaos** | 쿠버네티스 네이티브 카오스 실험 도구 |
| **AWS Fault Injection Simulator** | AWS 관리형 장애 주입 서비스 |

### 실행 원칙(모범 사례)

- **최소 영향 반경(Blast Radius)**부터 시작: 소규모 실험 후 점진적 확대
- **운영 환경에서 실험**: 스테이징 환경은 실제 트래픽 패턴을 완전히 재현하지 못함
- **자동화된 롤백**: 실험 중 심각한 영향 감지 시 즉시 중단 장치 필수

## 실무 적용 예시

Netflix는 Chaos Monkey로 운영 중인 EC2 인스턴스를 무작위로 종료시켜, 특정 노드 장애에도 서비스가 자동 복구되는지 상시 검증함으로써 실제 장애 시 다운타임을 최소화한다.

## 출제 포인트

- 카오스 엔지니어링의 정의와 등장 배경(Netflix Chaos Monkey)
- 정상 상태 정의 → 가설 → 장애 주입 → 관찰의 4단계 프로세스
- SRE(Site Reliability Engineering)와의 관계

## 연관 개념

- [SLO와 에러 버짓]({{< relref "/docs/past-exams/02_SoftwareEngineering/05_SW_Quality/slo-error-budget" >}}) — 카오스 엔지니어링이 검증하는 신뢰성 목표
- [Five Nines 가용성]({{< relref "/docs/past-exams/04_ComputerSystems/06_InfraArchitecture/five-nines-availability" >}}) — 카오스 엔지니어링으로 검증하는 고가용성 목표
- [Chaos Engineering vs A/B 테스트]({{< relref "/docs/past-exams/02_SoftwareEngineering/03_Implementation_Testing/ab-testing" >}}) — 실험 기반 검증 방법론 비교

## 참고 기출

- 140회 1교시 11번 (PECS)
