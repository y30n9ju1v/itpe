---
title: "SW 유지보수·재공학·기술부채"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "SW 유지보수·재공학·기술부채"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/sw-maintenance-3r", "/docs/subnotes/02_SoftwareEngineering/sw-technical-debt", "/docs/subnotes/02_SoftwareEngineering/sw-refactoring-badsmells"]
---

# SW 유지보수·재공학·기술부채

> **출제 포인트**: 레거시 시스템의 품질과 변경비용을 어떻게 진단하고 점진적으로 현대화할 것인가

## 1. 답안 개요

**정의**: SW 유지보수와 재공학은 운영 중 시스템의 오류·환경·기능·잠재결함을 개선하고 내부구조를 재구성해 수명과 변경성을 높이는 활동이다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 진단, 유형 | 0.8p |
| III. 적용·운영 | 개선, 부채 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [진단] → [유형] → [개선] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 진단 | 변경빈도·결함·복잡도·의존성·업무중요도 |
| 2. 유형 | 수정·적응·완전·예방 유지보수와 3R |
| 3. 개선 | 리팩토링·모듈화·테스트 안전망·Strangler |
| 4. 부채 | 원금·이자·위험·상환 Roadmap과 KPI |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| Big Bang 재개발 | 업무 Slice별 점진 교체 |
| 기능회귀 | 특성화 테스트·자동회귀 |
| 부채 은닉 | Backlog·이자지표·예산 할당 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

레거시 현대화는 전면 교체보다 위험과 가치가 큰 변경 경로부터 테스트 안전망 아래 점진적으로 부채를 상환해야 성공한다.

## 연계 서브노트

- [sw-maintenance-3r]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-maintenance-3r" >}})
- [sw-technical-debt]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-technical-debt" >}})
- [sw-refactoring-badsmells]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-refactoring-badsmells" >}})
