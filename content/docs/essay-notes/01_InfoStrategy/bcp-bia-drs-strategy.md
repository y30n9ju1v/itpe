---
title: "BCP·BIA·DRS 통합 전략"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "BCP", "BIA", "DRS", "ISO22301"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/01_InfoStrategy/bcp-drs-business-continuity", "/docs/subnotes/04_ComputerSystems/dr-strategy-availability"]
---

# BCP·BIA·DRS 통합 전략

> **출제 포인트**: 업무영향분석(BIA)으로 도출한 복구목표(MTPD·RTO·RPO)를 근거로 최적의 DRS 유형과 운영·훈련 체계를 역산 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: BCP는 재해 시 핵심 업무 연속성 확보 계획(ISO 22301), BIA는 업무 우선순위·복구목표 산정, DRS는 이를 구현하는 기술적 복구 체계.
- **핵심 논지**: 일괄 Active-Active 과잉투자를 지양하고 `BIA → MTPD·RTO·RPO 역산 → Tier별 DRS·불변 백업 차등 배치 → 실측 전환·복귀 훈련`으로 연속성 아키텍처를 설계해야 함.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 복합재난·랜섬웨어 배경, BCP·BIA·DRS 관계(ISO 22301) | 0.4p |
| II. BIA·복구목표 타임라인 | MTPD·MBCO·RTO·RPO·WRT 타임라인 (`RTO+WRT ≤ MTPD`), 가용성 공식 | 0.8p |
| III. DRS 유형·백업 설계 | Mirror/Hot/Warm/Cold 비교, 동기/비동기 복제, 3-2-1-1-0 불변 백업 | 0.9p |
| IV. 쟁점·훈련·개선 | 상관위험, 문서형 BCP 한계, 불시 전환·원복(Failback) 훈련 | 0.7p |
| V. 결론 | 비용·위험 균형형 계층 회복탄력성 제언 | 0.2p |

## 2. 핵심 도식

```text
           [장애 T0]
────◄─ RPO ─►┼◄── RTO ──►◄─ WRT ─►──▶ 시간  (필수: RTO + WRT ≤ MTPD)
  (데이터손실)│ (IT 복구) (업무재개)
             │◄─────── MTPD ──────► [MBCO 이상 정상 가동]

[Tiering] BIA ──▶ Tier1: Mirror/Hot(동기·자동) | Tier2: Warm(비동기) | Tier3: Cold/3-2-1-1-0 백업
```

## 3. 핵심 전개

### 3.1 핵심 복구지표 및 가용성 공식

- **MTPD**(최대허용중단) · **MBCO**(최소 서비스 수준) · **RTO**(IT 복구시간) · **RPO**(데이터 손실 허용시점) · **WRT**(업무재개·검증시간).
- **가용성**: `A = MTBF / (MTBF + MTTR)` (Five Nines `99.999%` ≈ 연 다운타임 `5.26분`).
- **ISO 22301 PDCA**: Plan(BIA·RA) → Do(Runbook·DRS·훈련) → Check(실측·감사) → Act(개선).

### 3.2 DRS 4대 구축 유형 비교

| 구분 | Mirror Site | Hot Site | Warm Site | Cold Site |
| :--- | :--- | :--- | :--- | :--- |
| **운영/복제** | Active-Active / **동기** | Active-Standby / 준실시간 | HW 대기 / 주기 비동기 | 공간·전력만 / 오프라인 백업 |
| **RTO / RPO** | **수초~수분 / ≈0** | 수분~수시간 / 초~분 | 수시간~1일 / 수시간 | 수일~수주 / 1일↑ |
| **비용/적합** | 최상 / 금융원장·결제 | 상 / 기간계 ERP·인증 | 중 / 내부 행정·배치 | 하 / 비핵심·아카이브 |

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **상관위험·예산 폭증** | 동일 전력·통신망 공유 / 전 시스템 일괄 Mirror | 다중 권역·ISP 분산 + BIA Tier별 차등화·클라우드 Pilot Light |
| **문서형 BCP·원복 실패** | 형식적 도상훈련으로 실제 RTO 초과 | 연 1회 불시 **전환(Failover)·원복(Failback)** 실측 훈련·Split-brain 방지 |
| **랜섬웨어 백업 암호화** | 온라인·동일 계정 백업 저장소 | **3-2-1-1-0**(사본3·매체2·원격1·**WORM/에어갭1**·복원오류0) + 클린룸 검증 |

## 5. 차별화 및 결론

- **차별화**: ① `RTO + WRT ≤ MTPD` 부등식·MBCO를 타임라인에 명시 ② 장거리 동기복제 지연(RTT) 한계 → 비동기+저널링 및 `3-2-1-1-0` 불변 백업 결합 ③ Failback 역동기화·실측 RTO 달성률 KPI 제시.
- **결론**: 고가 Mirror 일괄 구축이 아닌 BIA 기반 합리적 목표 산정과 실측 훈련으로 검증된 전환·복귀 역량이 BCP·DRS의 본질이다.

## 연계 서브노트

- [BCP·BIA와 재해복구시스템(DRS) 체계]({{< relref "/docs/subnotes/01_InfoStrategy/bcp-drs-business-continuity" >}})
- [재해복구 전략과 고가용성 목표지표 (DR Strategy, RTO/RPO, Five Nines)]({{< relref "/docs/subnotes/04_ComputerSystems/dr-strategy-availability" >}})
