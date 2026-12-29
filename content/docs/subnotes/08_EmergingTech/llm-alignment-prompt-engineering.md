---
title: "LLM 정렬 학습(RLHF·RAFT), 프롬프트 엔지니어링 및 하네스 엔지니어링"
date: 2026-07-11T11:38:09+09:00
tags: ["최신기술", "AI", "RLHF", "RAFT", "프롬프트엔지니어링", "하네스엔지니어링", "CoT", "LLM정렬", "서브노트"]
draft: false
past_exam_refs: ["PEIM 135회·PEIM 140회 (prompt-engineering)", "PEIM 139회 (rlhf-raft)", "PEIM 139회 (reinforcement-learning)", "PEIM 140회 (harness-engineering)", "PEIM 138회 (prompt-injection)"]
core_topic_refs: ["security/topic12-5"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] LLM 정렬 학습(RLHF·RAFT), 프롬프트 엔지니어링 및 하네스 엔지니어링 서브노트

> **두음 머리에 박기 🧠**
> - **S·R·P** (RLHF: **S**FT 지도조정 → **R**M 보상모델 → **P**PO 강화학습 + KL 페널티)
> - **제·명·역·예·반** (프롬프트 5원칙: **제**약 · **명**확성 · **역**할 · **예**시(Few-shot) · **반**복개선)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **LLM 정렬(RLHF·RAFT), 프롬프트·하네스 엔지니어링** |
| **정의** | 인간 선호 정렬 **RLHF**, 동명이의 **RAFT**(RAG 파인튜닝 vs 보상순위 SFT), 입력 설계 **프롬프트**, 에이전트 실행환경 설계 **하네스 엔지니어링**이다. |
| **키워드** | S·R·P(RLHF), KL 페널티, RAFT(2정의), CoT/ToT, 하네스(루프·가드레일) |
| **개념도** | `[RLHF] SFT → 선호쌍 → RM → PPO(KL 페널티)`<br>`[RAFT] A: Oracle+Distractor SFT(RAG) / B: 보상 Top-K 반복 SFT(비RL)` |
| **구성요소** | 1. **RLHF(S·R·P)**: QA 기반 SFT → 선호쌍 RM 학습 → KL 페널티로 이탈 방지하며 PPO 최적화<br>2. **RAFT 2정의**: (A) Retrieval-Augmented FT(RAG 인용 내재화) / (B) Reward rAnked FT(PPO 없이 Top-K 반복 SFT)<br>3. **프롬프트 기법**: Zero/Few-shot, CoT·ToT, Role-playing, RAG 연계, 구조화 출력<br>4. **하네스**: 도구 인터페이스·컨텍스트 압축·Plan-Act-Observe-Reflect 루프·오류복구·가드레일 |
| **비교** | **프롬프트 엔지니어링**<br>- 단일 입력 텍스트 최적화 / 1회 출력 품질 유도<br><br>**하네스 엔지니어링**<br>- 외부 실행시스템·루프·도구·가드레일 설계 / 복잡 작업 다단계 완수 |
| **차별화** | 1. **[실무 패턴] 목적별 정렬 선택**: 선호정렬=RLHF / RAG=RAFT(A) / 안정정렬=RAFT(B) + RAG·CoT 이중 환각방지<br>2. **[답안 제언] 하네스 품질 관리**: 동일 모델도 가드레일·오류복구 하네스 설계가 에이전트 성공률 좌우 |
