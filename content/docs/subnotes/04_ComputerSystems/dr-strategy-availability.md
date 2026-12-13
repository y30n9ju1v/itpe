---
title: "재해복구 전략과 고가용성 목표지표 (DR Strategy, RTO/RPO, Five Nines)"
date: 2026-09-07T23:11:52+09:00
tags: ["컴퓨터시스템", "인프라아키텍처", "재해복구", "RTO", "RPO", "FiveNines", "가용성", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (five-nines-availability)", "PEIM 140회 (rto-rpo)", "PEIM 137회·PEIM 139회 (multi-region-active-active)", "PEIM 138회·PECS 135회 (fts-ha)"]
core_topic_refs: ["mgmt/topic10-1"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
---

# 재해복구 전략과 고가용성 목표지표 (DR Strategy, RTO/RPO, Five Nines) 서브노트

> **두음 머리에 박기 🧠**
> - **P·W·A** (DR 3대 전략 스펙트럼: **P**ilot Light, **W**arm Standby(Active-Passive), **A**ctive-Active)
> - **단·연·소·네** (가용성 위협 4요소: **단**일장애점(SPOF), **연**쇄장애(Cascading), **소**프트웨어 결함, **네**트워크 파티션)
> - **업·등·아·훈** (RTO/RPO 산정 4단계: **업**무영향분석(BIA), **등**급별 목표설정, **아**키텍처 선정, **훈**련·검증)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **재해복구 전략(DR Strategy: Pilot Light/Active-Passive/Active-Active), RTO/RPO, Five Nines 가용성** |
| **정의** | 복구 시간(**RTO**)·손실(**RPO**) 기준으로 Pilot Light·Warm Standby·Active-Active를 선택하는 **DR 전략**과, 연 5.26분 이내(99.999%) **Five Nines** 고가용성 목표이다. |
| **키워드** | RTO/RPO, Pilot Light/Warm Standby/Active-Active, Five Nines(99.999%), SPOF, MTBF/MTTR, BIA |
| **개념도** | `[ Backup&Restore ] → [ Pilot Light ] → [ Warm Standby(Active-Passive) ] → [ Active-Active ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;`(RTO/RPO 길다→≈0, 비용 낮음→최고)`<br>`[ 가용성등급 ] 99%(3.65일) → 99.9%(8.76h) → 99.99%(52.6분) → 99.999%(5.26분) → 99.9999%(31.5초)`<br>`가용성 = MTBF / (MTBF + MTTR)` |
| **구성요소** | 1. **RTO/RPO 정의**: RTO(재해~정상복구 허용 최대시간, 시간축) / RPO(허용가능 최대 데이터손실 시점, 데이터축) — BIA로 서비스등급별 산정(업·등·아·훈)<br>2. **DR 3전략(P·W·A)**: Pilot Light(핵심DB만 최소가동, RTO 수십분~수시간, RPO 수분~수십분, 비용낮음) / Warm Standby(축소규모 상시가동+트래픽전환, RTO 수분~수십분, RPO 수초~수분, 비용중간) / Active-Active(전체규모 양방향 실시간동기, RTO/RPO≈0, 비용최고)<br>3. **Five Nines 등급표**: 99%~99.9999% 연간 다운타임(3.65일→31.5초)<br>4. **계층별 이중화**: 네트워크(멀티ISP·BGP)/앱(Stateless·N+1)/DB(복제·자동Failover)/인프라(멀티AZ·멀티리전)/전원(UPS+발전기)<br>5. **위협 4요소(단·연·소·네)**: SPOF, 연쇄장애, 소프트웨어결함, 네트워크파티션(Split-brain) — MTBF/MTTR 정량평가·카오스엔지니어링·DR훈련으로 검증 |
| **비교** | **Pilot Light**<br>- 상시상태: 핵심요소만 최소가동<br>- RTO/RPO: 수십분~수시간 / 수분~수십분<br>- 비용: 낮음<br><br>**Warm Standby(Active-Passive)**<br>- 상시상태: 축소규모 가동(트래픽 미수신)<br>- RTO/RPO: 수분~수십분 / 수초~수분<br>- 비용: 중간<br><br>**Active-Active**<br>- 상시상태: 전체규모 양방향 트래픽 수신<br>- RTO/RPO: ≈0 / ≈0<br>- 비용: 최고 |
| **차별화** | **업무등급별 DR·가용성 계층화 투자전략**<br>1. **Tier별 차등 DR설계**: 미션크리티컬(결제 등)→Active-Active, 일반업무→Warm Standby/Pilot Light로 과잉투자 방지<br>2. **DR훈련·카오스엔지니어링 정례화**: 설계상 목표RTO/RPO와 실측치 괴리 사전검증, 장애주입으로 Failover 실동작 확인<br>3. **SPOF 우선제거 → 연쇄장애 차단**: 단일장애점 이중화 선행, 서킷브레이커·Bulkhead로 장애전파 차단 순으로 이중화 계층 설계 |
