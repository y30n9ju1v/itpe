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
weight: 1
---

# [A] BCP·BIA와 재해복구시스템(DRS) 체계 서브노트

> **두음 머리에 박기 🧠**
> - **미·핫·웜·콜** (DRS 4유형: **미**러 → **핫** → **웜** → **콜**드, RTO/비용 순 감소)
> - **R·R·M·M / 국·대·행·일** (4대 지표: **R**TO·**R**PO·**M**TPD·**M**BCO / 공공 A1~A4: **국**가핵심·**대**국민필수·**행**정중요·**일**반)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **사업연속성계획(BCP), 사업영향분석(BIA), 재해복구시스템(DRS)** |
| **정의** | BCP는 재해 시 핵심 업무를 최소 시간 내 복구하는 계획(ISO 22301)이며, BIA로 MTPD·RTO·RPO를 도출하고 DRS로 기술적 복구를 구현한다. |
| **키워드** | ISO 22301, RTO/RPO, MTPD/MBCO, DRS(미·핫·웜·콜), 정보시스템 등급(A1~A4) |
| **개념도** | `[ BIA: MTPD·MBCO ] → [ 복구목표: RTO·RPO ] → [ DRS 구축(미·핫·웜·콜) ] → [ 훈련·개선(PDCA) ]` |
| **구성요소** | 1. **BIA(영향분석)**: 핵심업무 우선순위, MTPD(최대허용중단)·MBCO(최소서비스목표)·RTO/RPO 도출<br>2. **DRS 4유형**: Mirror(실시간·수분/RPO≈0) / Hot(수시간) / Warm(수일) / Cold(수주)<br>3. **구축 고려사항**: 동기/비동기 복제, 지리적 이격, 전환 자동화, 데이터 정합성 검증<br>4. **공공 등급별 기준(행안부 안정성 고시)**: A1(1h·Mirror) / A2(3~12h·Hot) / A3(1~5일·Warm) / A4(3주·Cold) |
| **비교** | **MTPD / MBCO (경영·서비스 관점)**<br>- MTPD: 사업 존속을 위한 최대 허용 중단 한계<br>- MBCO: 재해 시 유지해야 할 최소 서비스 수준<br><br>**RTO / RPO (시스템·데이터 관점)**<br>- RTO: 목표 복구 시간(얼마나 빨리 복구)<br>- RPO: 목표 복구 시점(허용 데이터 손실량) |
| **차별화** | 1. **[실무 패턴] 업무등급별 차등 DR(Tiering)**: 전사 Mirror 과잉투자 지양 → A1~A4 등급별 Mirror~Cold 차등 투자<br>2. **[답안 제언] 클라우드 Pilot Light DR**: 평시 최소 자원만 유지하고 재해 시 멀티리전 오토스케일링으로 비용 절감 |
