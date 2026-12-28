---
title: "에이전틱 AI·MCP·멀티에이전트 구축 전략"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "MCP_JSON_RPC2", "Host_Client_Server", "A2A_MAS", "MCP7대위협"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/08_EmergingTech/agentic-ai-mcp-multiagent", "/docs/subnotes/06_InfoSecurity/mcp-security"]
---

# 에이전틱 AI·MCP·멀티에이전트 구축 전략

> **출제 포인트**: AI 에이전트와 외부 도구의 연동 복잡도를 `M×N → M+N`으로 축소하는 MCP(JSON-RPC 2.0, Host-Client-Server, stdio vs Streamable HTTP, OAuth 2.1)와 A2A 멀티에이전트 아키텍처를 설계하고, MCP 7대 위협(Tool Poisoning·Rug Pull·Shadowing 등) 대응 전략을 논하라.

## 1. 개요 및 3페이지 목차

- **정의**: 에이전틱 AI는 추론·계획·도구 호출·반성(ReAct)을 반복하는 자율형 AI이며, **MCP**는 Host와 외부 도구(Server)를 **JSON-RPC 2.0**으로 표준 연동(`M×N → M+N`)하는 프로토콜이다.
- **핵심 논지**: `MCP(도구)+A2A(에이전트) 계층 분리 → stdio/Streamable HTTP+OAuth 2.1 배치 → MCP 7대 위협 서명·핀닝·샌드박스·HITL 통제`가 성공 조건이다.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 자율 에이전틱 AI 전환과 `M×N` 커넥터 파편화 | 0.4p |
| II. MCP 아키텍처·인증 | Host-Client-Server, JSON-RPC 2.0, T·R·P, stdio vs Streamable HTTP, OAuth 2.1 | 0.9p |
| III. MAS & A2A | ReAct/Supervisor 패턴, MCP vs A2A(Agent Card) 구분 | 0.8p |
| IV. MCP 7대 위협·대응 | Tool Poisoning·Rug Pull·Shadowing 등 방어 설계 | 0.7p |
| V. 결론 | 안전한 엔터프라이즈 에이전틱 AI 거버넌스 제언 | 0.2p |

## 2. 핵심 도식

```text
[MCP Host(오케스트레이터)] ◄── A2A(Agent Card) ──► [타 전문 에이전트]
  ├─ Client1 ─(JSON-RPC 2.0 / stdio)─────────► [로컬 Server: 파일/DB]
  └─ Client2 ─(Streamable HTTP + OAuth 2.1)──► [원격 Server: ERP/SaaS]
     * T·R·P(Tools·Resources·Prompts) | 보안: 서명·핀닝·샌드박스·HITL·감사로그
```

## 3. 핵심 전개

### 3.1 MCP 전송방식 & MCP vs A2A

| 구분 | stdio (로컬) | Streamable HTTP (원격, SSE 대체) |
| :--- | :--- | :--- |
| **경로·인증** | `stdin`/`stdout` · OS 권한 | 단일 HTTP · **OAuth 2.1(PKCE)**+mTLS |
| **적합·확장** | 데스크톱·IDE (1:1) | 중앙 MCP 서버·클라우드 (수평 확장) |

- **MCP vs A2A**: MCP=에이전트↔도구(T·R·P), **A2A**=에이전트↔에이전트(`Agent Card`·Task).

### 3.2 MCP 7대 위협 및 방어

1. **Tool Poisoning**(설명 악성 지시) → 서명·신뢰 레지스트리
2. **Rug Pull**(사후 정의 변경) → **해시 핀닝**·재승인
3. **Tool Shadowing**(호출 가로채기) → 네임스페이스 격리
4. **Excessive Agency**(과권한) → 최소권한 OAuth 2.1·**HITL**
5. **간접 Prompt Injection** → 데이터 경계 분리·가드레일
6. **Credential·Confused Deputy** → Vault·단명 토큰·Audience 바인딩
7. **공급망 RCE·DoS** → 샌드박스·SBOM·Max-Step/예산 상한

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **무한 루프·비용 폭주** | 계획 실패 시 도구 반복 호출로 과금 폭발 | **Max-Iteration·Timeout·Budget Hard Cap** |
| **컨텍스트 오염** | 다수 Tool 스키마 일괄 주입 시 오호출 | **동적 도구 검색(Tool RAG)**·서브에이전트 분할 |
| **위임 감사 난해** | 비결정적 연쇄 호출로 원인 추적 곤란 | **OpenTelemetry(OTel) 트레이싱**·불변 감사 로그 |

## 5. 차별화 및 결론

- **차별화**: ① 2025 최신 스펙(`SSE→Streamable HTTP`, `OAuth 2.1`) 반영 ② 단일 LLM 보안과 MCP·A2A 계층 경계 명확화 ③ "에이전트=비신뢰 사용자" 원칙의 해시 핀닝·HITL·예산 상한 제시.
- **결론**: `M×N→M+N` 효율성과 Streamable HTTP·OAuth 2.1, MCP 7대 위협 통제를 초기 설계부터 내재화해야 한다.

## 연계 서브노트

- [에이전틱 AI, MCP 및 다중 에이전트 시스템(MAS)]({{< relref "/docs/subnotes/08_EmergingTech/agentic-ai-mcp-multiagent" >}})
- [MCP(Model Context Protocol) 보안 취약점]({{< relref "/docs/subnotes/06_InfoSecurity/mcp-security" >}})
