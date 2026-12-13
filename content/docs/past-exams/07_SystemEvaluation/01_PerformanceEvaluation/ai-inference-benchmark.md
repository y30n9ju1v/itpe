---
title: "AI 추론 인프라 벤치마크 평가지표"
date: 2026-09-07T22:56:39+09:00
tags: ["pecs", "시스템평가", "성능평가", "AI추론", "벤치마크", "전력효율성", "MLPerf"]
draft: false
exam_pecs: ["140회"]
---

## 개요

AI 추론 인프라 벤치마크 평가지표는 AI 가속기·서버가 실제 추론 워크로드에서 달성하는 처리량·지연시간·전력효율을 표준화된 방법으로 측정하는 지표 체계다. 벤더 간 객관적 성능 비교와 인프라 투자 의사결정의 근거를 제공한다.

## 핵심 내용

### 벤치마크 평가지표 개발 의의

| 의의 | 설명 |
|------|------|
| **객관적 비교 기준 확립** | 벤더별 상이한 하드웨어(GPU/NPU/ASIC)를 동일 조건에서 비교 가능하게 함 |
| **투자 의사결정 지원** | TCO(총소유비용) 대비 성능을 정량화하여 인프라 도입 판단 근거 제공 |
| **기술 발전 촉진** | 공개 벤치마크 경쟁을 통해 하드웨어·소프트웨어 최적화 기술 발전 유도 |
| **워크로드 대표성 확보** | 실제 서비스 환경(LLM 추론, 이미지 생성 등)과 유사한 표준 시나리오로 현실적 성능 예측 |

### 주요 평가 지표

| 지표 | 설명 |
|------|------|
| **처리량(Throughput)** | 초당 처리 가능한 추론 요청 수 (Queries Per Second) |
| **지연시간(Latency)** | TTFT(첫 토큰까지 시간), TPOT(토큰당 생성시간) 등 |
| **정확도(Accuracy)** | 원본 모델 대비 양자화·최적화 후 정확도 손실 여부 |
| **전력 효율성** | 단위 연산당 소비전력, 성능/W |

### 전력 효율성 평가 지표

AI 추론 인프라의 전력 소비가 데이터센터 운영비의 핵심 요소로 부상하며, 전력 효율성 지표의 중요성이 커지고 있다.

| 지표 | 설명 |
|------|------|
| **성능/전력(Performance per Watt)** | 초당 추론 처리량 ÷ 소비전력 (TOPS/W와 유사한 개념) |
| **PUE (Power Usage Effectiveness)** | 데이터센터 총 전력 ÷ IT 장비 전력, 1.0에 가까울수록 효율적 |
| **에너지당 추론 수(Inferences per Joule)** | 1줄(Joule)의 에너지로 처리 가능한 추론 횟수 |
| **탄소 효율성(Carbon Efficiency)** | 추론당 탄소 배출량, ESG 관점의 확장 지표 |

### 대표 벤치마크 도구

| 벤치마크 | 특징 |
|----------|------|
| **MLPerf Inference** | MLCommons 주도, 산업 표준 AI 추론 벤치마크. Server/Offline 등 시나리오별 측정 |
| **TPCx-AI** | TPC의 AI 특화 벤치마크, End-to-End 파이프라인 평가 |

## 실무 적용 예시

데이터센터 운영사가 신규 AI 서버 도입 시 MLPerf Inference 결과를 기준으로 GPU·NPU 대안별 처리량과 성능/W를 비교해, 동일 전력 예산 내에서 최대 추론 처리량을 낼 수 있는 하드웨어를 선정한다.

## 출제 포인트

- 벤치마크 평가지표 개발의 의의(객관적 비교, 투자 판단 근거, 기술발전 촉진)
- 전력 효율성 지표(성능/W, PUE, 에너지당 추론 수)의 구성과 의미
- MLPerf 등 표준 벤치마크의 역할

## 연관 개념

- [IOPS와 Throughput]({{< relref "/docs/past-exams/07_SystemEvaluation/01_PerformanceEvaluation/iops-throughput" >}}) — 시스템 성능평가의 기본 지표 체계
- [TTFT/TPOT (LLM 성능지표)]({{< relref "/docs/past-exams/08_EmergingTech/01_AI_IoT_Cloud/ttft-tpot-llm-performance" >}}) — AI 추론 지연시간의 세부 지표
- [NPU]({{< relref "/docs/past-exams/04_ComputerSystems/02_HardwareSystems/01_HW_Design_Operation/npu-neural-processing-unit" >}}) — 전력 효율 평가의 대상이 되는 AI 가속기

## 참고 기출

- 140회 4교시 3번 (PECS)
