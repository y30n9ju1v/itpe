---
title: "AI 추론 인프라 벤치마크 평가지표"
date: 2026-09-07T23:12:17+09:00
tags: ["시스템평가", "성능평가", "AI추론", "벤치마크", "전력효율성", "MLPerf", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (ai-inference-benchmark)", "PECS 140회 (iops-throughput)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-19"
weight: 1
---

# [A] AI 추론 인프라 벤치마크 평가지표 서브노트

> **두음 머리에 박기 🧠**
> - **처·지·정·전** (4대 평가지표: **처**리량 Throughput · **지**연시간 Latency · **정**확도 Accuracy · **전**력효율성)
> - **성·에 / P** (시스템 전력: **성**능/W · **에**너지/추론 / 데이터센터 시설: **P**UE)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **AI 추론 인프라 벤치마크 평가지표 (AI Inference Benchmark)** |
| **정의** | AI 가속기와 서버가 실제 추론 워크로드에서 달성하는 처리량·지연시간·정확도·전력효율을 표준화된 방식으로 측정하는 지표 체계로, 벤더 간 객관적 비교와 인프라 투자 판단의 근거다. |
| **키워드** | MLPerf Inference, Server/Offline, TTFT/TPOT, 성능/W, PUE(시설), TPCx-AI(E2E) |
| **개념도** | `[ GPU/NPU/ASIC + 서버 ] → [ 표준 추론 워크로드 ] → [ 처리량·지연·정확도·시스템 전력 ]`<br>`[ 시설 지표 ] PUE·탄소효율(TCO 결합)  /  [ E2E 플랫폼 ] TPCx-AI(데이터·학습·서빙)` |
| **구성요소** | 1. **처리량·지연시간**: QPS·tokens/s(Server/Offline), 요청 지연·TTFT·TPOT(백분위수·부하조건 병기)<br>2. **정확도 기준**: 표준 워크로드별 품질 임계치(예: 99%·99.9% of FP32) 충족 여부<br>3. **시스템 전력·시설**: 벽전력 기반 평균전력·에너지/추론·성능/W(시스템) vs PUE·탄소효율(시설)<br>4. **벤치마크 범위**: MLPerf Inference(추론 전용) vs TPCx-AI(데이터관리·학습·스코어링·서빙 E2E) |
| **비교** | **기존 HW 벤치마크 (SPECint/tpmC)**<br>- 정형 워크로드(CPU 정수·OLTP) 대상, 단일 처리속도 중심<br><br>**AI 추론 벤치마크 (MLPerf 등)**<br>- LLM 추론·생성 등 실서비스 유사 시나리오, 처리량+지연+정확도+전력효율 통합 평가 |
| **차별화** | 1. **[실무 패턴] TCO 기반 가속기 선정**: MLPerf의 성능/W와 PUE를 결합해 동일 전력예산 내 최대 처리량 GPU/NPU 채택<br>2. **[답안 제언] 양자화 정확도 SLA 병행**: FP8/INT4 최적화 시 Accuracy 임계치와 TTFT/TPOT를 동시 관리 |
