---
title: "Transformer·MoE·멀티모달 AI"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "SelfAttention_RoPE", "GQA_MQA_MLA", "SparseMoE", "ViT_CLIP_QFormer"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/08_EmergingTech/transformer-self-attention-moe", "/docs/subnotes/08_EmergingTech/multimodal-llm-generative-model-quality", "/docs/subnotes/08_EmergingTech/llm-lightweight-inference-performance"]
---

# Transformer·MoE·멀티모달 AI

> **출제 포인트**: Transformer의 Self-Attention 수식과 `O(n²)` 한계 극복 기술(RoPE·GQA/MQA/MLA·FlashAttention), Sparse MoE(Top-K Gating·Capacity Factor·Aux Loss), 그리고 멀티모달 결합 구조(ViT·CLIP·Q-Former, Early vs Late Fusion)를 통합 설명하라.

## 1. 답안 개요

**정의**: 현대 파운데이션 모델의 핵심 아키텍처는 **Self-Attention 기반 Transformer**, 파라미터는 키우면서 활성 연산량은 유지하는 **Sparse MoE(Mixture of Experts)**, 그리고 텍스트·이미지·음성·비디오를 단일 표현 공간으로 융합하는 **멀티모달 AI(ViT·CLIP·Q-Former)**로 진화하고 있다.

**핵심 논지**: Dense Transformer는 시퀀스 길이 증가에 따른 **`O(n²)` 어텐션 연산·KV 캐시 폭증**과 **파라미터 비례 연산비 증가**의 한계에 부딪히므로, **① RoPE·GQA/MQA/MLA·FlashAttention(장문·KV 최적화)**, **② Sparse MoE(조건부 연산으로 FLOPs 절감)**, **③ 멀티모달 Early/Late/Hybrid Fusion**이 초거대 AI 확장의 핵심 해법이다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | RNN/CNN 순차·지역 한계 극복과 현대 파운데이션 모델 3축 진화 | 0.4p |
| II. Self-Attention · RoPE · GQA/MQA/MLA · FlashAttention | `softmax(QK^T/√d_k)V` 수식, `√d_k` 스케일링 이유, KV 캐시 축소 비교 | 0.9p |
| III. Sparse MoE (전문가 혼합) 아키텍처 | Top-K Gating, Capacity Factor, Auxiliary Loss(Load Balancing) | 0.8p |
| IV. 멀티모달 AI (ViT · CLIP · Q-Former · Fusion) 및 쟁점 | Early vs Late vs Cross-Attention Fusion, 학습 데이터 품질·부하불균형 개선 | 0.7p |
| V. 결론 | 효율적 초거대 모델 설계 방향 및 기술사 제언 | 0.2p |

## 3. 핵심 도식

```text
[Sparse MoE Transformer 블록 + 멀티모달 결합 (ViT / CLIP / Q-Former)]

  [이미지] ─► [ViT 패치 임베딩] ─► [Q-Former / Projection] ─┐ (토큰 정렬)
  [텍스트] ─► [토큰 임베딩 + RoPE(상대 위치 회전)] ─────────┴─► [결합 토큰 시퀀스]
                                                                       │
                                                                       ▼
  ┌──────────────────────── Transformer / MoE Layer ───────────────────────────┐
  │  1. Grouped/Multi-Latent Attention (GQA / MLA) + FlashAttention (SRAM)     │
  │  2. Router (Top-K Gating, 예: K=2) ─┬─► [Expert 1] (활성 ✓)                │
  │     (Capacity Factor · Aux Loss)   ├─► [Expert 2] (활성 ✓)                │
  │                                     └─► [Expert 3~N] (비활성 — 연산 생략!) │
  └────────────────────────────────────────────────────────────────────────────┘
```

## 4. 상세 전개

### 4.1 Self-Attention 수식 및 KV 캐시 최적화 (MHA vs MQA vs GQA vs MLA)

$$\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

- **`√d_k`로 나누는 이유**: 차원 `d_k`가 클수록 내적 `QK^T` 분산이 커져 softmax가 극단값(0 또는 1)으로 포화되고 **기울기 소실(Vanishing Gradient)**이 발생하므로 이를 분산 1로 정규화.
- **RoPE (Rotary Positional Embedding)**: Q·K 벡터에 위치별 회전 행렬을 곱해 **내적이 상대적 거리 `(m-n)`에만 의존**하게 설계 → 장문 외삽성(Context Length 확장) 우수.

| 어텐션 변형 | K·V 헤드 구성 | KV 캐시 메모리 | 특징 / 대표 채택 |
| :--- | :--- | :---: | :--- |
| **MHA** (Multi-Head) | Q = K = V (1:1:1) | 최대 (100%) | 표현력 높으나 장문 추론 시 KV 캐시 병목 |
| **MQA** (Multi-Query) | 모든 Q가 **단일 K·V(1개)** 공유 | 최소 (1/H) | 매우 빠르나 미세한 품질 저하 가능 |
| **GQA** (Grouped-Query) | Q를 G개 그룹으로 묶어 **그룹별 K·V 공유** | 중 (G/H) | **품질-메모리 최적 절충 (Llama 3, Qwen 등 표준)** |
| **MLA** (Multi-head Latent) | K·V를 **저차원 잠재 벡터(Latent)**로 압축 저장 | **극소화** | 복원 행렬 흡수 가능, **DeepSeek-V2/V3 핵심** |

