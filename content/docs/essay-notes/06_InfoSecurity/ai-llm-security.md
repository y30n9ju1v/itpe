---
title: "AI·LLM 보안·적대적 공격"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "OWASP_LLM_2025", "프롬프트인젝션", "적대적공격", "가드레일"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/owasp-llm-top10-prompt-injection", "/docs/subnotes/06_InfoSecurity/ai-adversarial-attacks", "/docs/subnotes/06_InfoSecurity/mcp-security"]
---

# AI·LLM 보안·적대적 공격

> **출제 포인트**: OWASP LLM Top 10 2023 vs 2025 버전 변화를 비교하고, 프롬프트 인젝션·Unbounded Consumption(Model DoS)·적대적 공격에 대응하는 Prompt/Data 분리, 다층 Guardrails 및 AI Red Teaming 아키텍처를 설계하라.

## 1. 답안 개요

**정의**: AI·LLM 보안은 대규모 언어모델 및 생성형 AI 애플리케이션을 대상으로 한 직접·간접 프롬프트 인젝션, 자원 소진(Model DoS/Unbounded Consumption), 학습·추론 단계 적대적 공격(Evasion/Poisoning)을 식별하고, 입출력 검증·권한 최소화·지속적 레드티밍으로 안전성과 신뢰성을 보장하는 보안 체계다.

**핵심 논지**: LLM은 **명령(Instruction)과 데이터(Data)가 동일한 토큰 시퀀스로 처리되는 구조적 취약점**을 지니므로, 전통적 WAF/정규식 방어만으로는 불충분하며 **OWASP LLM Top 10:2025 최신 위협 모델 기반의 다층 방어(입력·검색·추론·도구·출력)와 상시 레드티밍**이 필수다. (단, 멀티에이전트·MCP 프로토콜 자체의 도구 중독과 오케스트레이션은 별도 논제인 *에이전틱 AI·MCP*와 경계를 구분한다.)

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | LLM의 명령-데이터 미분리 한계와 전통 웹 보안 대비 패러다임 변화 | 0.4p |
| II. OWASP LLM Top 10: 2023 vs 2025 비교 | 항목 명칭·순위 개편, 신규 위협(System Prompt Leakage·Vector/Embedding) | 0.8p |
| III. 핵심 공격 기법 및 다층 방어 아키텍처 | 직접/간접 인젝션, Model DoS vs Unbounded Consumption, Prompt/Data 분리·Guardrails | 0.9p |
| IV. AI Red Teaming 및 경계 구분 | 자동화 레드티밍·적대적 훈련, 에이전틱 AI/MCP 보안 경계 및 실무 쟁점 | 0.7p |
| V. 결론 | Security by Design 기반 LLM 보안 거버넌스 제언 | 0.2p |

## 3. 핵심 도식

```text
[LLM 다층 방어(Defense-in-Depth) 및 Prompt/Data 분리 아키텍처]

  [사용자 입력] ──► [1. 입력 가드레일] ──► [2. Prompt/Data 경계 격리] ──► [3. LLM 추론 엔진]
   [외부 문서/RAG]   • 인젝션 분류기        • System(신뢰) vs XML/구분자    • 토큰/비용 쿼터 제한
   (간접 인젝션 위험) • PII 마스킹/탈옥탐지    • RAG 문서 내 명령 무시 지침    • Least-Agency(도구 승인)
                                                                                 │
                                                                                 ▼
  [사용자/외부시스템] ◄── [5. 출력 검증/실행] ◄── [4. 출력 가드레일] ◄── [응답 초안]
   • XSS/SQLi 이스케이프   • 민감정보·시크릿 필터   • 근거 검증(Grounding)
   • Human-in-the-Loop     • System Prompt 유출 차단
```

## 4. 상세 전개

### 4.1 OWASP Top 10 for LLM Applications: 2023 vs 2025 비교

| 순위 | OWASP LLM Top 10:2023 | OWASP LLM Top 10:2025 (핵심 변경) | 주요 변화 포인트 |
| :---: | :--- | :--- | :--- |
| **LLM01** | Prompt Injection | **Prompt Injection** | 직접·간접 인젝션 및 멀티모달 우회 포괄 |
| **LLM02** | Insecure Output Handling | **Sensitive Information Disclosure** | 구 LLM06 승격, 학습/RAG 민감정보 유출 최우선 |
| **LLM03** | Training Data Poisoning | **Supply Chain** | 구 LLM05 이동, 모델·LoRA·데이터셋·라이브러리 통합 |
| **LLM04** | **Model Denial of Service** | **Data and Model Poisoning** | 구 LLM03 이동, RAG·파인튜닝 오염 포함 |
| **LLM05** | Supply Chain Vulnerabilities | **Improper Output Handling** | 구 LLM02 이동, 코드/마크다운/명령 주입 |
| **LLM06** | Sensitive Information Disclosure | **Excessive Agency** | 구 LLM08 승격, 에이전트 과권한·무승인 실행 위험 |
| **LLM07** | Insecure Plugin Design | **System Prompt Leakage** | **신규**, 내부 지침·API 구조 노출 위험 |
| **LLM08** | Excessive Agency | **Vector and Embedding Weaknesses** | **신규**, RAG 임베딩 역추론·권한 우회·오염 |
| **LLM09** | Overreliance | **Misinformation** | 구 LLM09 구체화, 환각(Hallucination)·신뢰남용 |
| **LLM10** | Model Theft | **Unbounded Consumption** | 구 LLM04 확장, DoS + **토큰 과금 폭탄(DoW)**·모델 추출 |

