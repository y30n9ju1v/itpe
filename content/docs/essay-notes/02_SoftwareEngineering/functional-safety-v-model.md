---
title: "기능안전·V모델·안전성 검증"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "기능안전", "ISO26262", "SOTIF", "MC/DC"]
draft: false
priority: "C"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/functional-safety-iso26262", "/docs/subnotes/02_SoftwareEngineering/sil-hil-testing", "/docs/subnotes/02_SoftwareEngineering/mcdc-coverage"]
---

# 기능안전·V모델·안전성 검증

> **출제 포인트**: ISO 26262·IEC 61508·DO-178C·ISO 21448(SOTIF) 표준 체계를 비교하고, ASIL 기반 HARA 분석부터 V-모델 검증(MIL→SIL→PIL→HIL) 및 MC/DC 커버리지까지 통합 안전성 검증 전략을 논하라.

## 1. 답안 개요

**정의**: 기능안전(Functional Safety)은 전기·전자(E/E) 시스템의 오작동(Malfunction)으로 인한 인명·재산 피해를 수용 가능한 위험 수준 이하로 낮추는 안전성 보증 체계이며, V-모델 개발·검증과 다층 시뮬레이션(XiL)·고신뢰 커버리지(MC/DC)를 통해 요구사항부터 구현까지 양방향 추적성을 입증한다.

**핵심 논지**: 자율주행·AI 융합 시스템에서는 하드웨어 고장·SW 결함(ISO 26262)뿐 아니라 고장 없는 센서·알고리즘 성능 한계(ISO 21448 SOTIF)까지 발생하므로 `HARA·ASIL 등급화 → V-모델 좌·우측 양방향 추적 → MIL→SIL→PIL→HIL 단계적 검증 → ASIL D 필수 MC/DC 커버리지`를 일관된 안전 논증(Safety Case)으로 통합해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 임베디드·자율주행 안전 사고 위험, 기능안전 vs SOTIF 구분 | 0.4p |
| II. 핵심 안전 표준 및 HARA·ASIL | IEC 61508·ISO 26262·DO-178C·ISO 21448 비교, HARA(S·E·C)→ASIL A~D/QM | 0.8p |
| III. V-모델 검증(XiL) 및 MC/DC | MIL→SIL→PIL→HIL 단계별 검증, 구조적 커버리지(Statement/Branch/MC/DC) | 0.9p |
| IV. 쟁점·개선·보안/AI 연계 | 검증 비용·장비 병목, 비결정성 AI 안전 논증, 사이버보안(ISO 21434) 결합 | 0.7p |
| V. 결론 | 고장 안전과 의도 기능 안전을 통합한 증거 기반 안전성 보증 제언 | 0.2p |

## 3. 핵심 도식

```text
[좌측: 설계·분해 (Verification)]                 [우측: 통합·검증 (Validation)]
 항목정의 · HARA(S·E·C) → ASIL A~D  ◄──────────►  실차/인수 시험 · Safety Case
         │                                                ▲
   시스템 안전요구(FSR/TSR)         ◄──────────►   HIL (실시간 ECU + 플랜트 시뮬)
         │                                                ▲
     SW 안전요구·아키텍처           ◄──────────►   PIL (타깃 프로세서 실행 검증)
         │                                                ▲
    SW 상세설계 · 모델/코드         ◄──────────►   SIL (호스트 C코드) / MIL (모델)
         └────── [양방향 요구 추적성 · MC/DC 100%(ASIL D)] ──────┘
```

## 4. 상세 전개

### 4.1 산업별 핵심 안전 표준 비교

| 표준 | 적용 도메인 | 위험/보증 등급 | 핵심 특징 |
| :--- | :--- | :--- | :--- |
| **IEC 61508** | 산업 일반(플랜트·로봇) | **SIL 1~4** | 모든 기능안전 표준의 모(母)표준 |
| **ISO 26262** | **자동차 E/E 시스템** | **QM, ASIL A~D** | 시스템·HW·SW 고장/결함 기반, **HARA·V-모델·MC/DC** |
| **DO-178C** | **항공기 탑재 SW** | **DAL A~E** | 엄격한 인증·독립 검증, DAL A에서 MC/DC 필수 |
| **ISO 21448 (SOTIF)** | **자율주행·ADAS 의도 기능** | 알려진/미지 위험 시나리오 | **고장 없는 상태**의 센서 한계·오인식·AI 성능 부족 통제 |

### 4.2 HARA/ASIL 결정 및 MIL→SIL→PIL→HIL 검증 비교

- **HARA(위험원 분석 및 위험평가) 3요소**: **S**(Severity 심각도 S0~S3) × **E**(Exposure 노출도 E0~E4) × **C**(Controllability 제어가능성 C0~C3) → 최고 위험 조합(S3·E4·C3)이 **ASIL D**(가장 엄격), 저위험은 **QM**(품질관리 수준).
- **XiL 단계별 검증 체계**:

