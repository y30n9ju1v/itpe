---
title: "RTO와 RPO (Recovery Time/Point Objective)"
date: 2026-09-07T22:59:25+09:00
tags: ["peim", "컴퓨터시스템및정보통신", "인프라아키텍처", "RTO", "RPO", "재해복구", "BCP"]
draft: false
exam_peim: ["140회"]
---

## 개요

RTO(Recovery Time Objective)와 RPO(Recovery Point Objective)는 재해복구(DR) 전략 수립의 두 핵심 목표 지표다. RTO는 "얼마나 빨리 복구할 것인가"(시간 축), RPO는 "얼마나 오래된 데이터까지 손실을 허용할 것인가"(데이터 축)를 정의하며, 두 지표를 기준으로 적절한 DR 아키텍처(Active-Active, Active-Passive, Pilot Light 등)를 선택한다.

## 핵심 내용

### RTO (Recovery Time Objective)

- **정의**: 재해 발생 시점부터 서비스가 정상 복구되기까지 허용 가능한 최대 시간
- **의미**: 목표 RTO가 짧을수록(0에 가까울수록) 더 높은 비용의 이중화·자동전환 아키텍처 필요
- **결정 요인**: 서비스 중단 시 비즈니스 영향도(매출 손실, SLA 위반 페널티 등)

### RPO (Recovery Point Objective)

- **정의**: 재해 발생 시점 기준으로 허용 가능한 최대 데이터 손실 시점(마지막 백업/복제 시점과의 시간 간격)
- **의미**: 목표 RPO가 짧을수록 더 빈번한(또는 실시간) 데이터 복제·백업 필요
- **결정 요인**: 데이터 손실이 비즈니스에 미치는 영향(금융 거래 등은 near-zero RPO를 목표로 설정)

### RTO/RPO와 DR 전략의 관계

```
복구 시간축(RTO) ←──────────────→ 데이터축(RPO)
   길다                                    짧다
Cold Backup → Pilot Light → Warm Standby(Active-Passive) → Hot Standby/Active-Active
```

| DR 전략 | 목표 RTO | 목표 RPO | 비용 |
|---------|---------|---------|------|
| 백업/복원(Backup & Restore) | 수 시간~수일 | 수 시간~수일 | 최저 |
| Pilot Light | 수십 분~수 시간 | 수 분~수십 분 | 낮음 |
| Warm Standby(Active-Passive) | 수 분~수십 분 | 수 초~수 분 | 중간 |
| Active-Active | near-zero 목표 (수 초~수 분) | near-zero 목표 (복제 방식에 따라 상이) | 최고 |

### 산정 절차

1. 업무영향분석(BIA, Business Impact Analysis)로 서비스별 중요도 산정
2. 서비스 등급별 목표 RTO/RPO 설정 (Tier 1: 미션크리티컬, Tier 2/3: 일반업무)
3. 목표 지표에 맞는 DR 아키텍처·복제 방식 선정
4. 정기적 DR 훈련(Failover Test)으로 실제 달성 가능 여부 검증

## 실무 적용 예시

금융권 거래 시스템은 데이터 유실을 최소화하는 **near-zero RPO**(예: 동기식 복제·이중 원장 검증 등)를 목표로 Active-Active 구성을 검토하는 반면 *(물리적·네트워크 한계로 절대적 무유실은 보장되지 않음)*, 사내 인트라넷 게시판 같은 비핵심 시스템은 RTO 수 시간, RPO 수 시간의 백업/복원 전략으로 비용을 절감한다.

## 출제 포인트

- RTO(시간)와 RPO(데이터 손실 허용 범위)의 정의를 명확히 구분
- 목표 RTO/RPO 수준에 따른 DR 전략(Cold~Active-Active) 스펙트럼 서술
- BIA 기반 서비스 등급별 차등 목표 설정 절차

## 연관 개념

- [DR 전략: Active-Passive와 Pilot Light]({{< relref "/docs/past-exams/04_ComputerSystems/06_InfraArchitecture/dr-strategy-active-passive-pilot-light" >}}) — RTO/RPO에 대응하는 구체적 DR 아키텍처 비교
- [다중지역 Active-Active]({{< relref "/docs/past-exams/04_ComputerSystems/06_InfraArchitecture/multi-region-active-active" >}}) — near-zero RTO/RPO를 목표로 하는 최고 등급 DR 아키텍처
- [FTS/HA]({{< relref "/docs/past-exams/04_ComputerSystems/06_InfraArchitecture/fts-ha" >}}) — 단일 지역 내 고가용성과의 차이

## 참고 기출

- 140회 3교시 1번 (PEIM)
