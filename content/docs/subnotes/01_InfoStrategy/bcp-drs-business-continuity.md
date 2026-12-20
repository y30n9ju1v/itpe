---
title: "BCP·BIA와 재해복구시스템(DRS) 체계"
date: 2026-07-12T15:23:43+09:00
tags: ["정보전략", "IT경영", "BCP", "DRS", "RTO", "RPO", "BIA", "서브노트"]
draft: false
past_exam_refs: ["PEIM 140회 (rto-rpo)"]
core_topic_refs: ["mgmt/topic10-1", "mgmt/topic10-4", "mgmt/topic10-2", "mgmt/topic10-3"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
---

# BCP·BIA와 재해복구시스템(DRS) 체계 서브노트

> **두음 머리에 박기 🧠**
> - **미·핫·웜·콜** (DRS 4대 유형: **미**러사이트 ➔ **핫**사이트 ➔ **웜**사이트 ➔ **콜**드사이트, RTO/RPO/비용 순 감소)
> - **R·R·M·M** (BCP 4대 핵심지표: **R**TO 복구시간, **R**PO 복구시점, **M**TPD 최대허용중단, **M**BCO 최소연속성목표)
> - **국·대·행·일** (공공 정보시스템 4등급 A1~A4: **국**가핵심(A1) → **대**국민필수(A2) → **행**정중요(A3) → 국민·행정**일**반(A4))

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **사업연속성계획(BCP, Business Continuity Planning), 사업영향분석(BIA), 재해복구시스템(DRS)** |
| **정의** | BCP는 재해 시 핵심 업무를 무중단 또는 최소 시간 내 복구하는 통합 계획(ISO 22301)이다. BIA는 업무 중단 영향을 분석해 MTPD·MBCO 등 복구 목표를 도출하며, DRS는 RTO·RPO 목표를 구현하는 기술적 복구 체계이다. |
| **키워드** | ISO 22301, RTO/RPO, MTPD/MBCO, DRS 4유형(미러/핫/웜/콜드), 행정기관 정보시스템 안정성 고시 |
| **개념도** | `[ BCP 거버넌스 ] ➔ [ BIA 분석 ] ──MTPD/MBCO/RTO/RPO 도출──➔ [ 복구전략 수립 ] ➔ [ DRS 구축(미·핫·웜·콜) ] ➔ [ 훈련·개선(PDCA) ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[ 공공 정보시스템 등급(A1~A4: 국·대·행·일) ] ──➔ [ 등급별 RTO 차등: A1 1h이내(미러) / A2 3~12h(핫) / A3 1~5일(웜) / A4 3주이내(콜드) ]` |
| **구성요소** | 1. **BCP 프레임워크**: 거버넌스(정책·조직)-분석(BIA/RA)-전략/계획(자원확보)-실행/검증(훈련·감사), ISO 22301 기반 PDCA 구조<br>2. **BIA 핵심 도출사항**: 핵심업무 우선순위(Tier1~3), MTPD(최대허용중단기간), RTO/RPO, MBCO(최소사업연속성목표), 자원요구사항<br>3. **BCP 6대 핵심지표**: RTO(목표복구시간, 시스템관점), RPO(목표복구시점, 데이터관점), MTPD(최대허용중단기간, 사업존속관점), MBCO(최소사업연속성목표, 서비스품질관점), RCO(자원관점), RSO(범위관점)<br>4. **DRS 4대 유형**: Mirror Site(실시간동기화, RTO 수분·RPO≈0, 비용최상) / Hot Site(준실시간복제, RTO 수시간, 비용상) / Warm Site(주기적백업, RTO 수일, 비용중) / Cold Site(최소설비, RTO 수주, 비용하)<br>5. **DRS 구축 핵심 고려사항**: 데이터복제방식(동기/비동기), 지리적 이격거리, 네트워크이중화, 전환자동화 수준, 데이터정합성검증, 인력/거버넌스, 비용최적화(Tiering)<br>6. **공공 정보시스템 등급별 DR 기준(행정안전부 안정성 고시 A1~A4)**: A1 국가핵심(RTO 1h이내, Mirror) / A2 대국민필수(RTO 3~12h, Hot) / A3 행정중요(RTO 1~5일, Warm) / A4 국민·행정일반(RTO 3주이내, Cold) *(※ A1~A4 등급 분류와 SLA 목표치·99.92%/2h 등 추진안 지표는 별도 구분)* |
| **비교** | **MTPD (최대허용중단기간)**<br>- 관점: 사업존속(경영) 관점<br>- 의미: 언제까지 반드시 복구해야 하는가의 상한선<br><br>**MBCO (최소사업연속성목표)**<br>- 관점: 서비스품질 관점<br>- 의미: 최악상황에서도 지켜야 할 최소 서비스라인<br><br>**RTO (목표복구시간)**<br>- 관점: 시스템/서비스 관점, 얼마나 빨리 복구할 것인가<br><br>**RPO (목표복구시점)**<br>- 관점: 데이터 관점, 얼마나 최근 데이터까지 복구할 것인가 |
| **차별화** | **레거시·클라우드 혼재환경 DR 등급별 투자최적화 전략**<br>1. **[일반적 실무 패턴] 업무등급별 차등 DR 투자(Tiering)**: 전체 Mirror Site 적용 시 과잉투자 → BIA 업무등급(Tier1~3)별 1등급 Mirror/Hot, 3등급 Warm/Cold 차등구축, 투자대비 리스크관리 효율화<br>2. **[답안 제언] 클라우드 리전 활용 DR 비용절감**: 온프레미스 Cold Site 대비 멀티리전 백업·오토스케일링 → 재해 시만 확장하는 Pilot Light 방식으로 절감<br>3. **[표준·공식 권고] RTO/RPO-공공등급 기준 연계검증**: 안정성고시 A1~A4 등급별 RTO기준(1h/3~12h/1~5일/3주) 확정 → DRS유형 역산 → 법정기준 미달 감사지적 리스크 사전차단 |
