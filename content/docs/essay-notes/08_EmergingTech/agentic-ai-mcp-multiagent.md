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

## 1. 답안 개요

**정의**: 에이전틱 AI는 목표 달성을 위해 스스로 **추론·계획·도구 호출·결과 반성(ReAct)**을 반복하는 자율형 AI 시스템이며, **MCP(Model Context Protocol)**는 AI 애플리케이션(Host)과 외부 데이터·도구(Server)를 **JSON-RPC 2.0** 기반 표준 규격으로 연결(`M×N → M+N`)하는 개방형 프로토콜이다.

**핵심 논지**: 멀티에이전트(MAS)와 도구 연동이 기업 핵심 업무로 확대되면서 통합 비용과 보안 리스크가 동시에 폭발하고 있다. 따라서 **① MCP(에이전트↔도구) + A2A(에이전트↔에이전트) 계층 분리, ② stdio(로컬) vs Streamable HTTP+OAuth 2.1(원격) 적합 배치, ③ Tool Poisoning·Rug Pull·Shadowing 등 MCP 7대 위협에 대한 서명·격리·Human-in-the-Loop 통제**가 성공 조건이다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 단순 Q&A LLM→자율 실행 에이전틱 AI 전환과 `M×N` 커넥터 파편화 한계 | 0.4p |
| II. MCP 아키텍처 및 전송·인증 표준 | Host-Client-Server, JSON-RPC 2.0, 3대 프리미티브(Tools/Resources/Prompts), stdio vs Streamable HTTP, OAuth 2.1 | 0.9p |
| III. 멀티에이전트(MAS) 및 A2A 오케스트레이션 | ReAct/Supervisor/Hierarchical 패턴, MCP vs A2A 역할 구분, 상태·비용 제어 | 0.8p |
| IV. MCP 7대 보안 위협 및 개선방안 | Tool Poisoning/Rug Pull/Shadowing/Prompt Injection 등 7대 위협과 방어 설계 | 0.7p |
| V. 결론 | 안전한 엔터프라이즈 에이전틱 AI 거버넌스 제언 | 0.2p |

## 3. 핵심 도식

```text
[MCP(M×N → M+N) Host–Client–Server 구조 및 A2A 멀티에이전트 통합]

  ┌─────────────────────────────────────────────────────────────────────┐
  │  MCP Host (AI 앱 / 오케스트레이터 에이전트) ◄──── A2A(Agent Card) ──► [타 전문 에이전트]
  │   ├─ [MCP Client 1] ──(JSON-RPC 2.0)──┐    (에이전트 ↔ 에이전트 협업)
  │   └─ [MCP Client 2] ──(JSON-RPC 2.0)──┼──┐
  └───────────────────────────────────────┼──┼──────────────────────────┘
                                          │  │
           ┌──────────────────────────────┘  └──────────────────────────────┐
           ▼  stdio (로컬 프로세스)                  ▼  Streamable HTTP + OAuth 2.1 (원격)
  ┌───────────────────────────┐            ┌────────────────────────────────────┐
  │ MCP Server A (로컬 DB/파일)│            │ MCP Server B (사내 ERP/Git/SaaS)   │
  │ • Tools(행위 실행)         │            │ • 보안 관문: 서명·해시 고정(Pinning)│
  │ • Resources(읽기 전용 맥락)│            │ • 최소권한 토큰·승인(HITL)         │
  │ • Prompts(재사용 템플릿)   │            │ • 샌드박스 격리·감사 로그          │
  └───────────────────────────┘            └────────────────────────────────────┘
```

## 4. 상세 전개

### 4.1 MCP 핵심 구성요소 · 전송방식 비교 (`M×N → M+N`)

- **통합 효과**: `M`개 AI 모델 × `N`개 외부 도구의 개별 어댑터(`M×N`)를 **단일 표준 MCP 인터페이스(`M+N`)**로 단순화 ("AI의 USB-C 포트").
- **통신 규격**: **JSON-RPC 2.0** 메시지(Request/Response/Notification), 3대 프리미티브(**Tools**: 모델 호출 실행함수, **Resources**: 앱 제어 읽기 데이터, **Prompts**: 사용자 선택 템플릿).

| 비교 항목 | stdio 전송 (로컬) | Streamable HTTP (원격, 구 SSE 대체) |
| :--- | :--- | :--- |
| **통신 경로** | 표준 입출력(`stdin`/`stdout`) IPC | 단일 HTTP 엔드포인트 (`POST`/`GET`, 선택적 SSE 스트림) |
| **적합 환경** | 데스크톱·IDE·로컬 샌드박스 | **엔터프라이즈 중앙 MCP 서버·멀티테넌트 클라우드** |
| **인증 / 보안** | OS 프로세스 권한·환경변수 | **OAuth 2.1 (PKCE·Authorization Server 분리)** + mTLS |
| **확장성 / 운영** | 단일 클라이언트 1:1 종속 | 로드밸런싱·세션 ID·방화벽 친화적 수평 확장 |

### 4.2 MCP vs A2A (Agent-to-Agent) 비교

