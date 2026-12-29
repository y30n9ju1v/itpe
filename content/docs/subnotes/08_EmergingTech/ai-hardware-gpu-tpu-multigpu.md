---
title: "AI 학습 하드웨어 (GPU·TPU) 및 멀티 GPU 분산학습"
date: 2026-07-11T11:38:09+09:00
tags: ["최신기술", "AI", "GPU", "TPU", "멀티GPU", "분산학습", "서브노트"]
draft: false
past_exam_refs: ["PEIM 138회·PECS 137회 (gpu-tpu)", "PEIM 134회·PECS 140회 (multi-gpu-training)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] AI 학습 하드웨어 (GPU·TPU) 및 멀티 GPU 분산학습 서브노트

> **두음 머리에 박기 🧠**
> - **CUDA·시스톨릭** (연산: GPU=**CUDA** Core(범용) vs TPU=**시스톨릭** Array(텐서 전용))
> - **데·모·파·텐 / 인·메·배·통** (병렬화: **데**이터·**모**델·**파**이프라인·**텐**서 / 고려: **인**터커넥트·**메**모리·**배**치·**통**신)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **AI 학습 프로세서(GPU/TPU) 및 멀티 GPU 분산학습** |
| **정의** | 범용 병렬 연산 **GPU**와 텐서 전용 ASIC **TPU**의 특성, 그리고 단일 GPU 한계를 넘어 초거대 모델을 학습하는 **멀티 GPU 분산학습** 기술이다. |
| **키워드** | CUDA vs Systolic Array, 3D 병렬화(DP/PP/TP), Ring All-reduce, DeepSpeed ZeRO, NVLink |
| **개념도** | `[GPU1~N: 미니배치 분산] → 그래디언트 → [Ring All-reduce(NCCL)] → 가중치 동기화`<br>`[인터커넥트] 노드 내 NVLink/NVSwitch  /  노드 간 InfiniBand·RoCE` |
| **구성요소** | 1. **GPU vs TPU**: CUDA Core·범용 생태계(GPU) vs Systolic Array·고전력효율(TPU)<br>2. **4대 병렬화**: 데이터(배치 분산)·모델/파이프라인(레이어·마이크로배치)·텐서(행렬 분할)<br>3. **DeepSpeed ZeRO**: 옵티마이저·그래디언트·파라미터 샤딩으로 조 단위 학습 지원<br>4. **Ring All-reduce(NCCL)**: Reduce-Scatter→All-gather 2단계 링 통신으로 대역폭 95%+ 활용 |
| **비교** | **GPU (CUDA 기반)**<br>- 범용 병렬 연산 / PyTorch·TensorFlow 생태계·유연성 우수<br><br>**TPU (ASIC 기반)**<br>- 텐서(행렬) 전용 / TensorFlow·JAX 중심, Pod 구성·FLOPS/Watt 우수 |
| **차별화** | 1. **[실무 패턴] 3D 병렬화+메모리 최적화**: DP+PP+TP로 Bubble 축소, Gradient Checkpointing·통신 오버랩 병행<br>2. **[답안 제언] AIDC 통신 병목 설계**: 노드 내 NVLink·노드 간 InfiniBand 계층화 및 이기종 혼합 지양 |
