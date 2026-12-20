---
title: "LLM 경량화·서빙 최적화"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "TurboQuant_KV캐시", "GPTQ_AWQ_FP8", "PagedAttention", "Disaggregated서빙"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/08_EmergingTech/llm-lightweight-inference-performance", "/docs/subnotes/07_SystemEvaluation/ai-inference-benchmark"]
---

# LLM 경량화·서빙 최적화

> **출제 포인트**: LLM 가중치 양자화(GPTQ·AWQ·SmoothQuant·FP8)와 KV 캐시 압축(TurboQuant)을 명확히 구분하고, PagedAttention·FlashAttention-2/3·Continuous Batching·Disaggregated Prefill/Decode 기반의 고성능 LLM 서빙 아키텍처를 설계하라.

## 1. 답안 개요

**정의**: LLM 경량화·서빙 최적화는 수백억~수천억 파라미터 모델의 메모리·연산 비용과 응답 지연(TTFT·TPOT)을 줄이기 위해, **가중치 압축(GPTQ/AWQ/SmoothQuant/FP8·프루닝·증류)**, **KV 캐시 최적화(TurboQuant·PagedAttention)**, **커널·스케줄링 가속(FlashAttention-2/3·Continuous Batching·Disaggregated Prefill/Decode)**을 계층적으로 적용하는 추론 엔지니어링 체계다.

**핵심 논지**: LLM 추론의 핵심 병목은 단순 가중치 크기뿐 아니라 **장문 컨텍스트 시 폭발하는 KV 캐시 메모리 단편화**와 **Prefill(Compute-Bound) vs Decode(Memory-Bound)의 특성 충돌**에 있다. 따라서 **① 가중치 양자화(GPTQ/AWQ/FP8)와 TurboQuant(KV 캐시 압축)의 정확한 구분**, **② PagedAttention + FlashAttention-2/3**, **③ Disaggregated Prefill/Decode 분리 서빙**으로 Goodput을 극대화해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | LLM 추론 비용 폭증·장문 컨텍스트 메모리 벽(Memory Wall)과 Prefill/Decode 특성 | 0.4p |
| II. 가중치 양자화 vs TurboQuant(KV 캐시 압축) | GPTQ/AWQ/SmoothQuant/FP8 vs **TurboQuant(회전·스칼라 양자화)**, 증류·프루닝·LoRA | 0.8p |
| III. 서빙 엔진 최적화 아키텍처 | PagedAttention(vLLM), FlashAttention-2/3, Continuous Batching, **Disaggregated P/D** | 0.9p |
| IV. 성능 지표(TTFT/TPOT) · 실무 쟁점 및 개선방안 | 지표별 최적화 매핑, 정확도 열화·통신 오버헤드·장문 캐시 쟁점 개선 | 0.7p |
| V. 결론 | SLA·비용 균형을 맞추는 계층적 LLM 서빙 전략 제언 | 0.2p |

## 3. 핵심 도식

```text
[Disaggregated Prefill/Decode + PagedAttention + TurboQuant 통합 LLM 서빙 아키텍처]

  [요청 유입] ──► [글로벌 라우터 (Prefix Cache 히트 우선)]
                       │
                       ▼
  ┌─────────────────────────────────────────────────────────────────────┐
  │ Prefill Cluster (Compute-Bound: 연산 최적화)                         │
  │  • FlashAttention-2/3 (HBM↔SRAM 타일링) · FP8 Tensor Core            │
  │  • 긴 프롬프트 병렬 연산 → ★ TTFT 최소화!                            │
  └──────────────────────────┬──────────────────────────────────────────┘
                             │ KV 캐시 고속 전송 (RDMA / NVLink / TurboQuant 압축!)
                             ▼
  ┌─────────────────────────────────────────────────────────────────────┐
  │ Decode Cluster (Memory-BW Bound: 대역폭·메모리 최적화)                │
  │  • PagedAttention (비연속 가상 블록 → 단편화 60~80% 제거!)           │
  │  • TurboQuant (KV 캐시 벡터 회전·저비트 압축) + 가중치 AWQ/GPTQ INT4 │
  │  • Continuous Batching (Iteration 단위 스케줄링) → ★ TPOT/Goodput↑  │
  └─────────────────────────────────────────────────────────────────────┘
```

## 4. 상세 전개

### 4.1 가중치 양자화 vs TurboQuant (KV 캐시 압축) 명확 구분

| 구분 | 가중치 양자화 (Weight Quantization) | TurboQuant (KV 캐시/벡터 압축) |
| :--- | :--- | :--- |
| **압축 대상** | 모델 **가중치(Weights)** (정적, 학습 완료 후 고정) | 추론 중 생성되는 **KV 캐시(동적)·고차원 벡터** |
| **대표 기법** | **GPTQ**(2차 헤시안 기반), **AWQ**(중요 활성 채널 보존), **SmoothQuant**(활성 이상치 가중치 전이 W8A8), **FP8** | **무작위 직교 회전 + 스칼라 양자화**(+ QJL 잔차 보정)로 극저비트(3~4bit) KV 캐시 압축 |
| **주요 효과** | **모델 로드 VRAM 절감**(FP16→INT4 4배↓) 및 Decode 대역폭 단축 | **장문 컨텍스트·고동시성 KV 캐시 폭증 해소**(최대 동시 배치 수 대폭 확대) |
| **관계 / 주의** | 두 기법은 **경쟁이 아닌 상호 보완!** (혼용 가능) | **주의**: TurboQuant를 가중치 GPTQ와 동일시하면 오답! |

