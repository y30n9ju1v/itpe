---
title: "DB 성능·인덱스·옵티마이저"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "DB 성능·인덱스·옵티마이저"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/03_DataProcessing/db-performance-tuning", "/docs/subnotes/03_DataProcessing/db-index-structures", "/docs/subnotes/03_DataProcessing/sql-join-optimizer"]
---

# DB 성능·인덱스·옵티마이저

> **출제 포인트**: DB 성능저하의 원인을 계층적으로 진단하고 SQL·인덱스·구조를 최적화하라

## 1. 답안 개요

**정의**: DB 성능관리는 측정 가능한 병목을 기준으로 실행계획, 접근경로, 메모리·I/O와 데이터 배치를 개선하는 활동이다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 측정, SQL | 0.8p |
| III. 적용·운영 | 인덱스, 구조 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [측정] → [SQL] → [인덱스] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 측정 | 응답시간·처리량·Wait Event |
| 2. SQL | 실행계획·Join 순서·통계 |
| 3. 인덱스 | B-Tree·Hash·선택도·Covering |
| 4. 구조 | Partition·Shard·Cache·Capacity |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 감각적 튜닝 | Baseline·AWR·재현시험 |
| 과도한 인덱스 | 쓰기비용·사용률 관리 |
| 통계 노후화 | 자동수집·Plan 안정화 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

단건 SQL 처방보다 업무 부하와 자원 대기를 측정해 가장 큰 병목부터 제거해야 한다.

## 연계 서브노트

- [db-performance-tuning]({{< relref "/docs/subnotes/03_DataProcessing/db-performance-tuning" >}})
- [db-index-structures]({{< relref "/docs/subnotes/03_DataProcessing/db-index-structures" >}})
- [sql-join-optimizer]({{< relref "/docs/subnotes/03_DataProcessing/sql-join-optimizer" >}})
