---
title: "가용성·신뢰성·회복탄력성"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "가용성·신뢰성·회복탄력성"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/07_SystemEvaluation/system-availability", "/docs/subnotes/04_ComputerSystems/dr-strategy-availability", "/docs/subnotes/04_ComputerSystems/server-network-redundancy"]
---

# 가용성·신뢰성·회복탄력성

> **출제 포인트**: 고가용 시스템의 신뢰성 지표와 장애예방·복구 설계방안을 논하라

## 1. 답안 개요

**정의**: 가용성과 회복탄력성은 장애 빈도와 복구시간을 관리하고 중복·격리·자동복구로 서비스 목표를 지속 충족하는 능력이다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 지표, 예방 | 0.8p |
| III. 적용·운영 | 복구, 검증 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [지표] → [예방] → [복구] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 지표 | MTBF·MTTR·Availability·SLO |
| 2. 예방 | 이중화·격리·용량 |
| 3. 복구 | Failover·Backup·DR |
| 4. 검증 | Chaos·훈련·Error Budget |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 공통원인 장애 | Failure Domain 분리 |
| 자동전환 실패 | 정기 Failover 시험 |
| 지표 착시 | 사용자 여정 SLI |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

가용성은 부품 중복이 아니라 사용자 관점 목표와 검증된 복구능력으로 확보한다.

## 연계 서브노트

- [system-availability]({{< relref "/docs/subnotes/07_SystemEvaluation/system-availability" >}})
- [dr-strategy-availability]({{< relref "/docs/subnotes/04_ComputerSystems/dr-strategy-availability" >}})
- [server-network-redundancy]({{< relref "/docs/subnotes/04_ComputerSystems/server-network-redundancy" >}})
