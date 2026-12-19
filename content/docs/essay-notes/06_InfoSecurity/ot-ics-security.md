---
title: "OT·ICS 보안·IEC 62443"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "OT·ICS 보안·IEC 62443"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/ot-ics-security-purdue-62443", "/docs/subnotes/08_EmergingTech/opc-ua-industrial-protocol", "/docs/subnotes/06_InfoSecurity/n2sf-network-security"]
---

# OT·ICS 보안·IEC 62443

> **출제 포인트**: 가용성과 안전을 우선하는 OT/ICS 환경의 심층방어체계를 논하라

## 1. 답안 개요

**정의**: OT 보안은 산업제어의 안전·가용성을 보존하면서 Purdue 계층과 Zone/Conduit로 자산·통신을 분리하고 통제한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 분류, 분리 | 0.8p |
| III. 적용·운영 | 통제, 운영 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [분류] → [분리] → [통제] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 분류 | Asset·Criticality·Purdue |
| 2. 분리 | Zone·Conduit·DMZ·단방향 |
| 3. 통제 | Allowlist·Jump Server·MFA |
| 4. 운영 | Passive Monitoring·Patch 대안·복구 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 레거시 취약성 | 보상통제·망분리 |
| 가동중단 | 시험환경·정비창구 |
| IT-OT 확산 | 경계통제·원격접속 관리 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

OT에서는 최신 보안기능보다 공정 안전과 가용성을 해치지 않는 계층적 보상통제가 중요하다.

## 연계 서브노트

- [ot-ics-security-purdue-62443]({{< relref "/docs/subnotes/06_InfoSecurity/ot-ics-security-purdue-62443" >}})
- [opc-ua-industrial-protocol]({{< relref "/docs/subnotes/08_EmergingTech/opc-ua-industrial-protocol" >}})
- [n2sf-network-security]({{< relref "/docs/subnotes/06_InfoSecurity/n2sf-network-security" >}})
