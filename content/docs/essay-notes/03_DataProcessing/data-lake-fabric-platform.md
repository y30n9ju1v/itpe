---
title: "데이터 레이크·패브릭 통합 플랫폼"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "데이터레이크", "데이터패브릭", "레이크하우스", "데이터플랫폼"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/03_DataProcessing/data-lake-data-fabric", "/docs/subnotes/03_DataProcessing/bigdata-platform-lambda-kappa-kafka"]
---

# 데이터 레이크·패브릭 통합 플랫폼

> **출제 포인트**: 저장소 중심 데이터 레이크와 연결·자동화 중심 데이터 패브릭의 역할을 구분하고 통합 구조를 제시한다.

## 1. 답안 개요

**정의**: 데이터 레이크는 원천 형식 데이터를 대규모 저장하는 기반이고, 데이터 패브릭은 분산 데이터의 메타데이터·계보·정책·접근을 지능적으로 연결하는 통합 아키텍처이다.

## 2. 목표 아키텍처

```text
Sources(DB/IoT/SaaS) → Batch/CDC/Event → Lakehouse Zones
                                           Raw-Curated-Serving
                                                   ↓
        [Fabric Control Plane: Catalog·Lineage·Quality·Policy·Semantic]
                                                   ↓
                          BI / AI·ML / API / Data Product
```

## 3. 권장 목차

| 구간 | 전개 내용 |
| :--- | :--- |
| 배경 | 사일로·데이터 늪·중복 파이프라인 |
| 구성 | 수집·저장·처리·메타·거버넌스·서비스 |
| 비교 | DW vs Lake vs Lakehouse vs Fabric |
| 설계 | 배치/스트림, 개방형 포맷, 데이터 제품 |
| 운영 | DataOps, 품질 SLA, 비용·보안 |

## 4. 핵심 설계

- Raw/Curated/Serving Zone과 불변 원천 보존
- 스키마 진화·ACID 테이블·개방형 포맷으로 Lakehouse 구현
- CDC·Event Streaming으로 실시간성 요구 수용
- Active Metadata로 계보·품질·사용패턴 기반 자동화
- 정책 기반 접근통제·마스킹·목적 제한
- 도메인별 Data Product와 중앙 플랫폼의 연합 운영

## 5. 실패요인과 개선

| 실패 | 개선 |
| :--- | :--- |
| 무분별 적재로 Data Swamp | 등록·Owner·품질·보존정책 없는 적재 차단 |
| 도구 중심 구축 | 사용자 여정과 데이터 제품 SLA 중심 설계 |
| 파이프라인 중복 | 공통 수집·변환 컴포넌트와 메타 재사용 |
| 비용 폭증 | 저장계층화·워크로드 격리·FinOps |
| 중앙 병목 | 표준은 중앙, 데이터 책임은 도메인에 배분 |

## 6. 결론

레이크는 저장 기반, 패브릭은 연결·자동화 계층이다. 개방형 데이터 기반 위에 능동 메타데이터와 도메인 책임을 결합해야 데이터가 발견 가능하고 신뢰 가능한 제품으로 전환된다.

## 연계 서브노트

- [데이터 레이크·패브릭]({{< relref "/docs/subnotes/03_DataProcessing/data-lake-data-fabric" >}})
- [빅데이터 플랫폼]({{< relref "/docs/subnotes/03_DataProcessing/bigdata-platform-lambda-kappa-kafka" >}})