### 4.2 핵심 서빙 최적화 기법 및 지표(TTFT · TPOT) 매핑

| 기술 | 핵심 메커니즘 | 주 개선 지표 | 핵심 효과 |
| :--- | :--- | :---: | :--- |
| **PagedAttention** (vLLM) | OS 가상메모리 페이징처럼 KV 캐시를 **비연속 고정 블록**에 할당 | **Goodput / 동시성** | 메모리 단편화(<4%) 제거, Prefix 캐싱 공유 |
| **FlashAttention-2/3** | Attention `N×N` 행렬을 HBM에 쓰지 않고 **SRAM 타일링 + 온라인 소프트맥스** | **TTFT · 처리량** | HBM R/W 병목 제거 (FA-3: Hopper FP8 비동기) |
| **Continuous Batching** | 요청 완료 즉시 슬롯에 신규 요청 투입 (**Iteration-level**) | **Goodput · TPOT** | 긴/짧은 문장 혼재 시 GPU 유휴 시간 제거 |
| **Speculative Decoding** | 작은 Draft 모델로 여러 토큰 선예측 후 대형 모델이 **1회 병렬 검증** | **TPOT (지연)** | 출력 품질 손실 **0(무손실)**으로 속도 2~3배 향상 |
| **Disaggregated P/D** | **Prefill GPU와 Decode GPU 풀을 물리 분리** | **TTFT & TPOT 동시** | 장문 Prefill의 Decode 끼어들기(Stalling) 원천 차단 |

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **저비트 양자화(INT4/3bit) 품질 열화** | 코드 생성·수학 추론·다국어 정밀 태스크에서 성능 하락 | **AWQ/FP8 우선**, 민감 레이어 혼합 정밀도(Mixed Precision), 골든셋 정확도 게이트 |
| **Disaggregated P/D KV 전송 병목** | 노드 간 KV 캐시 전송 시 일반 이더넷 대역폭 포화 | **NVLink/InfiniBand(RDMA)** 필수, **TurboQuant KV 압축** 후 전송 |
| **Prefix 공유 시 테넌트 정보 유출** | 동일 KV 캐시 블록을 타 사용자와 공유 시 부채널(타이밍) 위험 | **보안 민감 테넌트별 Prefix 네임스페이스 격리** |
| **장문 RAG 요청에 의한 꼬리 지연 폭증** | 수만 토큰 Prefill이 들어오면 일반 챗봇 TPOT p99 급등 | **Chunked Prefill** + **Disaggregated P/D** + 길이별 우선순위 큐 분리 |

## 6. 답안 차별화 포인트

- **TurboQuant의 정확한 기술적 위치 정립**: 가중치 양자화(`GPTQ/AWQ/SmoothQuant/FP8`)와 **KV 캐시 압축(`TurboQuant`)을 명확히 구분**해 "무엇을 줄이는가(정적 모델 크기 vs 동적 컨텍스트 메모리)"를 명쾌히 대조한다.
- **`KV 캐시 메모리 공식` 제시**: $\text{KV Memory} = 2 \times n_{\text{layer}} \times n_{\text{kv\_head}} \times d_{\text{head}} \times L_{\text{seq}} \times B_{\text{batch}} \times \text{bytes}$ 공식을 제시해 왜 장문·고배치에서 **GQA/MLA + PagedAttention + TurboQuant**가 필수인지 수학적으로 입증한다.
- **무손실 가속(Speculative Decoding) 연계**: 품질 저하를 우려하는 금융/의료 도메인에서는 양자화 대신 **Speculative Decoding + FlashAttention-3 + Prefix Caching** 조합이 최우선임을 제언한다.

## 7. 결론

LLM 서빙 최적화의 본질은 **모델 품질을 유지하면서 SLO(TTFT·TPOT) 내 최대 Goodput을 달성**하는 것이다. 가중치 양자화(GPTQ/AWQ/FP8)와 KV 캐시 압축(TurboQuant)을 상호 보완적으로 적용하고, PagedAttention·FlashAttention-2/3·Continuous Batching·Disaggregated Prefill/Decode를 결합해 GPU 메모리 벽과 지연 간섭을 구조적으로 해소해야 한다.

## 연계 서브노트

- [LLM 경량화(sLLM·양자화), 추론 성능 지표(TTFT·TPOT) 및 Paged Attention]({{< relref "/docs/subnotes/08_EmergingTech/llm-lightweight-inference-performance" >}})
- [AI 추론 인프라 벤치마크 평가지표]({{< relref "/docs/subnotes/07_SystemEvaluation/ai-inference-benchmark" >}})
