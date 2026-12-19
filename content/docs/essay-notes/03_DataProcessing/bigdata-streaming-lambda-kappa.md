---
title: "빅데이터 스트리밍·Lambda·Kappa"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "빅데이터 스트리밍·Lambda·Kappa"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/03_DataProcessing/bigdata-platform-lambda-kappa-kafka", "/docs/subnotes/03_DataProcessing/db-cap-pacelc", "/docs/subnotes/03_DataProcessing/distributed-db-transparency"]
---

# 빅데이터 스트리밍·Lambda·Kappa

> **출제 포인트**: 대규모 실시간 데이터 처리 아키텍처의 선택 기준과 운영방안을 논하라

## 1. 답안 개요

**정의**: 스트리밍 아키텍처는 지속 유입 데이터를 분산 로그와 상태 처리로 낮은 지연에 분석하며 Lambda와 Kappa는 배치·실시간 경로 구성 방식이다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 수집, 처리 | 0.8p |
| III. 적용·운영 | 구조, 운영 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [수집] → [처리] → [구조] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 수집 | Kafka·Partition·Offset |
| 2. 처리 | Window·State·Event Time |
| 3. 구조 | Lambda 이중경로·Kappa 단일경로 |
| 4. 운영 | Exactly-once·Schema·Replay |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 중복·순서오류 | Idempotency·Watermark |
| 운영 복잡성 | 표준 Pipeline·관측 |
| 스키마 파괴 | Registry·호환성 검사 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

실시간성 자체보다 정합성·재처리·운영역량을 기준으로 처리 구조를 선택해야 한다.

## 연계 서브노트

- [bigdata-platform-lambda-kappa-kafka]({{< relref "/docs/subnotes/03_DataProcessing/bigdata-platform-lambda-kappa-kafka" >}})
- [db-cap-pacelc]({{< relref "/docs/subnotes/03_DataProcessing/db-cap-pacelc" >}})
- [distributed-db-transparency]({{< relref "/docs/subnotes/03_DataProcessing/distributed-db-transparency" >}})
