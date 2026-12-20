---
title: "데이터 레이크·패브릭 통합 플랫폼"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "레이크하우스", "Iceberg", "데이터패브릭", "데이터메시"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/03_DataProcessing/data-lake-data-fabric", "/docs/subnotes/03_DataProcessing/bigdata-platform-lambda-kappa-kafka"]
---

# 데이터 레이크·패브릭 통합 플랫폼

> **출제 포인트**: DW·Data Lake·Lakehouse·Data Fabric·Data Mesh 패러다임을 비교하고, 오픈 테이블 포맷(Apache Iceberg·Delta Lake·Hudi) 및 Parquet/ORC 기반의 현대적 통합 데이터 플랫폼을 설계하라.

## 1. 답안 개요

**정의**: 현대적 데이터 플랫폼은 오브젝트 스토리지 위에 오픈 테이블 포맷(Iceberg·Delta·Hudi)으로 ACID·타임트래블을 결합한 **레이크하우스(Lakehouse)** 를 핵심 저장층으로 삼고, 메타데이터 자동화(**Data Fabric**)와 도메인 분산 오너십(**Data Mesh**)을 결합해 분석·AI·실시간 수요를 수용하는 아키텍처이다.

**핵심 논지**: DW의 경직성·고비용과 Data Lake의 '데이터 늪(Swamp)' 문제를 동시에 넘어서려면 `Parquet/ORC 컬럼너 포맷 + 오픈 테이블 포맷(Iceberg/Delta/Hudi) → 메달리온(Bronze/Silver/Gold) 계층화 → Data Fabric(능동 메타데이터) + Data Mesh(연합 거버넌스)`를 단계적으로 융합해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정형·비정형·AI 폭증, DW→Lake→Lakehouse→Fabric/Mesh 진화 | 0.4p |
| II. 5대 데이터 아키텍처 비교 | DW vs Lake vs Lakehouse vs Data Fabric vs Data Mesh 비교표 | 0.8p |
| III. 오픈 테이블·파일 포맷 설계 | Iceberg vs Delta Lake vs Hudi, Parquet vs ORC, 메달리온 계층 | 0.9p |
| IV. 쟁점·개선방안 | 데이터 늪, Small File 문제, 벤더 종속, 거버넌스·성능 최적화 및 KPI | 0.7p |
| V. 결론 | 개방형 저장소와 지능형 연결을 통합한 AI-Ready 플랫폼 제언 | 0.2p |

## 3. 핵심 도식

```text
[원천: RDBMS(CDC) · Kafka 스트리밍 · 로그 · 비정형(문서/이미지) · SaaS]
                                  │
                                  ▼
┌──────────────────────────────────────────────────────────────────────┐
│ [Lakehouse 통합 저장층 — Object Storage (S3/GCS/MinIO)]              │
│   Open Table Format: Apache Iceberg / Delta Lake / Apache Hudi       │
│   Columnar Format:   Apache Parquet / ORC  (ACID · Time Travel · 스키마진화)│
│   ┌────────────┐     ┌────────────┐     ┌─────────────────────────┐  │
│   │ Bronze     │────▶│ Silver     │────▶│ Gold (Mart/Feature/RAG) │  │
│   │ (Raw 원본) │     │ (정제·표준)│     │ (BI · ML · LLM 벡터)    │  │
│   └────────────┘     └────────────┘     └─────────────────────────┘  │
└─────────────────────────────────┬────────────────────────────────────┘
                                  ▼
┌──────────────────────────────┐     ┌─────────────────────────────────┐
│ [Data Fabric: 능동 메타데이터]│     │ [Data Mesh: 도메인 데이터 제품]  │
│ • 자동 카탈로그·리니지·지식그래프│  │ • 도메인 오너십·셀프서비스 인프라│
│ • 멀티클라우드 가상화/자동통합 │     │ • 연합 계산 거버넌스(정책 코드화) │
└──────────────────────────────┘     └─────────────────────────────────┘
```

## 4. 상세 전개

### 4.1 5대 데이터 플랫폼 아키텍처 비교

| 구분 | DW | Data Lake | Lakehouse | Data Fabric | Data Mesh |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **핵심 지향** | 정형 BI·고신뢰 SQL | 원본 저렴·대용량 적재 | **DW 신뢰 + Lake 확장** | **능동 메타데이터 자동 연결** | **조직·도메인 분산 소유** |
| **데이터·스키마** | 정형 · Schema-on-Write | 전유형 · Schema-on-Read | 전유형 · **ACID+진화** | 분산 소스 가상/물리 통합 | 도메인별 **Data Product** |
| **저장·관리** | 전용 스토리지(중앙) | 오브젝트/HDFS(중앙) | **오픈 테이블(Iceberg 등)** | 지식그래프·자동 오케스트레이션 | 연합 계산 거버넌스 |
| **주요 한계** | 고비용·비정형 한계 | **데이터 늪·ACID 부재** | 컴팩션·엔진 튜닝 필요 | 초기 메타/AI 구축 복잡 | 조직 문화·역량 성숙 필수 |

