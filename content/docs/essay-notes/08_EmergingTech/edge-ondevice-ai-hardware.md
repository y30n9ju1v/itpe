---
title: "Edge·온디바이스 AI·AI 반도체"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "GPU_NPU_TPU_ASIC", "PTQ_QAT_FP8_INT4", "ONNX_TensorRT", "분할추론"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/08_EmergingTech/intelligent-edge-ondevice-ai", "/docs/subnotes/08_EmergingTech/ai-hardware-gpu-tpu-multigpu", "/docs/subnotes/04_ComputerSystems/edge-computing"]
---

# Edge·온디바이스 AI·AI 반도체

> **출제 포인트**: AI 반도체(GPU·NPU·TPU·ASIC) 아키텍처 특성, 경량화 양자화(PTQ vs QAT, FP8/INT4), 추론 런타임(TensorRT·ONNX·ExecuTorch), 그리고 지연·보안·비용을 최적화하는 Edge-Cloud 분할 추론(Split Inference) 아키텍처를 설계하라.

## 1. 답안 개요

**정의**: Edge·온디바이스 AI는 클라우드 왕복 없이 스마트폰·차량·로봇·산업 게이트웨이 등 단말/인근 엣지에서 직접 AI 추론을 수행하는 패러다임이며, 이를 가능케 하는 핵심 기반이 **저전력·고효율 AI 반도체(NPU·TPU·ASIC·GPU)**와 **모델 경량화(PTQ/QAT·FP8/INT4)·최적화 런타임(TensorRT·ONNX·ExecuTorch)**이다.

**핵심 논지**: 초거대 클라우드 AI 단일 구조는 **네트워크 지연·통신비·전력·개인정보 외부 유출**의 4중 한계에 부딪히므로, **① 워크로드 맞춤형 GPU/NPU/TPU/ASIC 선정, ② PTQ/QAT·FP8/INT4 양자화 + 타깃 런타임 컴파일, ③ 난이도별 Edge-Cloud 분할/하이브리드 추론**이 최적 해법이다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 클라우드 AI 집중 한계와 온디바이스·지능형 엣지 AI 부상 배경 | 0.4p |
| II. AI 반도체 비교 (GPU · NPU · TPU · ASIC) | 구조적 차이(SIMT vs Systolic Array vs Dataflow), 메모리 대역폭·전력효율 | 0.8p |
| III. 양자화(PTQ vs QAT · FP8/INT4) 및 추론 런타임 | 정밀도 축소 트레이드오프, ONNX·TensorRT·ExecuTorch 컴파일 최적화 | 0.9p |
| IV. Edge-Cloud 분할 추론 및 실무 쟁점 | Split/Cascading Inference 구조, 발열·배터리·OTA 모델 업데이트·보안 | 0.7p |
| V. 결론 | 하이브리드 AI 인프라 전략 및 기술사 제언 | 0.2p |

## 3. 핵심 도식

```text
[Edge-Cloud 분할(Split) · 계단식(Cascading) 추론 및 SW/HW 최적화 스택]

  ┌────────────────── 온디바이스 / 엣지 ──────────────────┐      ┌──────── 클라우드 ────────┐
  │ [응용: 음성·비전·로봇·sLLM]                           │      │ [초거대 LLM / 복잡 추론] │
  │ [런타임: ExecuTorch / TensorRT / ONNX Runtime]       │      │ [GPU/TPU 멀티노드 클러스터]│
  │ [양자화: INT4/INT8 (PTQ·QAT)] ── 단순·민감 질의(80%)  │      │ [FP8/BF16 대규모 HBM]    │
  │ [칩: 저전력 NPU / 모바일 SoC]      (즉시 로컬 응답!)   │      │                          │
  │                                                      │      │                          │
  │   ※ 복잡·장문·고난이도 질의(20%) 또는 중간 특징텐서 ───┼─────►│ 나머지 레이어 실행·응답   │
  └──────────────────────────────────────────────────────┘ (5G/Wi-Fi 7) └───────────────────┘
   ▶ 효과: 지연시간 ↓ · 개인정보 로컬 보호 · 클라우드 API 비용 60~80% 절감!
```

## 4. 상세 전개

### 4.1 AI 반도체 비교: GPU · NPU · TPU · ASIC

| 구분 | GPU (NVIDIA/AMD) | TPU (Google) | NPU (모바일/엣지·국산) | 전용 ASIC |
| :--- | :--- | :--- | :--- | :--- |
| **핵심 구조** | SIMT 병렬 코어 + Tensor Core | **Systolic Array** (행렬 곱셈 특화) | **데이터플로우/행렬 가속기** + SRAM | 특정 알고리즘 회로 고정 |
| **범용성 / 유연성** | **최상** (CUDA 생태계·학습/추론) | 중 (JAX/XLA/TensorFlow 중심) | 중~하 (추론 특화, 연산자 호환 주의) | 최하 (모델 변경 시 재설계) |
| **전력 효율 (TOPS/W)** | 보통 (고발열·고전력) | 우수 (대규모 클라우드 학습/추론) | **최우수 (배터리·온디바이스 최적)** | 극대화 (단일 목적) |
| **주요 적용** | 학습·범용 추론·LLM 서빙 | 초거대 모델 학습·클라우드 추론 | 스마트폰·차량·CCTV·AIoT·추론 서버 | 고정 비전·통신 코덱 |

