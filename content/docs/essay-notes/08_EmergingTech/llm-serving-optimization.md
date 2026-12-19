---
title: "LLM 경량화·서빙 최적화"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "LLM서빙", "양자화", "PagedAttention", "TTFT", "TPOT"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/08_EmergingTech/llm-lightweight-inference-performance", "/docs/subnotes/07_SystemEvaluation/ai-inference-benchmark"]
---

# LLM 경량화·서빙 최적화

> **출제 포인트**: 정확도·TTFT·TPOT·처리량·메모리·비용의 상충관계를 워크로드별로 최적화한다.

## 1. 답안 개요

**정의**: LLM 서빙 최적화는 모델 압축, 효율적 미세조정, KV 캐시 관리, 배칭·병렬화·스케줄링을 결합해 품질 기준을 지키면서 지연과 비용을 낮추는 활동이다.

## 2. 추론 경로

```text
Request → Queue/Batch → Prefill → First Token → Decode → Complete
           │              │          │           │
       Scheduler      Prompt Cache   TTFT      TPOT/tokens/s
           └──── KV Cache: Paged Attention·Compression ────┘
```

## 3. 권장 목차

1. LLM 추론 특성과 병목
2. 모델 경량화: 양자화·프루닝·증류
3. PEFT: LoRA/QLoRA의 역할과 압축과의 구분
4. 서빙: 배칭·KV 캐시·병렬화·추측 디코딩
5. 벤치마크·SLA·비용 최적화

## 4. 단계별 최적화

| 영역 | 기법 | 주요 효과·주의 |
| :--- | :--- | :--- |
| 모델 | INT8/INT4 양자화 | 메모리·연산↓, 품질검증 필요 |
| 학습 | LoRA/QLoRA | 학습 파라미터·메모리↓, 기반모델은 유지 |
| Prefill | Prompt Cache·Chunked Prefill | TTFT·재사용 개선 |
| Decode | Continuous Batching·Speculative | TPOT·처리량 개선 |
| KV Cache | Paged Attention·TurboQuant | 단편화·캐시 메모리 감소 |
| 확장 | Tensor/Pipeline Parallel | 통신비용·부하균형 고려 |

## 5. 평가체계

- 품질: 정확도·Faithfulness·업무 성공률
- 지연: TTFT/TPOT P50·P95·P99
- 처리량: tokens/s·동시사용자·Goodput
- 자원: GPU 메모리·전력·이용률
- 경제성: 요청/토큰당 비용·SLA 위반 비용

모델·입력길이·출력길이·동시성을 고정해 비교하고, 고정된 단일 임계치 대신 서비스별 SLO를 수립한다.

## 6. 결론

최적화는 최고 처리량 경쟁이 아니라 사용자 지연과 품질을 만족하는 최소비용 운영점을 찾는 문제다. 모델 압축과 PEFT를 구분하고, 전체 요청 경로를 계측해 병목별 기법을 선택해야 한다.

## 연계 서브노트

- [LLM 경량화·추론 최적화]({{< relref "/docs/subnotes/08_EmergingTech/llm-lightweight-inference-performance" >}})
- [AI 추론 벤치마크]({{< relref "/docs/subnotes/07_SystemEvaluation/ai-inference-benchmark" >}})
