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
> - **프·디 / 연·양·텐·플** (**프**리필→TTFT, **디**코드→TPOT / TPOT 최적화 후보: **연**속배칭·**양**자화·**텐**서병렬·**플**래시어텐션)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **sLLM 경량화, TurboQuant, TTFT·TPOT 및 Paged Attention** |
| **정의** | 양자화·프루닝·증류로 모델 비용을 조정하고 LoRA로 미세조정 대상 파라미터를 줄인다. 추론은 첫 토큰 지연과 이후 토큰 간격을 나눠 측정하고 KV 캐시 메모리와 품질을 함께 점검한다. |
| **키워드** | 가중치 양자화, TurboQuant(KV), LoRA/QLoRA, TTFT/TPOT, Paged Attention |
| **개념도** | `[요청·대기·Prefill] → [첫 토큰까지 TTFT] → [이후 출력 간격의 평균 TPOT]` |
| **구성요소** | 1. **모델 경량화** — 양자화·프루닝·증류, 품질과 지연 실측<br>2. **학습 효율** — LoRA는 학습 파라미터 축소, QLoRA는 양자화한 기반 모델 활용<br>3. **TTFT** — 요청부터 첫 출력까지, 대기와 입력 처리 포함<br>4. **TPOT** — 첫 토큰 이후 출력 간격의 평균<br>5. **KV 캐시** — TurboQuant의 압축과 Paged Attention의 블록 관리 구분 |
| **비교** | **큰 모델** — 폭넓은 과업 성능과 비용·메모리 부담을 함께 평가<br>**작은 모델** — 제한된 자원에서 목표 품질과 지연 충족 여부 확인. 모델 크기만으로 배포 위치나 개인정보 보호 수준 확정 불가 |
| **차별화** | 1. **[답안 제언]** 출력 N≥2이면 TPOT = (전체 지연 − TTFT) ÷ (N − 1)<br>2. **[계산 예]** 21토큰, TTFT 0.60초, TPOT 50ms → 0.60 + 20 × 0.05 = 1.60초<br>3. **[일반적 실무 패턴]** 같은 입출력 길이와 동시성에서 지연·메모리·정확도 대조 |
