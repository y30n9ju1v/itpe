---
title: "에이전틱 AI·MCP·멀티에이전트 구축 전략"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "에이전틱AI", "MCP", "멀티에이전트", "가드레일"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/08_EmergingTech/agentic-ai-mcp-multiagent", "/docs/subnotes/06_InfoSecurity/mcp-security"]
---

# 에이전틱 AI·MCP·멀티에이전트 구축 전략

> **출제 포인트**: 자율성의 이점과 함께 도구권한·신뢰경계·실패복구·평가 가능성을 설계한다.

## 1. 답안 개요

**정의**: 에이전틱 AI는 목표를 분해·계획하고 도구와 기억을 사용해 피드백 루프로 과업을 수행하는 시스템이며, MCP는 모델과 외부 도구·데이터의 표준 연결을, 멀티에이전트는 역할 분담 협업을 지원한다.

## 2. 목표 구조

```text
User Goal → Orchestrator → Planner → Specialist/Critic/Executor
                  │                    │
             Memory/Context       MCP Client
                                       ↓
                          MCP Servers: Tool·Resource·Prompt
                                       ↓
                   Policy·Approval·Sandbox·Audit·Evaluation
```

## 3. 권장 목차

1. 에이전틱 AI 특징과 기존 챗봇 비교
2. Plan-Act-Observe-Reflect 실행 구조
3. MCP Host-Client-Server와 프리미티브
4. 멀티에이전트 협업·조정 패턴
5. 보안·평가·운영 가드레일

## 4. 설계 항목

| 영역 | 핵심 결정 |
| :--- | :--- |
| 계획 | ReAct/Planner, 최대 단계, 중단조건 |
| 도구 | 허용목록, 입력검증, 최소권한, 멱등성 |
| 기억 | 세션/장기기억 분리, 출처·만료·개인정보 |
| 협업 | 중앙 오케스트레이션 vs 분산 협상 |
| 검증 | Critic·규칙·Human Approval·사후평가 |

## 5. 주요 위험과 통제

- Prompt Injection → 데이터·명령 분리, 도구별 정책집행
- 과도한 권한 → 단기 자격증명·세분 권한·승인 게이트
- 무한루프·비용폭증 → 예산·단계·시간 제한과 Circuit Breaker
- 에이전트 간 오염 → 신뢰등급·스키마 검증·격리 컨텍스트
- 책임 불명확 → 계획·도구호출·결과·승인 전 과정 추적

## 6. 평가와 결론

Task Success, Tool Correctness, Policy Violation, Human Intervention, Cost/Latency를 함께 측정한다. 자율성은 최대화 대상이 아니라 위험과 업무가치에 맞게 조절할 변수이며, 되돌릴 수 없는 행위에는 사람 승인을 유지해야 한다.

## 연계 서브노트

- [에이전틱 AI·MCP·멀티에이전트]({{< relref "/docs/subnotes/08_EmergingTech/agentic-ai-mcp-multiagent" >}})
- [MCP 보안]({{< relref "/docs/subnotes/06_InfoSecurity/mcp-security" >}})
