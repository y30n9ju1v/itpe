---
title: "기능안전성 및 ISO 26262"
date: 2026-07-11T11:14:19+09:00
tags: ["소프트웨어공학", "기능안전", "ISO26262", "ASIL", "FMEA", "FTA", "서브노트"]
draft: false
past_exam_refs: ["PECS 134회 (iso-26262-asil)"]
core_topic_refs: ["se/topic14-4", "se/topic14-2"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 기능안전성 및 ISO 26262 서브노트

> **두음 머리에 박기 🧠**
> - **S·E·C** (ASIL 3요소: **S**everity 심각도(S0~S3), **E**xposure 노출(E0~E4), **C**ontrollability 통제성(C0~C3))
> - **F·F·H / 수·설·시** (안전분석: **F**MEA 상향·**F**TA 하향·**H**AZOP / V-모델: 요구**수**행·안전**설**계·안전**시**험)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **기능 안전성 (Functional Safety) 및 자동차 국제표준 ISO 26262** |
| **정의** | 전기·전자(E/E) 시스템의 오작동·고장으로 인한 위험을 방지하는 기능안전성 원칙과, 이를 양산 차량 E/E 시스템에 적용한 자동차 국제표준 ISO 26262다. |
| **키워드** | ASIL(QM·A~D), HARA(S·E·C), FMEA(상향), FTA(하향), FMEDA(SPFM/LFM), IEC 61508 |
| **개념도** | `[ 아이템 정의 ] → [ HARA(S·E·C) ] → [ ASIL(QM~D) ] → [ 안전설계(HW/SW) ] → [ FMEA·FTA·FMEDA 검증 ]` |
| **구성요소** | 1. **HARA & ASIL**: 오작동 시나리오별 S(심각도)·E(노출)·C(통제성) 결합으로 QM 및 ASIL A~D(최고) 도출<br>2. **FMEA(상향·귀납·정성)**: 개별 부품 고장이 상위 시스템에 미치는 영향 분석<br>3. **FTA(하향·연역·정량/정성)**: 최상위 장애로부터 하위 결함 조합을 트리 구조로 역추적<br>4. **FMEDA(HW 정량평가)**: 무작위 고장률 통제를 위한 SPFM(단일점 고장률)·LFM(잠재 고장률) 산정 |
| **비교** | **IEC 61508 (전산업 표준)**<br>- 대상: 전 산업 전기/전자/PE 안전관련 시스템<br>- 지표: SIL 1~4등급<br><br>**ISO 26262 (자동차 특화)**<br>- 대상: 3.5톤 이하 양산차 E/E 시스템<br>- 지표: ASIL A~D등급(D 최고) |
| **차별화** | 1. **[표준 권고] ASIL D SW 검증 의무화**: 정적 분석 MISRA-C 100% 준수 + 동적 분석 **MC/DC 커버리지 100%** 입증<br>2. **[실무 패턴] HW·SW 다중 방어**: SW(MPU 메모리보호·CRC·워치독·이중화) + HW FMEDA(SPFM ≥ 99%·LFM ≥ 90%) 확보 |
