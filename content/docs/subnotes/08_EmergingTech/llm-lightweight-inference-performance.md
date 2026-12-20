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
---

# LLM 경량화(sLLM·양자화), 추론 성능 지표(TTFT·TPOT) 및 Paged Attention 서브노트

> **두음 머리에 박기 🧠**
> - **양·프·증 / 로** (모델 압축: **양**자화·**프**루닝·지식**증**류 / 효율적 미세조정: **로**라 LoRA·QLoRA)
> - **프·디** (LLM 추론 2단계와 지표 매핑: **프**리필 Prefill 단계 ➔ TTFT 측정, **디**코드 Decode 단계 ➔ TPOT 측정)
> - **연·양·텐·플** (TPOT(토큰당 생성 시간) 단축 4대 기법: **연**속 배칭, **양**자화, **텐**서 병렬화, **플**래시어텐션)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **sLLM 경량화, TurboQuant 양자화, LLM 추론 성능 지표 (TTFT/TPOT) 및 Paged Attention (KV 캐시 메모리 관리)** |
| **정의** | 양자화·프루닝·증류는 모델 크기·연산량을 줄이고, LoRA/QLoRA는 미세조정 비용을 낮춘다. TTFT·TPOT은 응답성을, TurboQuant·Paged Attention은 KV 캐시 효율을 개선한다. |
| **키워드** | 가중치 양자화, TurboQuant(KV 캐시), LoRA/QLoRA(PEFT), Prefill/Decode, TTFT/TPOT, Paged Attention, Prefix 공유 |
| **개념도** | **[ LLM 추론 단계와 성능 지표 매핑 ]**<br>`요청 전송 → 큐 진입/GPU 할당 → Prefill(입력 전체 처리, KV캐시 생성) ← TTFT 측정 → 첫 토큰 반환`<br>`→ Decode(토큰 1개씩 자기회귀 생성) ← TPOT 측정 구간 → 응답 완료`<br><br>**[ sLLM 경량화 파이프라인 ]**<br>`[대형 교사 모델] → 지식 증류 → [소형 학생 모델] + 양자화(INT4/INT8) + LoRA 파인튜닝 → [온디바이스 sLLM]` |
| **구성요소** | 1. **가중치 양자화**: FP16/FP32 → INT8/INT4 등 저정밀 표현, 모델 메모리·연산 절감<br>2. **TurboQuant**: 회전·스칼라 양자화 기반 고차원 벡터/KV 캐시 압축, 가중치 GPTQ와 구분<br>3. **증류/프루닝**: 교사 지식 전이 / 중요도 낮은 구조·가중치 제거<br>4. **LoRA/QLoRA**: 기반 가중치 동결+저랭크 어댑터 학습 / 양자화 기반모델 위 PEFT<br>5. **TTFT·TPOT**: Prefill 첫토큰 지연 / Decode 토큰당 생성시간<br>6. **Paged Attention**: KV 캐시 블록 비연속 할당·블록테이블 매핑<br>7. **Prefix 공유(CoW)**: 공통 프롬프트 KV 블록 공유 → 메모리 절감 |
| **비교** | **LLM (대형)**<br>- 파라미터: 70B~수천B, 실행 환경: 서버/클라우드(A100/H100)<br>- 도메인 특화: 어려움(대규모 재학습 필요)<br><br>**sLLM (소형, 경량화)**<br>- 파라미터: 1B~13B, 실행 환경: 온디바이스/엣지 서버<br>- 도메인 특화: 쉬움(LoRA 파인튜닝), 프라이버시 로컬 처리 가능 |
| **차별화** | **실시간 대화형 서비스 최적화 전략**<br>1. **[일반적 실무 패턴] TTFT 최적화**: Prompt Caching·큐관리·Prefill/Decode 분리<br>2. **[일반적 실무 패턴] TPOT 최적화**: 가중치 양자화·Continuous Batching·FlashAttention<br>3. **[일반적 실무 패턴] SLA 실측 설정**: 고정 임계치 대신 모델·입력길이·동시성별 P95/P99 측정<br>4. **[일반적 실무 패턴] KV 캐시 최적화**: TurboQuant 압축 + Paged Attention 할당 → 메모리·처리량 균형 |
