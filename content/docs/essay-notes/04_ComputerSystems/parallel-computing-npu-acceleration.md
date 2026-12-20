---
title: "병렬컴퓨팅·GPU/NPU 가속"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "병렬컴퓨팅", "Amdahl", "GPU", "NPU"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/04_ComputerSystems/parallel-computing-npu", "/docs/subnotes/04_ComputerSystems/hbm-cxl-pim", "/docs/subnotes/04_ComputerSystems/pollacks-rule-multicore"]
---

# 병렬컴퓨팅·GPU/NPU 가속

> **출제 포인트**: Flynn 분류, **Amdahl vs Gustafson 법칙**과 Pollack의 법칙, Systolic Array·Warp Divergence·저정밀도 연산(FP8/BF16/INT8)을 근거로 CPU·GPU·TPU·NPU 이종 가속 컴퓨팅 아키텍처를 비교·설계하라.

## 1. 답안 개요

**정의**: 병렬컴퓨팅 및 AI 가속기 아키텍처는 단일 코어의 전력·복잡도 한계(Pollack의 법칙)를 넘어 다수의 연산기(SIMD/SIMT/Systolic Array)와 저정밀도 포맷(FP8·BF16·INT8)을 활용해 대규모 행렬·벡터 연산의 처리량과 전력당 성능(Perf/W)을 극대화하는 구조이다.

**핵심 논지**: 병렬 코어 수만 무한정 늘려도 직렬 구간(Amdahl의 법칙)과 Warp 분기 발산·메모리 병목 때문에 효율이 급락하므로 `Amdahl/Gustafson 정량 한계 분석 → 워크로드별 GPU/TPU/NPU 최적 배치 → Systolic Array·저정밀도 양자화·Warp 정렬 최적화`를 결합해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 무어/데나드 스케일링 둔화, **Pollack의 법칙**과 이종 가속기 전환 | 0.4p |
| II. Flynn 분류 · Amdahl vs Gustafson | SISD·SIMD·MISD·MIMD, **`S = 1/((1-P)+P/N)` vs Gustafson** 비교 | 0.8p |
| III. GPU·TPU·NPU · Systolic · 정밀도 | 3대 가속기 비교표, **Systolic Array**, **Warp Divergence**, FP8/BF16/INT8 | 0.9p |
| IV. 쟁점·개선방안 | SW 생태계(CUDA 종속), 양자화 정확도 손실, 메모리 병목 및 KPI | 0.7p |
| V. 결론 | FLOPS 경쟁에서 전력당 유효 처리량(TOPS/W·MFU) 중심 설계 제언 | 0.2p |

## 3. 핵심 도식

```text
[병렬 확장 법칙]
  • Amdahl   (고정 문제 크기):  S(N) = 1 / ((1 - P) + P / N)  → 상한 = 1/(1-P)
  • Gustafson(확장 문제 크기):  S(N) = (1 - P) + N · P = N - (1 - P)(N - 1)
  • Pollack  (단일 코어 한계):  성능 ∝ √(면적/복잡도) → 멀티코어/가속기 필연

[TPU / NPU: Systolic Array 데이터 흐름 (행렬곱 GEMM)]
     입력(Activation) ──▶ [PE] ──▶ [PE] ──▶ [PE]   (DRAM 재접근 최소화,
                            │        │        │     이웃 PE 간 직접 전달!)
     가중치(Weight)   ──▶ [PE] ──▶ [PE] ──▶ [PE]
                            ▼        ▼        ▼
                          부분합 누적 → 출력(Output)
```

## 4. 상세 전개

### 4.1 Flynn 분류 및 병렬 성능 법칙

- **Flynn 4대 분류**: **SISD**(단일 CPU) · **SIMD**(벡터/AVX·행렬) · **MISD**(결함허용 항공 다중검증) · **MIMD**(멀티코어·분산 클러스터) *(GPU는 SIMD를 스레드 모델로 확장한 **SIMT**)*.
- **Amdahl의 법칙 (Strong Scaling, 고정 문제 크기)**:
  $$S(N) = \frac{1}{(1 - P) + \frac{P}{N}}$$
  *(예: 병렬화 비율 $P=0.9$이면 코어 $N \to \infty$여도 최대 속도향상은 **10배**에 수렴 → 직렬 구간 10%가 병목!)*
- **Gustafson의 법칙 (Weak Scaling, 문제 크기 비례 확장)**:
  $$S(N) = N - (1 - P)(N - 1) = (1 - P) + P \cdot N$$
  *(대규모 AI/시뮬레이션은 자원이 늘면 데이터·모델도 키우므로 실무 확장성을 더 현실적으로 설명)*
- **Pollack의 법칙**: 단일 프로세서의 면적·전력을 2배로 키워도 성능은 약 $\sqrt{2}$(약 1.4배) 증가에 그침 → 소형 다수 코어·전용 가속기(ASIC/NPU) 채택의 이론적 근거.

### 4.2 GPU vs TPU vs NPU 비교 및 저정밀도 연산 포맷

