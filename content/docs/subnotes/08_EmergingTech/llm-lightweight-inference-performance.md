---
title: "LLM 경량화(sLLM·양자화), 추론 성능 지표(TTFT·TPOT) 및 Paged Attention"
date: 2026-07-11T11:38:09+09:00
tags: ["최신기술", "AI", "sLLM", "양자화", "TurboQuant", "TTFT", "TPOT", "PagedAttention", "vLLM", "서브노트"]
draft: false
past_exam_refs: ["PECS 138회 (ttft-tpot-llm-performance)", "PECS 140회 (paged-attention)", "PECS 137회 (sllm-smaller-llm)", "PEIM 139회 (turboquant)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-19"
weight: 1
---

# [A] LLM 경량화(sLLM·양자화), 추론 성능 지표(TTFT·TPOT) 및 Paged Attention 서브노트

> **두음 머리에 박기 🧠**
> - **양·프·증 / 로** (압축: **양**자화·**프**루닝·**증**류 / PEFT: **로**라 LoRA·QLoRA)
> - **프·디 / 연·양·텐·플** (**프**리필→TTFT, **디**코드→TPOT / TPOT 단축: **연**속배칭·**양**자화·**텐**서병렬·**플**래시어텐션)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **sLLM 경량화, TurboQuant, TTFT·TPOT 및 Paged Attention** |
| **정의** | 양자화·프루닝·증류·LoRA로 모델 비용을 줄이고, **TTFT·TPOT** 지표와 **TurboQuant·Paged Attention**으로 KV 캐시·서빙 효율을 높이는 기술이다. |
| **키워드** | 가중치 양자화, TurboQuant(KV), LoRA/QLoRA, TTFT/TPOT, Paged Attention |
| **개념도** | `[추론] Prefill(KV 생성: TTFT) → 첫 토큰 → Decode(토큰 생성: TPOT)`<br>`[경량화] 교사 LLM → 증류 → 학생 sLLM + INT4/8 양자화 + LoRA → 엣지 배포` |
| **구성요소** | 1. **압축·PEFT**: 양자화(FP16→INT8/4)·프루닝·증류 / LoRA(저랭크 어댑터)·QLoRA<br>2. **TurboQuant**: 회전·스칼라 양자화로 KV 캐시 압축(가중치 GPTQ와 구분)<br>3. **TTFT·TPOT**: Prefill 첫 토큰 지연(TTFT) / Decode 토큰당 생성시간(TPOT)<br>4. **Paged Attention**: KV 캐시 비연속 블록 할당·매핑 + CoW 기반 Prefix 공유 |
| **비교** | **LLM (70B~)**<br>- 클라우드 GPU 클러스터 필요 / 범용성 높으나 재학습·서빙 고가<br><br>**sLLM (1B~13B)**<br>- 온디바이스·엣지 실행 / LoRA 특화·로컬 프라이버시 우수 |
| **차별화** | 1. **[실무 패턴] 단계별 최적화**: TTFT=Prompt Caching·P/D 분리 / TPOT=Continuous Batching·FlashAttention·양자화<br>2. **[답안 제언] KV 이중화·실측 SLA**: TurboQuant+Paged Attention 결합, P95/P99 실측 SLA 운영 |
