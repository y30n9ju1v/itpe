---
title: "Transformer, Self-Attention, MoE"
date: 2026-07-11T11:38:09+09:00
tags: ["최신기술", "AI", "Transformer", "Self-Attention", "MoE", "차등트랜스포머", "LLM", "서브노트"]
draft: false
past_exam_refs: ["PECS 138회 (self-attention-mechanism)", "PEIM 137회 (transformer-moe)"]
core_topic_refs: ["algo/topic23-3"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] Transformer, Self-Attention, MoE 서브노트

> **두음 머리에 박기 🧠**
> - **Q·K·V / 임·인·디·출** (Attention: Query·Key·Value / Transformer: **임**베딩→**인**코더→**디**코더→**출**력)
> - **게·전·가 / A1-λA2** (MoE: **게**이팅→Top-K **전**문가→**가**중합 / 차등 트랜스포머: `(A1-λA2)·V`)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **Transformer(Self-Attention), MoE, 차등 트랜스포머** |
| **정의** | 모든 토큰 관계를 병렬 계산하는 **Transformer**, 일부 전문가만 활성화하는 **MoE**, 두 어텐션 맵의 차로 노이즈를 상쇄하는 **차등 트랜스포머**다. |
| **키워드** | Softmax(QKᵀ/√dk), Multi-Head, Router(Sparse), Mixtral 8x7B, DiffAttn(A1-λA2) |
| **개념도** | `[Attention] X → Q,K,V → Softmax(QKᵀ/√dk)·V (Multi-Head)`<br>`[MoE] Router → Top-K Expert → 가중합 / [DiffAttn] (A1-λ·A2)·V` |
| **구성요소** | 1. **Self-Attention·Multi-Head**: `√dk` 스케일링(Softmax 기울기 소실 방지), 다중 헤드로 구문·의미 병렬 학습<br>2. **위치 인코딩**: 순차 구조 없이 토큰 순서 정보를 임베딩에 주입<br>3. **MoE (Sparse Activation)**: Router가 Top-K Expert만 활성화(Mixtral 8x7B·Switch Transformer)해 연산 절감<br>4. **차등 트랜스포머**: `(A1-λA2)·V` + GroupNorm으로 공통 노이즈 상쇄, 장문 검색(Needle-in-Haystack) 향상 |
| **비교** | **RNN**<br>- 순차 처리·O(n) / 기울기 소실로 장거리 의존성 취약<br><br>**Self-Attention (Transformer)**<br>- 병렬 처리·경로 O(1) / 시퀀스 O(n²) 메모리·연산 병목 |
| **차별화** | 1. **[실무 패턴] O(n²)·MoE 최적화**: FlashAttention(I/O 최적화)·Sparse Attention과 FFN→MoE 치환으로 비용 절감<br>2. **[답안 제언] 차등 트랜스포머 선별 적용**: 가중치 비호환이므로 장문·법률 도메인 선별 도입 및 RAG 병행 |