| 구분 | GPU (SIMT) | TPU (ASIC/Systolic) | NPU (추론/엣지 ASIC) |
| :--- | :--- | :--- | :--- |
| **핵심 구조** | 수천 CUDA/Tensor Core | **Systolic Array(MXU)** + HBM | MAC 배열 + 경량 온칩 SRAM |
| **강점** | **학습·추론 범용성 최상**, CUDA 생태계 | 대규모 행렬곱(GEMM) **Perf/W 우수** | **초저전력·저지연 추론(TOPS/W)** |
| **한계** | 전력 소모·가격·**CUDA 종속** | Google/XLA 생태계 제약 | 학습 부적합, 동적 모델·연산자 호환 제약 |

| 수치 포맷 | 비트 구조 (부호/지수/가수) | 핵심 특징·활용 |
| :--- | :--- | :--- |
| **FP32 / FP16** | 1/8/23 · 1/5/10 | 높은 정밀도 / FP16은 지수 범위 좁아 오버플로 주의(Loss Scaling) |
| **BF16** | 1/**8**/7 | FP32와 **동일 지수 범위** → 안정적 LLM 학습 표준 |
| **FP8 (E4M3/E5M2)** | 8-bit 부동소수점 | **차세대 학습·추론 표준** (메모리 절반·처리량 2배) |
| **INT8 / INT4** | 정수 양자화 | **추론·엣지 NPU** 전력/대역폭 최소화 (PTQ/QAT 정확도 보정) |

- **Warp Divergence (워프 분기 발산)**: GPU의 32개 스레드(Warp)가 동일 명령어(SIMT)를 실행할 때 `if-else` 분기가 갈리면 양쪽 경로를 **직렬(순차) 실행** 해 처리량이 급감 → 조건문 제거·데이터 정렬·마스크 연산으로 완화.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **CUDA 생태계 종속으로 NPU 전환 어려움** | 커널·라이브러리가 특정 벤더 API에 결합 | **Triton · OpenXLA · ONNX · MLIR** 개방형 중간표현·컴파일러 계층 도입 |
| **저정밀도(FP8/INT4) 양자화 정확도 붕괴** | 이상치(Outlier) 채널 클리핑·누적 오차 | **QAT(양자화 인식 학습)**, AWQ/GPTQ·혼합 정밀도(중요 계층 BF16 유지) |
| **Warp Divergence·불균형 메모리 병합 접근** | 불규칙 제어 흐름·비연속(Uncoalesced) 메모리 접근 | 데이터 구조 재배치(SoA), **Warp-friendly 커널**, Shared Memory 타일링 |
| **Amdahl 직렬 구간(전처리·동기화) 병목** | CPU 데이터 로딩·집합통신 대기 | **GDS·비동기 파이프라이닝·커널 융합(Kernel Fusion/FlashAttention)** |
| **가속기 연산 유닛 대비 메모리 대역폭 부족** | Arithmetic Intensity 낮은 Memory-Bound 연산 | **HBM·온칩 SRAM 재사용**, Systolic Dataflow 최적화, Rooflining 모델 분석 |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: **Amdahl 공식($1/((1-P)+P/N)$)** 과 **Gustafson 공식**, **Pollack의 법칙($\propto\sqrt{\text{면적}}$)**, **Flynn 분류** 를 정확한 수식·예시로 대조한다.
- **일반적 실무 패턴**: GPU(**SIMT·Warp Divergence**) vs TPU/NPU(**Systolic Array 데이터 재사용**)의 마이크로아키텍처 차이와 **BF16·FP8·INT8** 선택 기준을 실무적으로 매칭한다.
- **답안 제언**: AI 가속기 도입 평가 시 피크 TOPS/FLOPS 마케팅 수치가 아닌 **Roofline 모델 기반 실효 활용률(MFU), 지연(TTFT/TPOT), 전력당 성능(TOPS/W)** 및 컴파일러 개방성(MLIR/Triton)을 핵심 기준으로 삼을 것을 제언한다.

## 7. 결론

병렬컴퓨팅과 AI 가속의 미래는 단일 만능 칩이 아니라 학습(GPU/TPU)·추론(NPU)·제어(CPU)의 전략적 이종 조합에 달려 있다. Amdahl/Gustafson 법칙으로 확장 한계를 계산하고, Systolic Array·저정밀도 포맷(FP8/BF16/INT8)·Warp 최적화를 소프트웨어 스택(MLIR/Triton)과 결합해 진정한 전력당 성능 혁신을 이루어야 한다.

## 연계 서브노트

- [병렬 컴퓨팅 및 NPU AI 가속기]({{< relref "/docs/subnotes/04_ComputerSystems/parallel-computing-npu" >}})
- [차세대 초고속 메모리 기술 HBM/CXL/PIM]({{< relref "/docs/subnotes/04_ComputerSystems/hbm-cxl-pim" >}})
- [폴락의 법칙 (Pollack's Rule)]({{< relref "/docs/subnotes/04_ComputerSystems/pollacks-rule-multicore" >}})
