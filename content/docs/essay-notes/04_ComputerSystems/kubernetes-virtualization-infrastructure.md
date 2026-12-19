---
title: "가상화·컨테이너·Kubernetes 인프라"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "가상화·컨테이너·Kubernetes 인프라"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/04_ComputerSystems/k8s-virtualization", "/docs/subnotes/04_ComputerSystems/serverless-faas", "/docs/subnotes/04_ComputerSystems/server-network-redundancy"]
---

# 가상화·컨테이너·Kubernetes 인프라

> **출제 포인트**: VM과 컨테이너의 차이를 비교하고 Kubernetes 기반 운영체계를 설계하라

## 1. 답안 개요

**정의**: 클라우드 네이티브 인프라는 VM의 강한 격리와 컨테이너의 이식성을 조합하고 Kubernetes로 선언적 배치·확장·복구를 자동화한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 격리, 오케스트레이션 | 0.8p |
| III. 적용·운영 | 운영, 신뢰성 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [격리] → [오케스트레이션] → [운영] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 격리 | Hypervisor·Namespace·cgroup |
| 2. 오케스트레이션 | Pod·Deployment·Service |
| 3. 운영 | Scheduler·Autoscale·Self-healing |
| 4. 신뢰성 | 보안정책·관측·DR |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 공유커널 위험 | Runtime 격리·정책 |
| 상태관리 실패 | PV·Backup·Operator |
| 복잡성 증가 | Platform 표준·SRE |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

Kubernetes 도입은 배포도구가 아니라 표준 실행환경과 운영책임모델의 전환이다.

## 연계 서브노트

- [k8s-virtualization]({{< relref "/docs/subnotes/04_ComputerSystems/k8s-virtualization" >}})
- [serverless-faas]({{< relref "/docs/subnotes/04_ComputerSystems/serverless-faas" >}})
- [server-network-redundancy]({{< relref "/docs/subnotes/04_ComputerSystems/server-network-redundancy" >}})