| 단계 | 실행 대상 | 실행 환경 | 주요 검증 목적 |
| :--- | :--- | :--- | :--- |
| **MIL (Model-in-the-Loop)** | 제어 알고리즘 모델 | Simulink 등 시뮬레이터 | 초기 로직·요구사항 타당성 저비용 검증 |
| **SIL (Software-in-the-Loop)** | 생성/작성된 SW 코드 | 개발 PC(호스트 OS) | 코드 결함·정적분석·**단위테스트·MC/DC** |
| **PIL (Processor-in-the-Loop)** | 타깃 컴파일 바이너리 | 실제 타깃 MCU/평가보드 | 실행시간·메모리·고정소수점 수치 오차 |
| **HIL (Hardware-in-the-Loop)** | **실제 ECU + I/O** | 실시간 플랜트 시뮬레이터 | 극한·결함주입·센서/액추에이터 실시간 응답 |

- **MC/DC (Modified Condition/Decision Coverage)**: 복합 조건문에서 ① 모든 진입/출구, ② 모든 결정(Decision) 참/거짓, ③ 각 원자 조건(Condition) 참/거짓, ④ **다른 조건을 고정한 상태에서 해당 조건 하나만으로 전체 결정 결과가 독립적으로 바뀌는 경우**를 검증 (ASIL D·DAL A 필수).

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **실차·HIL 검증 비용 및 기간 폭증** | 물리 장비 확보·극한 시나리오 재현 한계 | **시뮬레이션 Shift-Left**(MIL/SIL 자동화) + 가상 주행 수백만 km 병행, 핵심 Edge Case만 HIL 집중 |
| **AI/딥러닝 블랙박스의 안전 논증 한계** | 전통적 MC/DC·결정론적 코드 검증 불가 | **ISO 21448(SOTIF)·ISO/PAS 8800** 적용, ODD(운행설계영역) 한정, 안전 모니터(Safety Cage)·이중화 |
| **기능안전과 사이버보안 충돌** | 보안 패치·암호화 지연이 실시간 안전에 영향 | **ISO/SAE 21434(TARA)** 와 ISO 26262 공동 분석, OTA 무결성 검증·실시간성 예산 보장 |
| **양방향 요구 추적성 누락·문서 부채** | 수작업 엑셀 관리로 코드 변경 미반영 | ALM 도구(DOORS/Codebeamer 등) 연동 **자동 RTM·CI 회귀테스트·커버리지 증적 생성** |
| **MC/DC 수치 달성에만 치우친 형식 테스트** | 의미 없는 단정문·단순 분기 통과 | 변이 테스트(Mutation)·요구기반 경계값·결함주입(Fault Injection) 병행 |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: **ISO 26262(ASIL A~D/QM)**, **IEC 61508(SIL)**, **DO-178C(DAL)**, **ISO 21448(SOTIF)** 4대 표준의 차이를 "오작동 고장 안전 vs 고장 없는 의도 기능 안전"으로 명확히 구분해 기술사급 깊이를 확보한다.
- **일반적 실무 패턴**: **V-모델**의 각 계층을 **MIL→SIL→PIL→HIL** 및 **Statement→Branch→MC/DC** 커버리지 요구수준(예: ASIL D는 MC/DC 필수)과 일대일로 매핑해 실무 검증 절차를 구체화한다.
- **답안 제언**: 소프트웨어 정의 차량(SDV)·자율주행 환경에서는 정적 V-모델 단발 검증을 넘어 **ODD 모니터링·OTA 안전 업데이트·사이버보안(ISO 21434)** 이 결합된 **지속적 안전성 보증(Continuous Safety Case)** 체계를 제언한다.

## 7. 결론

기능안전은 오류가 발생하지 않기를 기대하는 품질 활동이 아니라 위험을 정량화하고 구조적 증거(Safety Case)로 입증하는 공학 규율이다. ISO 26262와 SOTIF를 결합한 HARA·ASIL 설계, V-모델과 MIL→SIL→PIL→HIL의 단계적 자동 검증, ASIL D 수준의 MC/DC 커버리지를 체계적으로 정착시켜 미래 모빌리티·제어 시스템의 생명 안전을 보증해야 한다.

## 연계 서브노트

- [기능안전성 및 ISO 26262]({{< relref "/docs/subnotes/02_SoftwareEngineering/functional-safety-iso26262" >}})
- [SIL과 HIL 테스팅]({{< relref "/docs/subnotes/02_SoftwareEngineering/sil-hil-testing" >}})
- [MCDC & 커버리지]({{< relref "/docs/subnotes/02_SoftwareEngineering/mcdc-coverage" >}})
