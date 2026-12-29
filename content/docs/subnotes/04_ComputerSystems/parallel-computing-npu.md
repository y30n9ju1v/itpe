---
title: "병렬 컴퓨팅 및 NPU AI 가속기"
date: 2026-07-11T11:37:56+09:00
tags: ["컴퓨터시스템", "컴퓨터구조", "병렬컴퓨팅", "Flynn분류", "NPU", "AI가속기", "GPU", "GPGPU", "서브노트"]
draft: false
past_exam_refs: ["PECS 134회 (parallel-computing)", "PECS 134회·PECS 137회 (cloud-ai-vs-ondevice-ai)", "PECS 134회·PECS 140회 (npu-neural-processing-unit)", "PEIM 134회·PECS 137회·PECS 140회 (high-bandwidth-memory)"]
core_topic_refs: ["caos/topic16-1"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 병렬 컴퓨팅 및 GPU·NPU AI 가속기 서브노트

> **두음 머리에 박기 🧠**
> - **SISD·SIMD·MISD·MIMD** (Flynn 4분류: 명령어·데이터 스트림 단일/다중 조합)
> - **맥·온·디·활·양** (NPU 5요소: **맥** MAC 어레이·**온**칩 SRAM·**디**MA·**활**성화·**양**자화)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **병렬 컴퓨팅(Flynn), GPU/GPGPU 및 NPU AI 가속기** |
| **정의** | 다수 코어로 연산을 분할하는 **병렬 컴퓨팅**, 대규모 병렬 연산용 **GPU(GPGPU)**, 딥러닝 행렬곱에 특화되어 전력효율(TOPS/W)이 높은 **NPU**를 아우르는 개념이다. |
| **키워드** | Flynn 분류, 암달의 법칙, SIMT/Warp, MAC 어레이, TOPS/W, INT8/INT4 |
| **개념도** | `[Flynn] SISD(단일) → SIMD(GPU/벡터) → MIMD(멀티코어·클러스터)`<br>`[NPU] 외부메모리 ─DMA→ 온칩 SRAM → MAC 어레이 → 활성화 유닛 → 출력` |
| **구성요소** | 1. **Flynn·암달의 법칙**: SISD/SIMD/MISD/MIMD; `S = 1/((1-P)+P/N)`로 직렬비율(1-P)이 상한 결정<br>2. **GPU/GPGPU**: 수천 CUDA Core·SM·Tensor Core, SIMT(Warp 32스레드, 분기 시 Warp Divergence), CUDA/ROCm<br>3. **NPU(맥·온·디·활·양)**: MAC 어레이, 온칩 SRAM, DMA, 활성화 함수, INT8/INT4 양자화<br>4. **메모리 구조**: 공유메모리(SMP, 캐시일관성) vs 분산메모리(클러스터, MPI, 높은 확장성) |
| **비교** | **GPU(범용 병렬)**: 수천~수만 SIMT 코어+HBM3(~4TB/s) / AI 학습·고성능 추론(고처리량)<br><br>**NPU(추론 특화)**: 수백~수천 MAC+온칩 SRAM+양자화 / 온디바이스·엣지 AI(TOPS/W 최우선) |
| **차별화** | 1. **[실무 패턴] 이기종 배치·Warp 최적화**: 제어=CPU, 학습=GPU(브랜치리스로 Divergence 회피), 엣지=NPU<br>2. **[답안 제언] 공유+분산 하이브리드**: 노드 내 공유메모리 + 노드 간 분산메모리(MPI/NCCL) 결합 |
