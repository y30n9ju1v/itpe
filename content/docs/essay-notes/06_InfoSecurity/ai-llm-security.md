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

## 1. 개요 및 3페이지 목차

- **정의**: LLM 대상 프롬프트 인젝션·자원소진(Unbounded Consumption)·적대적 공격을 가드레일·최소권한·레드티밍으로 방어하는 체계.
- **핵심 논지**: 명령과 데이터가 동일 토큰 공간에 공존하므로 `OWASP LLM Top 10:2025` 기반 다층 방어와 자동화 레드티밍을 결합해야 함(MCP는 에이전틱 AI 논제와 구분).

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 명령-데이터 미분리 한계, 패러다임 변화 | 0.4p |
| II. OWASP 2023 vs 2025 | 순위 개편, 신규 위협(System Prompt·Vector) | 0.8p |
| III. 공격·다층 방어 | 인젝션·Unbounded Consumption(DoW)·가드레일 | 0.9p |
| IV. 레드티밍·쟁점 | AI Red Teaming, RAG 권한·오탐·DoW 개선 | 0.7p |
| V. 결론 | Security by Design LLM 거버넌스 제언 | 0.2p |

## 2. 핵심 도식

```text
[입력/RAG] ─► [입력 가드레일(PII·탈옥)] ─► [Prompt/Data 격리(Spotlighting)] ─► [LLM(쿼터·Least-Agency)]
           ─► [출력 가드레일(비밀·System Prompt 차단)] ─► [검증(XSS/SQLi·HITL)] ─► [사용자/외부]
```

## 3. 핵심 전개

### 3.1 OWASP LLM Top 10: 2023 vs 2025 변화

| 순위 | 2023판 | **2025판 (핵심 변경)** | 포인트 |
| :---: | :--- | :--- | :--- |
| **01~02** | Prompt Inj / Insecure Out | **Prompt Injection / Sensitive Info Disclosure** | 학습·RAG 유출 승격 |
| **03~05** | Poisoning / Model DoS / Supply | **Supply Chain / Data·Model Poisoning / Improper Out** | LoRA·RAG 오염 반영 |
| **06~07** | Sensitive / Plugin | **Excessive Agency / System Prompt Leakage(신규)** | 과권한·내부지침 노출 |
| **08~10** | Agency / Overreliance / Theft | **Vector·Embedding(신규) / Misinformation / Unbounded Consumption** | RAG 취약·**DoW** 확장 |

### 3.2 적대적 공격 및 Unbounded Consumption 방어

- **Evasion·Poisoning**: 섭동·GCG Suffix 탈옥(적대적 훈련·정제) / 학습·RAG 백도어(출처 서명·이상치 탐지).
- **Unbounded Consumption(LLM10)**: 장문·스펀지 예제·무한루프 과금폭탄(DoW) → TPM/RPM·`max_tokens`·비용 서킷브레이커.

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **간접 인젝션·오탐** | 명령·데이터 혼재, 분류기 지연·과잉차단 | **Spotlighting/Dual-LLM** + 1차 경량·2차 비동기 심층검증 |
| **RAG 권한 유출(LLM08)** | 타 부서 문서가 벡터 검색 컨텍스트 혼입 | 청크 **ACL Pre-filtering**, 민감문서 인덱싱 제외 |
| **Denial of Wallet** | 종량제 API 대량 추론으로 예산 고갈 | **LLM Gateway** 테넌트 예산 Hard Cap + 시맨틱 캐싱 |

## 5. 차별화 및 결론

- **차별화**: ① 2023(`LLM04 DoS`) vs 2025(`LLM07·08 신규`, `LLM10 Unbounded`) 정합 ② **System Prompt≠비밀저장소** ③ CI/CD **AI Red Teaming(Garak/PyRIT)**.
- **결론**: 명령-데이터 분리·가드레일·토큰 쿼터·Least-Agency와 상시 레드티밍 결합이 핵심이다.

## 연계 서브노트

- [OWASP LLM Top 10 2023 아카이브, 프롬프트 인젝션 및 Model DoS]({{< relref "/docs/subnotes/06_InfoSecurity/owasp-llm-top10-prompt-injection" >}})
- [AI 적대적 공격 및 프라이버시 보호]({{< relref "/docs/subnotes/06_InfoSecurity/ai-adversarial-attacks" >}})
- [MCP(Model Context Protocol) 보안 취약점]({{< relref "/docs/subnotes/06_InfoSecurity/mcp-security" >}})
