---
title: "에이전틱 AI, MCP 및 다중 에이전트 시스템(MAS)"
date: 2026-07-11T11:38:09+09:00
tags: ["최신기술", "AI", "에이전틱AI", "MCP", "멀티에이전트", "MAS", "서브노트"]
draft: false
past_exam_refs: ["PEIM 136회 (agentic-ai)", "PEIM 139회 (multi-agent-system)", "PEIM 136회 (mcp-model-context-protocol)"]
core_topic_refs: ["algo/topic12-3"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 에이전틱 AI, MCP 및 다중 에이전트 시스템(MAS) 서브노트

> **두음 머리에 박기 🧠**
> - **자·도·장·계·적 / T·R·P** (에이전틱: **자**율·**도**구·**장**기기억·**계**획·**적**응 / MCP: **T**ools·**R**esources·**P**rompts)
> - **오·전·검·실** (MAS: **오**케스트레이터 → **전**문 → **검**증(Critic) → **실**행)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **에이전틱 AI, MCP(Model Context Protocol), 다중 에이전트 시스템(MAS)** |
| **정의** | 자율 계획·도구 호출로 목표를 수행하는 **에이전틱 AI**, AI와 외부 도구를 표준 연결하는 **MCP**, 복수 에이전트가 협업하는 **MAS**다. |
| **키워드** | ReAct/CoT, JSON-RPC 2.0, M×N→M+N, T·R·P, PoLP/HITL |
| **개념도** | `[목표] → [계획(ReAct/CoT)] → [MCP(Client←JSON-RPC→Server)] → [메모리] → [검증]`<br>`[MAS] 오케스트레이터 → 전문 에이전트 → 검증(Critic) → 실행 에이전트` |
| **구성요소** | 1. **에이전틱 5특성**: 자율성·도구사용·장기기억·계획수립(ReAct/CoT)·적응성<br>2. **MCP**: Host–Client–Server, JSON-RPC 2.0(stdio/Streamable HTTP), Tools·Resources·Prompts<br>3. **MAS 4역할**: 오케스트레이터·전문·검증(Critic)·실행(병렬화·컨텍스트 한계 극복)<br>4. **보안위협·대책**: 프롬프트 인젝션·과도권한·툴체이닝 → PoLP/RBAC·샌드박스·HITL·감사로그 |
| **비교** | **단일 에이전트**<br>- LLM 1개 순차 처리 / 단순하나 자기검증·전문성 한계<br><br>**다중 에이전트(MAS)**<br>- 복수 에이전트 병렬 협업 / 상호검증 가능, 조율 오버헤드 증가 |
| **차별화** | 1. **[표준 권고] 과도권한 통제**: MCP 도구별 PoLP·서명검증 + 삭제·결제 등 비가역 작업 HITL 필수<br>2. **[답안 제언] 자율성 단계 도입**: 수동→반자동→고도자율 확장 및 트레이싱으로 책임 추적 |
