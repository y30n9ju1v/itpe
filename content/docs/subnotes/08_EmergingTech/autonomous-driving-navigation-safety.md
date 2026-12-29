---
title: "자율주행(ADAS/ADS), AI 안전표준(ISO/PAS 8800) 및 자율운항선박"
date: 2026-07-11T11:38:09+09:00
tags: ["최신기술", "자율주행", "ADAS", "ADS", "ISO8800", "스마트선박", "MASS", "서브노트"]
draft: false
past_exam_refs: ["PECS 138회 (iso-pas-8800-ai-safety)", "PECS 138회 (adas-ads-autonomous-driving)", "PECS 138회·PECS 140회 (smart-ship-autonomous-navigation)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 자율주행(ADAS/ADS), AI 안전표준(ISO/PAS 8800) 및 자율운항선박 서브노트

> **두음 머리에 박기 🧠**
> - **인·판·제 / 26262·SOTIF·8800** (ADS: **인**지·**판**단·**제**어 / 표준: **26262**(결함)→**SOTIF**(한계)→**8800**(AI))
> - **차·선·자** (SAE ADS: L3 조건부(**차**량 요청) · L4 특정ODD(**선**택 무인) · L5 완전자율(**자**율))

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **자율주행 ADAS/ADS, AI 안전표준(ISO/PAS 8800), 자율운항선박(MASS)** |
| **정의** | 운전자 보조 **ADAS**와 시스템 주체 **ADS**(SAE J3016), 자율주행 AI 위험 규율 **ISO/PAS 8800**, 해상 **IMO MASS** 안전·보안 체계다. |
| **키워드** | SAE J3016 L0~5, ASIL/SOTIF/8800, ODD, IMO MASS L1~4, SAN/INS |
| **개념도** | `[안전] ISO 26262(결함) → ISO 21448(SOTIF) → ISO/PAS 8800(AI 편향·드리프트)`<br>`[ADS] 인지→판단→제어 / [MASS] L1(지원)→L2(원격·승선)→L3(무인)→L4(완전자율)` |
| **구성요소** | 1. **ADAS/ADS**: ADAS(AEB·LKAS·ACC) vs ADS 5요소(인지·판단·제어·HD맵·V2X)<br>2. **ISO/PAS 8800**: 설계(ASIL)→데이터→학습(XAI)→검증(시뮬+실도로)→ODD→드리프트 유지보수<br>3. **선박 SAN·INS**: SAN(항법·기관·안전 통합망), INS(ECDIS·RADAR·자동조타 통합)<br>4. **해상 보안**: 성숙도 5단계 + 7대 기술(IT/OT 망분리·MFA·TLS·NMEA IDS·서명패치·물리·Fail-safe) |
| **비교** | **ADAS (L0~2)**: 운전자 주체·책임 / 시스템 보조(AEB·LKAS·ACC)<br>**ADS (L3~5)**: 시스템 주체·개발사 책임 / L3 조건부~L5 완전자율 |
| **차별화** | 1. **[표준 권고] ODD 확대·드리프트 감시**: 제한 ODD 실증 후 확대, ISO/PAS 8800 실도로 드리프트 상시 재평가<br>2. **[실무 패턴] 선박 IT/OT 물리 분리**: IMO MSC-FAL.1/Circ.3 기반 업무·운항망 분리 및 위성·USB 통제 |
