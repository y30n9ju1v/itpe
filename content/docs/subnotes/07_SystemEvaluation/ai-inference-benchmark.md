---
title: "AI 추론 인프라 벤치마크 평가지표"
date: 2026-09-07T23:12:17+09:00
tags: ["시스템평가", "성능평가", "AI추론", "벤치마크", "전력효율성", "MLPerf", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (ai-inference-benchmark)", "PECS 140회 (iops-throughput)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
---

# AI 추론 인프라 벤치마크 평가지표 서브노트

> **두음 머리에 박기 🧠**
> - **객·투·기·워** (벤치마크 개발 의의: **객**관적 비교기준 확립, **투**자 의사결정 지원, **기**술발전 촉진, **워**크로드 대표성 확보)
> - **처·지·정·전** (주요 평가지표: **처**리량 Throughput, **지**연시간 Latency, **정**확도 Accuracy, **전**력효율성)
> - **성·P·에·탄** (전력효율 세부지표: **성**능/전력(성능÷W), **P**UE, **에**너지당 추론수(IPJ), **탄**소효율성)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **AI 추론 인프라 벤치마크 평가지표 (AI Inference Benchmark)** |
| **정의** | AI 추론 인프라 벤치마크는 AI 가속기와 서버가 실제 추론 워크로드에서 달성하는 처리량·지연시간·전력효율을 표준화된 방식으로 측정하는 지표 체계이다. 벤더 간 객관적 성능 비교와 인프라 투자 판단의 근거로 활용된다. |
| **키워드** | MLPerf Inference, TPCx-AI, TTFT/TPOT, 성능/W, PUE, TCO |
| **개념도** | **[ AI 추론 벤치마크 측정 흐름 ]**<br>`[ GPU/NPU/ASIC 가속기 ] ──➔ [ 표준 워크로드 실행 (LLM추론·이미지생성 등) ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[ 처리량(QPS)·지연(TTFT/TPOT)·정확도·전력효율(성능/W, PUE) 동시측정 ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[ 벤더 간 비교 → TCO 대비 성능 산정 → 인프라 도입 의사결정 ]` |
| **구성요소** | 1. **처리량(Throughput)**: 초당 처리 추론요청수(QPS) 측정<br>2. **지연시간(Latency)**: TTFT(첫토큰까지시간)·TPOT(토큰당생성시간)<br>3. **정확도(Accuracy)**: 양자화·최적화 후 원본모델 대비 정확도손실 여부<br>4. **전력효율**: 성능/W, PUE(총전력÷IT장비전력), 에너지당추론수(IPJ), 탄소효율성<br>5. **대표도구**: MLPerf Inference(Server/Offline 시나리오), TPCx-AI(E2E파이프라인) |
| **비교** | **기존 HW벤치마크 (SPECint/tpmC)**<br>- 대상: CPU정수연산·OLTP트랜잭션 등 정형워크로드<br>- 지표: 단일 성능수치(처리속도) 중심<br><br>**AI 추론벤치마크 (MLPerf 등)**<br>- 대상: LLM추론·이미지생성 등 실서비스 유사 시나리오<br>- 지표: 처리량+지연+정확도+전력효율 통합평가, TCO 연계 |
| **차별화** | **AI 인프라 도입 성능/전력 최적화 실무 로드맵**<br>1. **TCO기반 하드웨어 선정**: MLPerf 결과로 GPU·NPU 대안별 처리량·성능/W 비교 → 동일전력예산 내 최대처리량 하드웨어 채택<br>2. **정확도손실 SLA 관리**: 양자화 최적화 시 Accuracy 벤치마크 병행측정 → 손실허용치 사전정의<br>3. **ESG 연계 전력KPI화**: PUE·탄소효율성 데이터센터 운영 KPI 반영 → 전력비·탄소배출 동시절감 |
