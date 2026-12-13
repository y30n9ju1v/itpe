---
title: "DR 전략: Active-Active, Active-Passive, Pilot Light 비교"
date: 2026-09-07T22:59:25+09:00
tags: ["peim", "컴퓨터시스템및정보통신", "인프라아키텍처", "재해복구", "PilotLight", "ActivePassive", "DR전략"]
draft: false
exam_peim: ["140회"]
---

## 개요

재해복구(DR) 아키텍처는 목표 RTO/RPO 수준과 비용 사이의 균형에 따라 Active-Active, Active-Passive(Warm Standby), Pilot Light 등으로 구분된다. 클라우드 네이티브 환경에서도 무중단 설계만으로는 지역(Region) 단위 재해에 대응할 수 없어, 별도의 DR 사이트 전략 수립이 필수적이다.

## 핵심 내용

### 세 가지 DR 전략 비교

| 구분 | Pilot Light | Active-Passive(Warm Standby) | Active-Active |
|------|-------------|-------------------------------|----------------|
| **DR 사이트 상태** | 핵심 구성요소(DB 등)만 최소 가동, 나머지는 미가동 | 축소된 규모로 상시 가동(트래픽 미수신) | 전체 규모로 상시 가동(트래픽 수신) |
| **데이터 복제** | 핵심 데이터만 지속 복제 | 지속적 복제(준실시간) | 실시간 양방향 동기화 |
| **장애 시 조치** | 나머지 리소스를 신속 프로비저닝 후 스케일업 | 트래픽 전환(Failover) + 스케일업 | 즉시 트래픽 재라우팅(스케일업 불필요) |
| **RTO** | 수십 분~수 시간 | 수 분~수십 분 | 수 초 이내(≈0) |
| **RPO** | 수 분~수십 분 | 수 초~수 분 | ≈0 |
| **비용** | 낮음(최소 리소스만 상시 가동) | 중간 | 높음(양쪽 모두 풀 스펙 상시 운영) |
| **비유** | 보일러의 점화용 불씨(Pilot Light)처럼 최소한만 켜둠 | 예열된 대기 상태 | 두 곳 모두 완전 가동 |

### 전략별 상세

**Pilot Light**
- DB·핵심 마스터 데이터만 DR 리전에 지속 복제하여 "불씨"만 유지
- 장애 시 애플리케이션 서버·로드밸런서 등 나머지 인프라를 신속히 기동(Infrastructure as Code 활용)
- 평상시 비용 최소화가 목적이나, 완전 기동까지 시간 소요

**Active-Passive(Warm Standby)**
- DR 사이트가 축소된 규모(Scaled-down)로 상시 실행 중이나 실제 트래픽은 받지 않음
- 장애 시 트래픽 전환과 함께 필요 용량으로 신속 스케일업
- Pilot Light보다 빠른 복구, Active-Active보다 저비용

**Active-Active**
- 두 사이트 모두 동시에 실제 트래픽을 처리(부하분산)
- 한쪽 장애 시 즉시 나머지가 전체 트래픽 흡수 → RTO/RPO 최소화
- 데이터 일관성 유지(충돌 해결)가 가장 큰 기술적 과제

### 전략 선택 기준

1. 목표 RTO/RPO 수준 (미션크리티컬 여부)
2. 예산 제약 (상시 이중 운영 비용 감당 가능 여부)
3. 데이터 일관성 요구 수준 (강한 일관성 vs 최종 일관성 허용)
4. 트래픽 패턴 및 지역별 사용자 분포

## 실무 적용 예시

전자상거래 플랫폼은 결제·주문 시스템에 Active-Active를 적용해 무중단을 보장하고, 사용 빈도가 낮은 백오피스 관리 시스템은 Pilot Light로 비용을 절감하는 계층화된 DR 전략을 운영한다.

## 출제 포인트

- 세 전략을 상시 가동 범위와 복제 방식 기준으로 스펙트럼상에 배치하여 비교
- 각 전략의 RTO/RPO/비용 트레이드오프
- 클라우드 네이티브 무중단 아키텍처와 DR 전략의 관계(가용성 vs 재해복구는 별개 개념)

## 연관 개념

- [RTO/RPO]({{< relref "/docs/past-exams/04_ComputerSystems/06_InfraArchitecture/rto-rpo" >}}) — DR 전략 선택의 기준이 되는 목표 지표
- [다중지역 Active-Active]({{< relref "/docs/past-exams/04_ComputerSystems/06_InfraArchitecture/multi-region-active-active" >}}) — Active-Active 아키텍처의 기술 요소 상세
- [FTS/HA]({{< relref "/docs/past-exams/04_ComputerSystems/06_InfraArchitecture/fts-ha" >}}) — 단일 리전 내 고가용성과의 개념 구분

## 참고 기출

- 140회 3교시 1번 (PEIM)