### 4.2 Sparse MoE 핵심 메커니즘

- **원리**: Dense 모델(매 토큰 전체 FFN 계산)과 달리, **라우터(Gating Network)가 토큰당 상위 K개(Top-K, 예: Top-2) 전문가(Expert)만 선택 실행**. → 총 파라미터는 수천억~조 단위이나 **활성 파라미터(추론 FLOPs)는 10~20% 수준**으로 유지.
- **Capacity Factor**: 각 Expert가 처리 가능한 최대 토큰 용량 계수 (초과 토큰은 Drop되거나 잔차 우회 → 연산 불균형/버퍼 낭비 제어).
- **Auxiliary Loss (보조 부하분산 손실)**: 소수 Expert에만 토큰이 몰리는 **Routing Collapse**를 방지하기 위해 균등 배분 페널티 추가 *(최신 기법: Aux-Loss-Free 바이어스 조정)*.

### 4.3 멀티모달 핵심 모델 및 Fusion 전략

- **ViT (Vision Transformer)**: 이미지를 고정 패치(예: 16×16)로 분할·선형 투영해 텍스트 토큰과 동일하게 Transformer에 입력.
- **CLIP**: 이미지-텍스트 쌍을 **대조 학습(Contrastive Learning)**으로 공통 임베딩 공간에 정렬 (Zero-shot 분류·검색 핵심).
- **Q-Former (BLIP-2)**: 학습 가능한 쿼리 토큰으로 비전 인코더의 수백 개 패치 특징을 **소수 핵심 토큰으로 압축**해 동결(Frozen) LLM에 연결.

| 융합 전략 | 결합 시점 | 강점 | 한계 |
| :--- | :--- | :--- | :--- |
| **Early Fusion** | 입력/초기 토큰 단계 (네이티브 멀티모달) | 모달 간 **세밀한 교차 상호작용·이해 최상** | 대규모 동시 정렬 학습 비용 매우 큼 |
| **Late Fusion** | 모달별 독립 추론 후 최종 출력 결합 | 모듈 재사용·결측 모달 내성 우수 | 깊은 문맥 융합 불가 (예: 미세 표정+어조) |
| **Hybrid / Cross-Attn** | 어댑터(Q-Former/MLP)로 중간 계층 연결 | 기존 강력한 LLM 재활용, 비용 효율적 | 어댑터 정보 병목 가능 |

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **MoE VRAM 과다·All-to-All 통신 병목** | 활성 연산은 적으나 **모든 Expert 가중치를 VRAM에 적재**해야 함 | **Expert Parallelism + NVLink/InfiniBand**, Expert 양자화(FP8/INT4) |
| **MoE Routing Collapse(편중)** | 초기 우세한 Expert에 토큰 집중 → 나머지 미학습 | **Auxiliary Loss** 또는 Aux-Loss-Free 동적 바이어스·Capacity Factor 튜닝 |
| **멀티모달 환각·모달 간 편향** | 텍스트 사전지식이 시각 증거를 압도(Object Hallucination) | 고품질 **합성·인간검증 데이터셋 정제**, 대조/DPO 정렬, Grounding 평가 |
| **초장문 어텐션 `O(n²)` 지연** | 128K~1M 컨텍스트에서 Prefill FLOPs 폭발 | **FlashAttention-2/3**, **Ring Attention(분산)**, **Sliding Window/하이브리드 SSM(Mamba)** |

## 6. 답안 차별화 포인트

- **KV 캐시 계보(`MHA → MQA → GQA → MLA`) 일목요연 정리**: 단순 GQA 언급에 그치지 않고 최신 **MLA(저차원 잠재 압축)**까지 연결해 추론 효율화 트렌드를 정확히 짚는다.
- **MoE의 역설("FLOPs는 ↓, VRAM은 그대로!")**: Sparse MoE가 추론 속도는 빠르지만 **모든 전문가를 메모리에 올려야 하는 배치·배포 제약**을 짚어야 아키텍트 수준의 답안이 된다.
- **Attention `√d_k` 수학적 이유 + 생성형 품질검증 연결**: 스케일링의 분산 정규화 원리를 제시하고, 멀티모달 품질관리를 위한 데이터 중복 제거·저작권·안전 필터링까지 확장한다.

## 7. 결론

Transformer는 `O(n²)`·KV 캐시·연산 확장 한계를 **RoPE·GQA/MLA·FlashAttention(메모리 최적화), Sparse MoE(조건부 연산), 네이티브 멀티모달 융합(ViT/CLIP/Q-Former)**으로 돌파하며 진화하고 있다. 서비스 구축 시에는 활성 연산량뿐 아니라 **총 VRAM 요구량·장문 효율·데이터 품질 검증**을 함께 고려한 균형 잡힌 아키텍처를 선택해야 한다.

## 연계 서브노트

- [Transformer·Self-Attention·MoE 아키텍처]({{< relref "/docs/subnotes/08_EmergingTech/transformer-self-attention-moe" >}})
- [멀티모달 LLM, VAE 생성모델 및 학습데이터 품질검증]({{< relref "/docs/subnotes/08_EmergingTech/multimodal-llm-generative-model-quality" >}})
- [LLM 경량화(sLLM·양자화), 추론 성능 지표(TTFT·TPOT) 및 Paged Attention]({{< relref "/docs/subnotes/08_EmergingTech/llm-lightweight-inference-performance" >}})
