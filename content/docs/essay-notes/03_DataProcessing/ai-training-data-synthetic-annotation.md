---
title: "AI 학습데이터·합성데이터·라벨링"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "AI학습데이터", "합성데이터", "ModelCollapse", "어노테이션"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/03_DataProcessing/ai-training-data-quality", "/docs/subnotes/03_DataProcessing/synthetic-data", "/docs/subnotes/03_DataProcessing/data-annotation"]
---

# AI 학습데이터·합성데이터·라벨링

> **출제 포인트**: 데이터 중심 AI(Data-Centric AI) 시대에 학습데이터 품질관리, 합성데이터 생성 기법 및 Model Collapse 방지, 라벨링 신뢰도 지표(Cohen's Kappa·Krippendorff's Alpha), 가명정보·Datasheets 체계를 통합 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: 원천·가공·합성 데이터를 적법성(개인정보보호법)·품질·라벨링 일관성 측면에서 기획~검증~문서화(Datasheets)까지 통제하는 AI 학습데이터 거버넌스 체계.
- **핵심 논지**: `가명정보 적법 수집 → 합성데이터 보완·Model Collapse 방어 → κ/α 라벨링 검증 → Datasheets 문서화`를 단일 파이프라인으로 통합해야 함.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | Data-Centric AI 전환, 품질·개인정보 제약 | 0.4p |
| II. 합성·Model Collapse | GAN·Diffusion·LLM·시뮬레이션, 붕괴 방어 | 0.8p |
| III. 라벨링·가명·검증 | $\kappa$·$\alpha$, 개보법 가명정보, 3축 검증·Datasheets | 0.9p |
| IV. 쟁점·개선 | Model Collapse, 라벨링 비용, 재식별 | 0.7p |
| V. 결론 | 고품질·합법 데이터 자산화 제언 | 0.2p |

## 2. 핵심 도식

```text
[원천] ─▶ [가명처리] ─┬─▶ [합성: GAN/Diffusion/LLM/시뮬레이션]
                     └─▶ [어노테이션: 이중라벨링·Active Learning·HITL]
                               ▼
[검증 게이트] 실데이터 혼합(Model Collapse 방어) · FID/TSTR/DCR·MIA · IAA(κ·α≥0.8) · Datasheets
```

## 3. 핵심 전개

### 3.1 합성데이터 4대 기법 및 Model Collapse

| 기법 | 적합 데이터 | 강점 / 한계 |
| :--- | :--- | :--- |
| **GAN** | 정형(CTGAN)·이미지 | 선명·고속 / 학습 불안정·Mode Collapse |
| **Diffusion** | 이미지·영상·오디오 | **고품질·다양성** / 느림·고연산 |
| **LLM 기반** | 텍스트·QnA·코드 | 지시·대화 대량 합성 / **환각·편향 증폭** |
| **시뮬레이션** | 자율주행·로보틱스 | 물리 정합·자동 라벨 / Sim-to-Real Gap |

- **Model Collapse**: 합성데이터 반복 재학습 시 분포 꼬리(다양성) 소실 → **실데이터 고정 혼합·HITL·Provenance 격리**로 방어.

### 3.2 라벨링 신뢰도·가명정보·3축 검증

- **Cohen's Kappa($\kappa$)**: $\frac{P_o-P_e}{1-P_e}$ (2인, `≥0.8` 우수) / **Krippendorff's Alpha($\alpha$)**: $1-\frac{D_o}{D_e}$ (3인↑·다척도·결측 허용).
- **가명정보·Datasheets·3축**: 개보법(추가정보 분리·재식별 금지) / Datasheets(ISO 42001 증적) / **충실도(FID)·유용성(TSTR)·프라이버시(DCR·MIA)**.

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **Model Collapse·암기 유출** | 합성물 혼입 / 모델 과적합 | Golden Real Set 분리·Provenance + **DCR·MIA 레드티밍** |
| **라벨링 불일치·비용 폭증** | 모호한 가이드·전수 수작업 | **이중 라벨링·Golden Set($\kappa,\alpha$)** + **Active Learning·HITL** |
| **재식별·유용성 저하** | 준식별자 추론 vs 과도 비식별 | k-익명성·**차분프라이버시(DP)** + **TSTR** 유용성 검증 |

## 5. 차별화 및 결론

- **차별화**: ① 2인($\kappa$) vs 다인·결측($\alpha$) 수식·용도 구분 ② **FID·TSTR·DCR/MIA** 3축 검증과 Model Collapse 방어 결합 ③ **Active Learning+HITL** 및 **AI-BOM·Datasheets** 감사 추적성 제언.
- **결론**: 적법한 가명처리·합성데이터 3축 검증·라벨링 신뢰도($\kappa,\alpha$)·Datasheets 문서화를 통합해 신뢰 가능한 AI 데이터 자산을 구축해야 한다.

## 연계 서브노트

- [AI 학습용 데이터 품질관리]({{< relref "/docs/subnotes/03_DataProcessing/ai-training-data-quality" >}})
- [합성데이터 (Synthetic Data)]({{< relref "/docs/subnotes/03_DataProcessing/synthetic-data" >}})
- [이미지 데이터 어노테이션]({{< relref "/docs/subnotes/03_DataProcessing/data-annotation" >}})
