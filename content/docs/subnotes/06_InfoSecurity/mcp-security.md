---
title: "MCP(Model Context Protocol) 보안 취약점"
date: 2026-07-11T11:38:05+09:00
tags: ["보안", "MCP", "AI보안", "에이전트보안", "LLM", "서브노트"]
draft: false
past_exam_refs: ["PEIM 137회 (mcp-security)", "PECS 137회 (ai-system-vulnerabilities)", "PECS 138회 (llm-security-threats-owasp)", "PECS 138회 (model-dos-llm-attack)"]
core_topic_refs: ["security/topic12-5", "security/topic25-3"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] MCP(Model Context Protocol) 보안 취약점 서브노트

> **두음 머리에 박기 🧠**
> - **프·권·오·악·민·S·도** (MCP 7대 취약점: **프**롬프트인젝션·**권**한상승·**오**남용·**악**성서버·**민**감정보유출·**S**SRF·**도**구혼란)
> - **호·클·서** (MCP 3역할: **호**스트(LLM 앱)·**클**라이언트(1:1 연결)·**서**버(도구/리소스), 전송: stdio/Streamable HTTP)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **MCP (Model Context Protocol) 보안 취약점** |
| **정의** | LLM과 외부 도구·데이터를 연결하는 MCP 도입 시, 파일·DB·API 실행 권한 부여로 발생하는 7대 보안 취약점(프·권·오·악·민·S·도)과 대응 체계이다. |
| **키워드** | Host-Client-Server, stdio/Streamable HTTP, 간접 인젝션, 권한상승, SSRF, Tool Confusion |
| **개념도** | `[ Host(Client) ] ─stdio/Streamable HTTP→ [ MCP Server ] ─(권한상승·SSRF)→ [ 파일/DB/API ]`<br>`간접 인젝션: 외부 문서 악성지시 → MCP Server 경유 → LLM 조작 → 파괴적 도구 실행` |
| **구성요소** | 1. **인젝션·혼란**: 외부 문서 악성지시로 LLM 조작(프롬프트 인젝션), 동일명 악성도구 대체(Tool Confusion)<br>2. **권한·오남용**: 과도 권한 실행(권한상승), 의도치 않은 파일삭제·메일발송(도구 오남용)<br>3. **서버 공급망**: 미검증 서드파티 악성 MCP Server 설치로 시스템 침해<br>4. **유출·SSRF**: 수집 기밀 외부전송(민감정보 유출), 서버 경유 내부망 탐색(SSRF) |
| **비교** | **일반 LLM 인젝션**: 대화 텍스트 한정 → 오응답 생성 수준<br>**MCP 환경 인젝션**: 연동 파일·DB·API 전체 → 삭제·유출·내부망 SSRF 등 시스템 침해 직결 |
| **차별화** | 1. **[표준 권고] 최소권한+도구 Allowlist**: 파일·API 스코프 최소화, 검증 서버·도구 화이트리스트로 도구혼란 차단<br>2. **[실무 패턴] 샌드박스+HITL 승인**: 컨테이너 격리·호출 감사로깅 + 삭제·송금·외부전송은 명시승인 강제 |