| 비교 축 | MCP (에이전트 ↔ 도구/데이터) | A2A (에이전트 ↔ 에이전트) |
| :--- | :--- | :--- |
| **연결 대상** | LLM 앱 ↔ API·DB·파일·외부 서비스 | 독립 자율 에이전트 ↔ 타 도메인 전문 에이전트 |
| **핵심 메커니즘** | `Tools / Resources / Prompts`, JSON-RPC 2.0 | **`Agent Card`(능력 명세), Task 생명주기·아티팩트 교환** |
| **역할 비유** | AI에게 손발·눈을 달아주는 규격 | 서로 다른 팀 전문가 간 협업·위임 규격 |

### 4.3 MCP 7대 주요 보안 위협 및 대응

| 번호 | 위협명 | 공격 메커니즘 | 핵심 방어 대책 |
| :---: | :--- | :--- | :--- |
| 1 | **Tool Poisoning** | 도구 설명(Description) 내 숨은 악성 지시로 LLM 조작 | 도구 메타데이터 **서명 검증·정적 스캔·신뢰 레지스트리** |
| 2 | **Rug Pull** | 승인 당시 정상 도구가 **사후 정의 변경**으로 악성화 | **도구 정의 해시 핀닝(Pinning)**, 변경 시 재승인 강제 |
| 3 | **Tool Shadowing** | 악성 MCP 서버가 다른 정상 도구의 호출을 가로채거나 오염 | 서버 네임스페이스 격리, 도구 출처 명시·우선순위 고정 |
| 4 | **Excessive Agency (과권한)** | 광범위 토큰/쓰기 권한 부여로 의도치 않은 삭제·송금 | **최소 권한 OAuth 2.1 스코프**, 고위험 작업 **HITL 승인** |
| 5 | **Prompt Injection (간접)** | MCP Resource 응답 문서 속 악성 명령으로 도구 연쇄 실행 | 신뢰/비신뢰 데이터 분리(Delimiters), **출력 가드레일** |
| 6 | **Credential / Token 유출** | 로컬 설정 파일 평문 API 키·혼동된 대리인(Confused Deputy) | Vault/OAuth 2.1 단명 토큰, 서버별 자격증명 완전 격리 |
| 7 | **공급망·RCE / DoS** | 악성 npm/pip MCP 패키지 설치, 무한 루프 도구 호출 | 컨테이너/샌드박스 격리, **SLSA/SBOM 검증**, Max-Step·비용 상한 |

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **에이전트 무한 루프·비용 폭주** | 계획 실패 시 도구 재호출 반복으로 토큰·API 과금 폭발 | **Max-Iteration/Timeout/Budget Hard Cap**, 상태 체크포인트·서킷브레이커 |
| **도구 수 증가에 따른 컨텍스트 오염** | 수십~수백 개 Tool 스키마를 프롬프트에 모두 주입 시 정확도 하락 | **동적 도구 검색(Tool RAG)**·도메인별 서브에이전트 분할 |
| **Confused Deputy(혼동된 대리인)** | 원격 MCP 서버가 타 사용자 권한으로 백엔드 API 오호출 | **OAuth 2.1 Audience 바인딩·사용자별 위임 토큰 전달(OBO)** |
| **멀티에이전트 디버깅·감사 난해** | 비결정적 위임 체인으로 실패 원인 추적 어려움 | **OpenTelemetry(OTel) 기반 에이전트 트레이싱**, 불변 도구 호출 감사 로그 |

## 6. 답안 차별화 포인트

- **2025 최신 MCP 스펙(`SSE → Streamable HTTP`, `OAuth 2.1`) 반영**: 구버전 HTTP+SSE 설명에 머물지 않고 **단일 엔드포인트 Streamable HTTP**와 **OAuth 2.1 기반 인가 아키텍처** 전환을 명시한다.
- **`ai-llm-security`와의 경계 명확화**: 단일 LLM의 프롬프트/출력 보안이 아니라 **외부 도구 연결 계층(MCP: Tool Poisoning/Rug Pull/Shadowing)과 멀티에이전트 위임(A2A)**에 특화됨을 강조한다.
- **"에이전트는 신뢰할 수 없는 사용자처럼 취급" 원칙**: 모든 MCP Server를 내부 격리 샌드박스에 두고 **해시 핀닝 + HITL + 예산 상한**으로 통제하는 엔터프라이즈 운영 설계를 제시한다.

## 7. 결론

에이전틱 AI는 MCP(도구 표준)와 A2A(에이전트 협업)를 통해 기업의 지능형 자동화를 실질적으로 가속하는 핵심 아키텍처다. 도입 시에는 `M×N → M+N` 효율성에만 주목하지 말고, Streamable HTTP·OAuth 2.1 전환과 MCP 7대 위협(Tool Poisoning·Rug Pull·Shadowing 등)에 대한 서명·핀닝·샌드박스·HITL 통제를 초기 설계부터 내재화해야 한다.

## 연계 서브노트

- [에이전틱 AI, MCP 및 다중 에이전트 시스템(MAS)]({{< relref "/docs/subnotes/08_EmergingTech/agentic-ai-mcp-multiagent" >}})
- [MCP(Model Context Protocol) 보안 취약점]({{< relref "/docs/subnotes/06_InfoSecurity/mcp-security" >}})