### 4.2 오픈 테이블 포맷 3종 및 컬럼너 파일 포맷 비교

| 구분 | Apache Iceberg | Delta Lake | Apache Hudi |
| :--- | :--- | :--- | :--- |
| **주도/생태계** | **벤더 중립(AWS·Snowflake·BigQuery·Trino 폭넓은 지원)** | Databricks 중심 (Open Source) | Uber 기원 (AWS·EMR·CDC 강점) |
| **핵심 강점** | **Hidden Partitioning**, 파티션 진화, 스냅샷 격리 | Spark/Unity Catalog 긴밀 통합, Liquid Clustering | **레코드 수준 Upsert/Delete(COW·MOR)**, CDC 실시간 최적화 |
| **적합 워크로드** | 멀티엔진 개방형 엔터프라이즈 Lakehouse | Databricks/Spark 중심 통합 분석·ML | 빈번한 스트리밍 Upsert·준실시간 변경 반영 |

- **Apache Parquet vs ORC**: 모두 컬럼 기반 저장(압축·Column Pruning·Predicate Pushdown 우수) — **Parquet**(범용·Spark/Iceberg/Trino/Arrow 친화적 사실상 표준) vs **ORC**(Hive/ACID·풍부한 통계 인덱스 강점).

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **Data Swamp(데이터 늪) 전락** | 카탈로그·품질 검증 없이 Raw 적재 | **메달리온(Bronze→Silver→Gold)** 승격 게이트, 자동 스키마·품질(Data Contract) |
| **Small File 문제로 쿼리 성능 급락** | 스트리밍 마이크로배치의 대량 소형 파일 생성 | 테이블 포맷 **주기적 Compaction · Z-Order/Clustering · 만료 스냅샷 정리(Vacuum)** |
| **클라우드·엔진 벤더 종속(Lock-in)** | 독점 내부 포맷·카탈로그만 사용 | **Parquet + Apache Iceberg(REST Catalog)** 개방형 표준 채택, 컴퓨팅-스토리지 분리 |
| **Data Mesh 도입 실패(무질서 분산)** | 중앙 셀프서비스 플랫폼·표준 없이 권한만 위임 | **연합 계산 거버넌스**(접근권한·품질·상호운용 코드화), 공통 플랫폼 팀 선행 구축 |
| **멀티리전 데이터 이동·이그레스 비용** | 원천 전량을 중앙 한 곳에 중복 복제 | **Data Fabric 가상화/메타데이터 연동**, 쿼리 푸시다운 및 FinOps 계층화(Hot/Cold) |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: `DW → Data Lake → Lakehouse → Data Fabric → Data Mesh` 5대 패러다임을 **기술 아키텍처(Lakehouse·Fabric) vs 조직·운영 모델(Mesh)** 축으로 명확히 구분해 혼동을 없앤다.
- **일반적 실무 패턴**: **Iceberg·Delta Lake·Hudi** 3종 비교(Hidden Partitioning, Liquid Clustering, COW/MOR)와 **Parquet/ORC 컬럼너 압축·Pushdown** 원리를 구체적으로 제시한다.
- **답안 제언**: AI(RAG·LLM) 시대에 맞춰 **정형·반정형·비정형 문서와 벡터 임베딩 계층**까지 하나의 메달리온 파이프라인과 능동 메타데이터(Data Fabric)로 통합 관리할 것을 제언한다.

## 7. 결론

데이터 레이크하우스·패브릭·메시는 상호 배타적 유행어가 아니라 서로 다른 문제를 해결하는 보완 계층이다. 오픈 테이블 포맷(Iceberg/Delta/Hudi)으로 개방형 신뢰 저장층을 구축하고, Data Fabric의 메타데이터 자동화와 Data Mesh의 도메인 책임 모델을 조직 성숙도에 맞게 결합할 때 진정한 AI-Ready 데이터 플랫폼이 완성된다.

## 연계 서브노트

- [데이터 레이크와 데이터 패브릭]({{< relref "/docs/subnotes/03_DataProcessing/data-lake-data-fabric" >}})
- [빅데이터 플랫폼 아키텍처: 람다·카파·하둡·카프카]({{< relref "/docs/subnotes/03_DataProcessing/bigdata-platform-lambda-kappa-kafka" >}})
