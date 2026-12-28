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

## 1. 개요 및 3페이지 목차

- **정의**: 가중치 양자화(GPTQ/AWQ/SmoothQuant/FP8), KV 최적화(TurboQuant·PagedAttention), 커널·스케줄링(FA-2/3·Continuous Batching·Disaggregated P/D)을 계층 적용하는 추론 체계다.
- **핵심 논지**: `가중치 양자화 ≠ TurboQuant 구분 → PagedAttention+FA-2/3 → Disaggregated P/D`로 장문 KV 단편화와 Prefill/Decode 충돌을 해소해 Goodput을 극대화해야 한다.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 메모리 벽과 Prefill(연산)/Decode(대역폭) 충돌 | 0.4p |
| II. 가중치 vs TurboQuant | GPTQ/AWQ/SmoothQuant/FP8 vs **TurboQuant(KV)** | 0.8p |
| III. 서빙 엔진 | PagedAttention, FA-2/3, Continuous Batching, **P/D 분리** | 0.9p |
| IV. 지표·쟁점 | TTFT/TPOT 매핑, 양자화 열화·KV 전송·꼬리 지연 | 0.7p |
| V. 결론 | SLA·비용 균형 계층적 서빙 제언 | 0.2p |

## 2. 핵심 도식

```text
[요청]─►[라우터(Prefix)]─►[Prefill(Compute): FA-2/3·FP8 → TTFT↓]
                              │ KV(RDMA + TurboQuant 압축)
                              ▼
                         [Decode(Mem-BW): PagedAttn·AWQ·Cont.Batch → TPOT↓]
```

## 3. 핵심 전개

### 3.1 가중치 양자화 vs TurboQuant (KV 캐시 압축)

| 구분 | 가중치 양자화 | TurboQuant (KV 압축) |
| :--- | :--- | :--- |
| **대상·기법** | 정적 **가중치**: GPTQ·AWQ·SmoothQuant·FP8 | 동적 **KV 캐시**: **직교 회전+스칼라 양자화**(+QJL) |
| **효과·주의** | VRAM 4배↓·대역폭 절감(혼용 가능) | 장문·고배치 KV 해소(**GPTQ와 혼동 금지**) |

### 3.2 서빙 최적화 기법 및 지표 매핑

| 기술 | 핵심 메커니즘 | 지표 | 효과 |
| :--- | :--- | :---: | :--- |
| **PagedAttention** | KV 비연속 고정 블록 페이징 | Goodput | 단편화(<4%) 제거, Prefix 공유 |
| **FlashAttention-2/3** | SRAM 타일링+온라인 소프트맥스 | TTFT | HBM R/W 제거(FA-3: FP8) |
| **Continuous Batching** | Iteration 단위 즉시 투입 | TPOT | 장/단문 유휴 제거 |
| **Speculative Decoding** | Draft 선예측+대형 병렬 검증 | TPOT | **무손실** 2~3배 가속 |
| **Disaggregated P/D** | Prefill·Decode GPU 물리 분리 | TTFT·TPOT | Prefill의 Decode 간섭 차단 |

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **저비트 열화** | INT4/3bit 코드·수학 정밀도 하락 | **AWQ/FP8**, 혼합 정밀도, 골든셋 게이트 |
| **KV 전송 병목** | 노드 간 이더넷 대역폭 포화 | **NVLink/RDMA** + **TurboQuant 압축** |
| **꼬리 지연·부채널** | 장문 p99 급등 / Prefix 타이밍 위험 | **Chunked Prefill**·큐 분리·Prefix 격리 |

## 5. 차별화 및 결론

- **차별화**: ① 가중치 vs TurboQuant 대조 ② $\text{KV}=2 n_l n_{kv} d_h L B \cdot \text{bytes}$로 GQA·PagedAttention 입증 ③ 무손실 도메인에 **Speculative Decoding+FA-3** 제언.
- **결론**: 가중치·KV 이중 압축과 PagedAttention·FA-2/3·P/D 분리로 SLO 내 Goodput을 극대화해야 한다.

## 연계 서브노트

- [LLM 경량화(sLLM·양자화), 추론 성능 지표(TTFT·TPOT) 및 Paged Attention]({{< relref "/docs/subnotes/08_EmergingTech/llm-lightweight-inference-performance" >}})
- [AI 추론 인프라 벤치마크 평가지표]({{< relref "/docs/subnotes/07_SystemEvaluation/ai-inference-benchmark" >}})
