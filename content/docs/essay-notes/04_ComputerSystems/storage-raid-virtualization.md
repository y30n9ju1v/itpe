---
title: "스토리지·RAID·가상화"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "스토리지·RAID·가상화"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/04_ComputerSystems/storage-types-block-file-object", "/docs/subnotes/04_ComputerSystems/raid-storage", "/docs/subnotes/04_ComputerSystems/storage-virtualization"]
---

# 스토리지·RAID·가상화

> **출제 포인트**: 기업 스토리지의 성능·가용성·확장성을 위한 RAID와 가상화 설계를 제시하라

## 1. 답안 개요

**정의**: 스토리지 아키텍처는 블록·파일·객체 저장을 계층화하고 RAID와 가상화로 용량·성능·복구를 논리적으로 제공한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 유형, 보호 | 0.8p |
| III. 적용·운영 | 가상화, 운영 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [유형] → [보호] → [가상화] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 유형 | Block·File·Object |
| 2. 보호 | RAID 0/1/5/6/10 |
| 3. 가상화 | In-band·Out-of-band·SDS |
| 4. 운영 | Tiering·Snapshot·Replication |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| RAID 오해 | 백업·복제 별도 설계 |
| 재구축 위험 | Hot Spare·Scrub·분산 EC |
| 병목 은폐 | 종단 IOPS·Latency 관측 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

저장장치 선택은 용량보다 접근패턴·복구목표·장애영역을 함께 고려해야 한다.

## 연계 서브노트

- [storage-types-block-file-object]({{< relref "/docs/subnotes/04_ComputerSystems/storage-types-block-file-object" >}})
- [raid-storage]({{< relref "/docs/subnotes/04_ComputerSystems/raid-storage" >}})
- [storage-virtualization]({{< relref "/docs/subnotes/04_ComputerSystems/storage-virtualization" >}})
