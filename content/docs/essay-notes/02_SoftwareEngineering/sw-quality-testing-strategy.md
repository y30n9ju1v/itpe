---
title: "SW 품질보증·테스트 통합 전략"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "SQA", "ISO25010", "테스트기법", "DRE"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/sw-testing-fundamentals", "/docs/subnotes/02_SoftwareEngineering/iso-25010", "/docs/subnotes/02_SoftwareEngineering/sw-quality-assurance-inspection"]
---

# SW 품질보증·테스트 통합 전략

> **출제 포인트**: ISO/IEC 25010:2023(9대 특성)과 ISO/IEC 25019:2023(3대 특성) 품질모델, 화이트박스·블랙박스 테스트 기법, 결함제거효율(DRE) 및 Shift-Left/Right가 결합된 전 주기 SW 품질보증·테스트 전략을 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: SQA는 품질 목표·표준을 정의하고 정적 검증(인스펙션·SAST), 동적 테스트(단위~인수), 운영 관측성을 통합해 제품 품질을 보증하는 체계다.
- **핵심 논지**: 사후 결함 검출은 비용 폭증을 초래하므로 `ISO/IEC 25010:2023·25019:2023 목표화 → Test Pyramid·화이트/블랙박스 → CI 게이트 & Shift-Right → DRE = E/(E+D)` 폐루프를 내재화해야 함.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 품질 비용(CoQ)·조기 발견, SQA vs QC 구분 | 0.4p |
| II. 25010:2023 & 25019:2023 | 제품품질 9특성(**Safety 신설**), 사용품질 3특성 | 0.8p |
| III. 테스트 전략·기법·DRE | 화이트/블랙박스, Test Pyramid, 인스펙션, `DRE` | 0.9p |
| IV. 쟁점·개선·내재화 | 후반 압축, Flaky Test, 커버리지 맹신, QE 전환 | 0.7p |
| V. 결론 | Quality Engineering 전환 제언 | 0.2p |

## 2. 핵심 도식

```text
[ISO 25010:2023(9대)] + [25019:2023(3대)] ─▶ 정량 품질 목표
  ├─ Shift-Left: BDD → ATAM → Fagan 인스펙션·SAST → Test Pyramid(70:20:10)
  └─ Shift-Right: [CI 게이트(DRE)] ─▶ [Canary·SLO] ─▶ 운영 결함(D) 피드백 ↺
```

## 3. 핵심 전개

### 3.1 ISO/IEC 25010:2023 & 25019:2023 품질모델

- **25010:2023 (제품품질 9특성)**: 기능적합·성능효율·호환·**상호작용능력**(구 사용성)·신뢰·보안·유지보수·**유연성**(구 이식성)·**안전성(Safety, 신설)**.
- **25019:2023 (사용품질 3특성 분리)**: **유익성**(Beneficialness)·**위험회피성**(Freedom from risk)·**수용성**(Acceptability).

### 3.2 화이트/블랙박스 기법, 인스펙션 및 DRE

| 구분 | 화이트박스 (구조 기반) | 블랙박스 (명세 기반) |
| :--- | :--- | :--- |
| **기법** | 문장·분기·조건·**MC/DC**, 기초경로 | **동등분할·경계값·결정테이블·상태전이·페어와이즈** |
| **적합** | 단위·안전필수(ASIL D) | 시스템·인수·비기능 |

- **DRE**: $DRE = \frac{E}{E + D} \times 100\%$ (`E`: 출시 전 제거, `D`: 운영 유출, 목표 ≥95%, `Escape Rate = D/(E+D)`).
- **Fagan 인스펙션**: 중재자·작성자·낭독자·기록자·검토자 5역할로 실행 전 결함 60%+ 조기 검출.

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **후반 압축·E2E 편중** | 일정 지연 / Flaky Test 방치 | **Shift-Left**(BDD·인스펙션) + **Test Pyramid(70:20:10)**·Flaky 격리 |
| **커버리지 맹신·유출** | Assert 누락 / 운영 DB 복제 | **변이 테스트(Mutation)**·위험기반 + **가명처리·합성데이터** |
| **개발-QA 대립** | 결함 수 중심 상반 KPI | **Quality Engineering** 전환, 공동 KPI(**DRE·Escape Rate·CFR·MTTR**) |

## 5. 차별화 및 결론

- **차별화**: ① 2023 개정 **25010(9대·Safety 신설)**·**25019(3대 분리)** 반영 ② 인스펙션·화이트/블랙박스·Test Pyramid·**`DRE = E/(E+D)`** 폐루프 통합 ③ AI 시스템 대상 메타모픽·Shift-Right(Canary·SLO) 결합 제언.
- **결론**: 품질은 막판 검출이 아닌 전 주기 설계·검증 역량이며, 25010/25019 정량 목표와 Shift-Left/Right·DRE 폐루프로 고품질 SW를 확보해야 한다.

## 연계 서브노트

- [SW 테스트 기초 및 원칙]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-testing-fundamentals" >}})
- [ISO/IEC 25010 소프트웨어 품질모델]({{< relref "/docs/subnotes/02_SoftwareEngineering/iso-25010" >}})
- [소프트웨어 품질보증(SQA)과 인스펙션]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-quality-assurance-inspection" >}})