### 4.2 적대적 공격(Adversarial Attack) 유형 및 방어

- **회피 공격(Evasion)**: 추론 시 입력에 미세한 섭동(Perturbation) 추가 또는 적대적 접미사(GCG Suffix)로 안전 정렬 우회(Jailbreak). → *방어: 적대적 훈련(Adversarial Training), 입력 정제/재토큰화*.
- **오염 공격(Poisoning)**: 학습/RAG 데이터에 백도어 트리거 주입. → *방어: 데이터 출처 서명 검증, 이상치 탐지, 신뢰 도메인 화이트리스트*.
- **Model DoS / Unbounded Consumption(LLM10:2025)**: 초장문 프롬프트, 스펀지 예제(Sponge Example), 무한 재귀 에이전트 루프로 GPU 고갈 및 API 과금 폭탄(Denial of Wallet) 유발. → *방어: 사용자별 토큰/요청 Rate Limiting, 입력/출력 `max_tokens` 상한, 타임아웃·비용 서킷브레이커*.

### 4.3 `ai-llm-security` vs `agentic-ai-mcp-multiagent` 경계

- **본 노트(`ai-llm-security`)**: 단일/응용 LLM의 **모델·프롬프트·RAG 데이터·출력 보안**(인젝션, 적대적 공격, Unbounded Consumption, 가드레일, 레드티밍).
- **에이전틱 AI·MCP(`08_EmergingTech/agentic-ai-mcp-multiagent`)**: **MCP(JSON-RPC 2.0, Host-Client-Server)**, Tool Poisoning/Rug Pull/Shadowing, OAuth 2.1, 다중 에이전트(A2A) 오케스트레이션 설계.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **간접 프롬프트 인젝션 완벽 차단 불가** | 데이터와 명령이 동일 토큰 공간 공유, 규칙 기반 필터 우회 쉬움 | **Spotlighting/Delimiters**로 Prompt-Data 분리, **이중 LLM(Dual-LLM)** 아키텍처, 권한 최소화 |
| **가드레일 지연시간·오탐(Over-refusal)** | 별도 분류기 모델 추가 시 TTFT 증가 및 정상 질문 과잉 차단 | 1차 경량 필터(규칙·PII) → 2차 비동기 심층 검증, 도메인별 정밀 튜닝·화이트리스트 |
| **RAG 임베딩·권한 유출(LLM08:2025)** | 타 부서 문서가 벡터 검색 후 컨텍스트에 혼입되어 답변 노출 | 문서 청크 단위 **ACL Pre-filtering**, 임베딩 접근통제, 민감 문서 인덱싱 제외 |
| **Denial of Wallet(비용 폭탄)** | 종량제 API 환경에서 대량·장문 추론 요청으로 예산 고갈 | **LLM Gateway** 기반 테넌트별 TPM/RPM/일일 예산 Hard Cap, 시맨틱 캐싱 적용 |

## 6. 답안 차별화 포인트

- **2023 vs 2025 번호 혼용 방지 선언**: 많은 수험생이 2023판 `LLM04=Model DoS`를 2025판에 그대로 오기한다. **2025판 `LLM07 System Prompt Leakage`, `LLM08 Vector/Embedding`, `LLM10 Unbounded Consumption(DoW 포함)`** 변화를 정확히 대조해 최신성을 입증한다.
- **System Prompt는 비밀 저장소(Secret Store)가 아니다**: "시스템 프롬프트에 API 키·업무 로직 비밀을 넣지 않는 설계 원칙"을 `LLM07` 대응의 핵심 원칙으로 제시한다.
- **AI Red Teaming 지속화(Garak/PyRIT 등)**: 일회성 모의해킹 대신 배포 전후 CI/CD 파이프라인에 자동화 적대적 프롬프트 테스트(NIST AI RMF 연계)를 편입해 회귀 취약점을 탐지한다.

## 7. 결론

AI·LLM 보안의 핵심은 완벽한 단일 필터에 의존하는 것이 아니라, OWASP LLM Top 10:2025를 기준으로 **명령-데이터 분리, 입력·출력 가드레일, 토큰 쿼터(DoW 방어), 권한 최소화(Least-Agency)**를 계층화하는 데 있다. 정기적·자동화된 AI Red Teaming과 에이전트·MCP 보안 통제를 결합해야 안전하고 신뢰할 수 있는 엔터프라이즈 AI 운영이 가능하다.

## 연계 서브노트

- [OWASP LLM Top 10 2023 아카이브, 프롬프트 인젝션 및 Model DoS]({{< relref "/docs/subnotes/06_InfoSecurity/owasp-llm-top10-prompt-injection" >}})
- [AI 적대적 공격 및 프라이버시 보호]({{< relref "/docs/subnotes/06_InfoSecurity/ai-adversarial-attacks" >}})
- [MCP(Model Context Protocol) 보안 취약점]({{< relref "/docs/subnotes/06_InfoSecurity/mcp-security" >}})
