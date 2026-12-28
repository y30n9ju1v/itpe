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

## 1. 개요 및 3페이지 목차

- **정의**: 오브젝트 스토리지 위 오픈 테이블 포맷(Iceberg·Delta·Hudi)의 **레이크하우스**를 저장층으로 삼고, 메타데이터 자동화(**Data Fabric**)와 도메인 오너십(**Data Mesh**)을 결합한 통합 플랫폼.
- **핵심 논지**: DW 고비용과 Data Lake '데이터 늪'을 넘어서려면 `Parquet/ORC + 오픈 테이블 포맷 → 메달리온(Bronze/Silver/Gold) → Fabric(능동 메타)+Mesh(연합 거버넌스)`를 융합해야 함.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정형·비정형·AI 폭증, DW→Lakehouse→Fabric/Mesh 진화 | 0.4p |
| II. 5대 아키텍처 비교 | DW·Lake·Lakehouse·Data Fabric·Data Mesh 비교 | 0.8p |
| III. 오픈 테이블·포맷 | Iceberg·Delta·Hudi, Parquet vs ORC, 메달리온 | 0.9p |
| IV. 쟁점·개선방안 | Data Swamp, Small File, 벤더 종속, Mesh 무질서 | 0.7p |
| V. 결론 | 개방형 저장소·지능형 연결 기반 AI-Ready 플랫폼 제언 | 0.2p |

## 2. 핵심 도식

```text
[원천: CDC·Kafka·비정형] ─▶ [Lakehouse: Iceberg/Delta/Hudi + Parquet/ORC (ACID·Time Travel)]
   Bronze(Raw) ─▶ Silver(정제) ─▶ Gold(BI·ML·RAG)
   ├─▶ [Data Fabric]: 능동 메타·지식그래프·자동 통합
   └─▶ [Data Mesh]: 도메인 Data Product·연합 계산 거버넌스
```

## 3. 핵심 전개

### 3.1 5대 아키텍처 비교

| 구분 | DW | Data Lake | Lakehouse | Data Fabric | Data Mesh |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **지향** | 정형 BI | 원본 대용량 | **DW+Lake 결합** | **능동 메타 연결** | **도메인 소유** |
| **관리** | Schema-on-Write | Schema-on-Read | **ACID+진화** | 지식그래프·가상통합 | **Data Product** |
| **한계** | 고비용·비정형 | **데이터 늪** | 컴팩션·튜닝 | 초기 구축 복잡 | 조직 성숙 필수 |

### 3.2 오픈 테이블 포맷 및 컬럼너 파일 포맷

| 구분 | Apache Iceberg | Delta Lake | Apache Hudi |
| :--- | :--- | :--- | :--- |
| **강점** | **벤더 중립·Hidden Partitioning** | Spark·Liquid Clustering | **레코드 Upsert(COW·MOR)** |
| **적합** | 멀티엔진 개방형 Lakehouse | Databricks/Spark ML | 스트리밍 CDC·Upsert |

- **Parquet vs ORC**: 컬럼 압축·Pruning·Pushdown 우수 — **Parquet**(Spark/Iceberg 범용) vs **ORC**(Hive/ACID 통계).

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **Data Swamp·Small File** | 무검증 적재 / 소형 파일 폭증 | **메달리온 게이트·Data Contract** + **Compaction·Z-Order·Vacuum** |
| **벤더 종속·이그레스 비용** | 독점 포맷 / 전량 중앙 복제 | **Parquet+Iceberg(REST Catalog)** + Fabric 가상화·쿼리 푸시다운 |
| **Data Mesh 무질서 분산** | 공통 인프라·표준 없이 위임 | **연합 계산 거버넌스**(정책 코드화) + 중앙 셀프서비스 팀 선행 |

## 5. 차별화 및 결론

- **차별화**: ① **기술 아키텍처(Lakehouse·Fabric) vs 조직 모델(Mesh)** 구분 ② **Iceberg·Delta·Hudi**(Hidden Partitioning·Liquid Clustering·COW/MOR) 및 Parquet/ORC 비교 ③ 비정형·벡터 임베딩까지 메달리온+능동 메타데이터 통합 제언.
- **결론**: 오픈 테이블 포맷으로 개방형 저장층을 세우고 메타데이터 자동화와 도메인 책임을 성숙도에 맞게 결합할 때 AI-Ready 데이터 플랫폼이 완성된다.

## 연계 서브노트

- [데이터 레이크와 데이터 패브릭]({{< relref "/docs/subnotes/03_DataProcessing/data-lake-data-fabric" >}})
- [빅데이터 플랫폼 아키텍처: 람다·카파·하둡·카프카]({{< relref "/docs/subnotes/03_DataProcessing/bigdata-platform-lambda-kappa-kafka" >}})
