---
title: "AI·LLM 보안·적대적 공격"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "AI·LLM 보안·적대적 공격"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/owasp-llm-top10-prompt-injection", "/docs/subnotes/06_InfoSecurity/ai-adversarial-attacks", "/docs/subnotes/06_InfoSecurity/mcp-security"]
---

# AI·LLM 보안·적대적 공격

> **출제 포인트**: 생성형 AI 서비스의 모델·데이터·프롬프트·도구연계 위험을 통합 통제하라

## 1. 답안 개요

**정의**: AI 보안은 학습·추론·에이전트 전 과정의 적대적 입력, 데이터 유출, 모델 오용과 도구권한 위험을 관리하는 체계다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 모델, 입출력 | 0.8p |
| III. 적용·운영 | 데이터, 에이전트 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [모델] → [입출력] → [데이터] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 모델 | Poisoning·Evasion·Extraction |
| 2. 입출력 | Prompt Injection·검증·필터 |
| 3. 데이터 | PII·RAG ACL·Leakage |
| 4. 에이전트 | MCP Tool 권한·Sandbox·승인 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 간접 주입 | 콘텐츠 격리·도구정책 |
| 과도한 권한 | 최소권한·Human Gate |
| 민감정보 출력 | DLP·Redaction·평가 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

LLM을 신뢰경계 안의 결정자가 아니라 검증과 최소권한이 필요한 비결정적 구성요소로 다뤄야 한다.

## 연계 서브노트

- [owasp-llm-top10-prompt-injection]({{< relref "/docs/subnotes/06_InfoSecurity/owasp-llm-top10-prompt-injection" >}})
- [ai-adversarial-attacks]({{< relref "/docs/subnotes/06_InfoSecurity/ai-adversarial-attacks" >}})
- [mcp-security]({{< relref "/docs/subnotes/06_InfoSecurity/mcp-security" >}})