### 4.2 모델 양자화 비교: PTQ vs QAT · FP8 / INT4

| 구분 | PTQ (Post-Training Quantization) | QAT (Quantization-Aware Training) |
| :--- | :--- | :--- |
| **적용 시점** | 학습 완료 후 **재학습 없이 변환** | 학습/파인튜닝 중 **양자화 오차(Fake Quant) 모사** |
| **비용 / 소요시간** | **매우 낮음** (소량 Calibration 데이터만 필요) | 높음 (재학습 GPU 자원·전체 데이터 필요) |
| **정확도 유지** | INT8 양호, **INT4 이하 시 열화 가능** (AWQ/GPTQ 보완) | **INT4·저비트에서도 높은 정확도 유지** |

- **수치 포맷 특성**: **FP8(E4M3/E5M2)**(Hopper/Blackwell 지원, 동적 범위 넓어 학습·추론 모두 유리) vs **INT4**(메모리 약 **4배 절감** vs FP16, Decode 대역폭 병목 완화, 온디바이스 sLLM 핵심).

### 4.3 주요 추론 런타임·컴파일러 비교

| 프레임워크 | 개발/표준 | 핵심 역할 및 강점 |
| :--- | :--- | :--- |
| **ONNX Runtime** | MS/오픈소스 | 프레임워크 간 **중간 표현(IR) 상호운용**, CPU/GPU/NPU 다양한 EP(Execution Provider) |
| **TensorRT(-LLM)** | NVIDIA | **레이어 융합(Fusion)·커널 자동 튜닝·FP8/INT4**, NVIDIA GPU 최대 성능 |
| **ExecuTorch** | Meta (PyTorch) | **온디바이스(모바일·마이크로컨트롤러)** 경량 실행, 최소 바이너리·C++ 코어 |

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **NPU SW 생태계·연산자 파편화** | 신규 모델 아키텍처(RoPE, FlashAttn 등) 미지원 시 CPU 폴백 | **ONNX/MLIR 표준 IR** 지원 요구, 도입 전 실모델 컴파일·지연 BMT 필수 |
| **온디바이스 발열·배터리 쓰로틀링** | 장시간 연속 추론 시 성능 급락 및 단말 수명 단축 | INT4/Sparse 양자화, **NPU 오프로드**, 동적 클럭/듀티사이클 제어 |
| **Edge 모델 탈취·위변조 위협** | 물리 노출 기기에서 모델 가중치 추출·백도어 변조 가능 | **Secure Boot + TEE/TrustZone**, 암호화 모델 저장·서명 OTA 배포 |
| **Edge-Cloud 분할 시 전송 병목** | 중간 텐서 크기가 원본 입력보다 커져 역효과 발생 | **AE/양자화 압축 후 전송** 또는 **난이도 라우팅(Cascading)** 전환 |

## 6. 답안 차별화 포인트

- **GPU(범용 SIMT) vs TPU(Systolic Array) vs NPU(Dataflow/전력효율) 아키텍처 차이**: 단순 "전력 적음/빠름"이 아닌 **메모리 계층(HBM vs 온칩 SRAM)과 연산기 구조 차이**로 전력효율과 병목을 설명한다.
- **Cascading vs Split Inference 구분**: **Split**(한 모델의 앞단=Edge, 뒷단=Cloud)과 **Cascading**(단순 질의=Edge sLLM 완결, 신뢰도 낮을 때만 Cloud 대형 LLM 위임)을 구분해 실무 효용(비용 60~80% 절감)을 제시한다.
- **PTQ/QAT + ExecuTorch/TensorRT 파이프라인 연결**: 모델 개발(PyTorch)→경량화(INT4/AWQ/QAT)→변환(ONNX/ExecuTorch/TensorRT)→타깃 칩(NPU/GPU)의 End-to-End 배포 흐름을 명확히 정리한다.

## 7. 결론

Edge·온디바이스 AI는 클라우드 AI를 대체하는 것이 아니라 **지연·보안·비용 최적의 하이브리드 AI 계층을 완성**하는 전략이다. 조직은 GPU/NPU/TPU/ASIC의 아키텍처 적소 배치, PTQ/QAT 및 FP8/INT4 양자화, ONNX/TensorRT/ExecuTorch 컴파일 최적화와 라우팅 기반 Edge-Cloud 협업을 결합해 지속 가능한 AI 서비스를 구현해야 한다.

## 연계 서브노트

- [지능형 엣지 컴퓨팅 및 클라우드 AI vs 온디바이스 AI]({{< relref "/docs/subnotes/08_EmergingTech/intelligent-edge-ondevice-ai" >}})
- [AI 학습 하드웨어 (GPU·TPU) 및 멀티 GPU 분산학습]({{< relref "/docs/subnotes/08_EmergingTech/ai-hardware-gpu-tpu-multigpu" >}})
- [엣지 컴퓨팅과 클라우드 컴퓨팅 비교]({{< relref "/docs/subnotes/04_ComputerSystems/edge-computing" >}})
