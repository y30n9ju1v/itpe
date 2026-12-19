---
title: "OS 프로세스·스케줄링·동기화"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "OS 프로세스·스케줄링·동기화"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/04_ComputerSystems/process-lifecycle-context-switch", "/docs/subnotes/04_ComputerSystems/os-scheduling", "/docs/subnotes/04_ComputerSystems/os-synchronization", "/docs/subnotes/04_ComputerSystems/deadlock-banker"]
---

# OS 프로세스·스케줄링·동기화

> **출제 포인트**: 운영체제의 프로세스 관리와 CPU 스케줄링, 동기화 및 교착상태 대응을 논하라

## 1. 답안 개요

**정의**: 운영체제는 프로세스 상태와 문맥을 관리하고 스케줄링·동기화로 공유자원을 안전하고 공정하게 배분한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 프로세스, 스케줄링 | 0.8p |
| III. 적용·운영 | 동기화, 교착 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [프로세스] → [스케줄링] → [동기화] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 프로세스 | PCB·상태·Context Switch |
| 2. 스케줄링 | FCFS·SJF·RR·Priority |
| 3. 동기화 | Mutex·Semaphore·Monitor |
| 4. 교착 | 조건·예방·회피·탐지 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 기아 | Aging·공정 큐 |
| 경쟁조건 | 임계구역·원자연산 |
| 교착 | 자원순서·Banker·복구 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

효율·응답성·공정성·안전성의 상충을 워크로드 특성에 맞게 조정해야 한다.

## 연계 서브노트

- [process-lifecycle-context-switch]({{< relref "/docs/subnotes/04_ComputerSystems/process-lifecycle-context-switch" >}})
- [os-scheduling]({{< relref "/docs/subnotes/04_ComputerSystems/os-scheduling" >}})
- [os-synchronization]({{< relref "/docs/subnotes/04_ComputerSystems/os-synchronization" >}})
- [deadlock-banker]({{< relref "/docs/subnotes/04_ComputerSystems/deadlock-banker" >}})
