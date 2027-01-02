---
title: "OWASP LLM Top 10 2023 아카이브, 프롬프트 인젝션 및 Model DoS"
date: 2026-07-11T11:38:05+09:00
tags: ["보안", "LLM보안", "OWASP", "프롬프트인젝션", "ModelDoS", "AI보안", "서브노트"]
draft: false
past_exam_refs: ["PEIM 136회 (owasp-llm-top10)", "PEIM 138회 (prompt-injection)", "PECS 138회 (llm-security-threats-owasp)", "PECS 138회 (model-dos-llm-attack)"]
core_topic_refs: ["security/topic12-5", "security/topic25-1"]
source_status: "기출+핵토 통합"
priority: "B"
verified_at: "2026-12-13"
weight: 2
---

# [B] OWASP LLM Top 10 2023 아카이브, 프롬프트 인젝션 및 Model DoS 서브노트

> **버전 안내**: 아래 본문은 기출 대비용 **OWASP LLM Top 10:2023 아카이브**이며, **2025판** 주요 개편 내역은 비교 행에 병기했다([OWASP GenAI Security Project](https://genai.owasp.org/initiatives/top-10-for-llm-and-genai/)).

> **두음 머리에 박기 🧠**
> - **프·출·오·D·공·민·플·에·과·도** (OWASP LLM Top 10 2023 순서: LLM01 **프**롬프트인젝션, LLM02 안전하지않은 **출**력처리, LLM03 학습데이터 **오**염, LLM04 모델 **D**oS, LLM05 **공**급망취약점, LLM06 **민**감정보노출, LLM07 불안전한 **플**러그인, LLM08 과도한 **에**이전트권한, LLM09 **과**신, LLM10 모델 **도**용)
> - **직·간·탈** (프롬프트 인젝션 3대 유형: **직**접 인젝션, **간**접 인젝션, **탈**옥 Jailbreak)
> - **재·컨·중·자·스** (Model DoS 5대 공격 유형: **재**귀적 프롬프트 Recursive Prompt, **컨**텍스트 윈도우 플러딩, 복잡한 **중**첩 조건문 Nested Instruction, **자**원집약 쿼리, **스**펀지 Sponge Attack)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **OWASP LLM Top 10 (2023 아카이브) 및 LLM 특화 공격: 프롬프트 인젝션 (Prompt Injection) / Model DoS** |
| **정의** | OWASP의 LLM 애플리케이션 위험 분류는 판본에 따라 번호와 범위가 달라진다. 2023판은 LLM01에 프롬프트 인젝션, LLM04에 모델 서비스 거부를 두며 2025판의 자원 소비 위험은 LLM10에서 다룬다. |
| **키워드** | LLM01~LLM10, 직접/간접 프롬프트 인젝션, Jailbreak, Model DoS, Rate Limiting, MCP, Excessive Agency |
| **개념도** | **[ LLM 애플리케이션 공격 표면과 방어 파이프라인 ]**<br>`[ 사용자 입력 / 외부 문서(간접 인젝션) ] ──➔ [ 입력 검증·필터링 ] ──➔ [ LLM 추론 엔진 ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[ Rate Limiting / 토큰 상한 (Model DoS 방어) ] ◀── GPU/메모리 자원 보호`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[ 출력 검증 (LLM02) ] ──➔ [ 최소권한 도구·플러그인 실행 (LLM07/08) ] ──➔ [ 최종 응답 ]` |
| **구성요소** | 1. **LLM01 프롬프트 인젝션**: 직접("이전 지시 무시" 등 직접입력) / 간접(크롤링 웹문서·파일에 숨은 지시문) / 탈옥(역할극 등 안전필터 우회)<br>2. **LLM04 Model DoS**: Recursive Prompt(무한 재귀응답 유도), Context Window Flooding(초대형 프롬프트), Nested Instruction(중첩조건문 → 추론트리 폭발), Sponge Attack(최대계산량 유발 패턴) — 패킷이 아닌 **토큰 계산비용** 악용, 과금피해 유발<br>3. **LLM05/07/08 (공급망·플러그인·에이전트)**: 오염된 사전학습모델·플러그인 사용, 미검증 도구연동, 에이전트에 불필요한 시스템권한 부여<br>4. **LLM06 민감정보노출**: 학습데이터 기억(Memorization)이 응답에 그대로 노출<br>5. **LLM09/10 (과신·모델도용)**: 출력 미검증 의사결정 위임, 쿼리반복 통한 모델가중치 역공학 복제 |
| **비교** | **전통적 DoS**<br>- 공격수단: 네트워크 패킷 폭주(대역폭/커넥션 고갈)<br>- 탐지·방어: 트래픽 볼륨기반 IDS/IPS, 방화벽 차단<br><br>**Model DoS**<br>- 공격수단: 소수 정상 HTTP 요청 내 고비용 토큰연산(재귀·초대형 컨텍스트) 악용<br>- 탐지·방어: 토큰단위 Rate Limiting, 추론 타임아웃, 쿼리복잡도 사전평가 — 볼륨아닌 **연산비용** 기준 방어<br><br>**OWASP LLM Top 10:2025 요약(현행 기준)**<br>- 01 Prompt Injection · 02 Sensitive Info Disclosure · 03 Supply Chain · 04 Data & Model Poisoning · 05 Improper Output Handling<br>- 06 Excessive Agency · **07 System Prompt Leakage(신규)** · **08 Vector & Embedding Weaknesses(신규)** · 09 Misinformation · 10 Unbounded Consumption(구 Model DoS 확장) |
| **차별화** | [답안 제언] 문제의 판본을 먼저 표시한 뒤 2023 LLM04와 2025 LLM10의 범위 차이 확인<br>[일반적 실무 패턴] 입력 출처 구분·도구 권한 최소화·요청별 사용량 제한·비용 경보 |

**근거 자료**　[OWASP 2025 LLM10 자원 소비](https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/)
