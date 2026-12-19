---
title: "SOC·SIEM·SOAR·CTEM"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "SOC·SIEM·SOAR·CTEM"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/siem-soar-ctem", "/docs/subnotes/06_InfoSecurity/ttps-attack-surface-lateral-movement", "/docs/subnotes/06_InfoSecurity/fds-fraud-detection-system"]
---

# SOC·SIEM·SOAR·CTEM

> **출제 포인트**: 위협 탐지·대응과 지속적 노출관리를 통합한 보안운영체계를 설계하라

## 1. 답안 개요

**정의**: 현대 SOC는 SIEM 분석, SOAR 자동대응과 CTEM의 노출 우선순위를 결합해 탐지부터 개선까지 폐루프를 구성한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 가시성, 탐지 | 0.8p |
| III. 적용·운영 | 대응, 개선 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [가시성] → [탐지] → [대응] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 가시성 | Asset·Log·Telemetry |
| 2. 탐지 | SIEM·UEBA·TTP Mapping |
| 3. 대응 | SOAR Playbook·Case |
| 4. 개선 | CTEM·검증·위험감축 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 경보 피로 | Use Case 튜닝·위험점수 |
| 자동화 오작동 | 승인단계·Rollback |
| 자산 누락 | 공격표면 지속 발견 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

경보 수가 아니라 실제 노출 감소와 탐지·대응시간 개선으로 SOC 성과를 측정해야 한다.

## 연계 서브노트

- [siem-soar-ctem]({{< relref "/docs/subnotes/06_InfoSecurity/siem-soar-ctem" >}})
- [ttps-attack-surface-lateral-movement]({{< relref "/docs/subnotes/06_InfoSecurity/ttps-attack-surface-lateral-movement" >}})
- [fds-fraud-detection-system]({{< relref "/docs/subnotes/06_InfoSecurity/fds-fraud-detection-system" >}})
