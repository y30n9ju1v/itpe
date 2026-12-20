---
title: "DW·OLAP·차원 모델링"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "DW", "OLAP", "차원모델링", "SCD"]
draft: false
priority: "C"
source_subnotes: ["/docs/subnotes/03_DataProcessing/dw-ldw-dimensional-modeling", "/docs/subnotes/03_DataProcessing/olap-oltp-comparison", "/docs/subnotes/03_DataProcessing/data-lake-data-fabric"]
---

# DW·OLAP·차원 모델링

> **출제 포인트**: OLTP와 OLAP의 워크로드 분리 원칙, Inmon vs Kimball DW 구축 방법론, Star·Snowflake·Galaxy 스키마, MOLAP·ROLAP·HOLAP, OLAP 다차원 연산 및 SCD(1·2·3·6) 이력관리 전략을 설명하라.

## 1. 답안 개요

**정의**: DW(데이터 웨어하우스)는 의사결정 지원을 위해 주제지향·통합·시계열·비휘발 특성을 지닌 분석 전용 저장소이며, OLAP는 이를 차원 모델(Fact·Dimension) 기반으로 다차원 집계·탐색하는 분석 처리 체계이다.

**핵심 논지**: 정규화된 운영 OLTP DB에 집계 질의를 혼합하면 트랜잭션과 분석 모두 마비되므로 `OLTP/OLAP 물리 분리 → Inmon/Kimball 목적별 선택 → Star/Snowflake/Galaxy 차원 설계 → SCD(1·2·3·6) 이력 보존 → MOLAP/ROLAP/HOLAP 및 현대 레이크하우스 확장`의 분석 아키텍처를 수립해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | DW 4대 특성(주제·통합·시계열·비휘발), OLTP vs OLAP 비교 | 0.4p |
| II. Inmon vs Kimball · 다차원 스키마 | Top-down vs Bottom-up, Star vs Snowflake vs Galaxy 스키마 | 0.8p |
| III. OLAP 아키텍처·연산·SCD 이력 | MOLAP/ROLAP/HOLAP, Roll-up·Drill-down·Slice·Dice·Pivot, SCD 1/2/3/6 | 0.9p |
| IV. 쟁점·개선·레이크하우스 융합 | ETL 지연, 데이터 마트 난립, HTAP·클라우드 DW(Iceberg) 진화 | 0.7p |
| V. 결론 | 정합성 있는 시맨틱 레이어와 개방형 분석 생태계 결합 제언 | 0.2p |

## 3. 핵심 도식

```text
[OLTP 운영 DB] ──(ETL/ELT · CDC)──▶ [DW / LDW 분석 계층]
                                      │
          ┌───────────────────────────┴───────────────────────────┐
          ▼                                                       ▼
   [Star Schema (비정규)]                              [Snowflake Schema (정규)]
        [시간 Dim]                                   [제품 Dim]──▶[카테고리 Dim]
            │                                             │
[고객 Dim]──┼──[매출 Fact]──[매장 Dim]               [매출 Fact]
            │    (측정값/FK)
        [제품 Dim]

[OLAP 5대 다차원 연산]
  Roll-up(요약↑) · Drill-down(상세↓) · Slice(1차원 고정) · Dice(다차원 부분큐브) · Pivot(축 회전)
```

## 4. 상세 전개

### 4.1 Inmon vs Kimball 및 Star · Snowflake · Galaxy 비교

| 구분 | Inmon (Top-down / CIF) | Kimball (Bottom-up / Dimensional) |
| :--- | :--- | :--- |
| **구축 순서** | 전사 **3NF 통합 DW** → 부서별 마트 | **비즈니스 프로세스별 마트(Bus Matrix)** → 통합 |
| **모델링 구조** | 정규화 중심(중복 최소화) | **차원 모델(Star Schema)** 중심 |
| **장점 / 단점** | 전사 일관성·단일 진실(SSOT) / **초기 시간·비용↑** | **빠른 가치 실현·질의 단순** / 마트 간 불일치 주의 |

| 스키마 유형 | 구조 특징 | 장점 / 단점 |
| :--- | :--- | :--- |
| **Star Schema** | 중앙 **Fact** + 비정규 **Dimension** 1단 연결 | **조인 최소·최고 성능·BI 직관성** / 차원 데이터 중복 |
| **Snowflake Schema** | Dimension을 3NF로 **계층 정규화** | 저장 공간 절약·차원 갱신 용이 / **조인 증가·성능↓** |
| **Galaxy (Fact Constellation)** | **복수 Fact 테이블**이 공통 Conformed Dimension 공유 | 다중 업무(매출+재고+배송) 통합 분석 / 설계 복잡도↑ |

### 4.2 OLAP 3유형 및 SCD (Slowly Changing Dimension) 이력 전략

| OLAP 유형 | 저장 구조 | 장점 / 한계 |
| :--- | :--- | :--- |
| **MOLAP** | 사전 집계 **다차원 큐브** 저장 | **초고속 응답** / 저장폭발·실시간 갱신 한계 |
| **ROLAP** | **관계형 DB** 기반 동적 SQL 집계 | **대용량 확장·최신성** / 복잡한 다중 조인 지연 |
| **HOLAP** | 상세=관계형(R) + 요약=큐브(M) | 확장성과 응답속도의 절충 / 운영 이중 관리 |

- **SCD (천천히 변하는 차원) 4대 전략**:
  - **Type 1 (덮어쓰기)**: 이력 미보관(오타 수정 등).
  - **Type 2 (행 추가)**: **`START_DT / END_DT / IS_CURRENT`** 부여 — **완전한 과거 시점 이력 분석 표준**.
  - **Type 3 (컬럼 추가)**: 직전 값(`prev_region`) 1~2개만 보존(변경 횟수 제한).
  - **Type 6 (1+2+3 하이브리드)**: Type 2 행 추가 + 현재값 컬럼 + Type 1 갱신 병합(과거·현재 기준 동시 비교).

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **독립 데이터 마트 난립('지표 불일치')** | 부서별 각자 SQL 정의로 매출액이 상이 | **Conformed Dimension(공통 차원)** · **Semantic Layer(Metrics Layer)** 중앙화 |
| **야간 배치 ETL 지연으로 실시간 분석 불가** | 대량 일괄 적재 중심 아키텍처 | **CDC + ELT(dbt)** · 실시간 OLAP 엔진(ClickHouse/Druid)·HTAP 보조 적용 |
| **SCD Type 2 행 폭증 및 조인 성능 저하** | 잦은 속성 변경으로 차원 테이블 비대화 | 변경 빈도 높은 속성은 **Mini-Dimension 분리**, 파티셔닝·클러스터링 키 최적화 |
| **비정형·AI 데이터 수용 불가** | 정형 SQL 행/열 중심 기존 DW 한계 | **LDW(논리적 DW) / Lakehouse(Iceberg)** 로 DW·레이크 통합 |
| **운영 DB 집계 쿼리로 서비스 장애 전파** | OLTP-OLAP 물리 미분리 | **읽기 복제본·CDC 격리**, 쿼리 리소스 거버너(타임아웃·동시성 제한) |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: **Inmon(Top-down 3NF) vs Kimball(Bottom-up Star)**, **Star·Snowflake·Galaxy**, **MOLAP·ROLAP·HOLAP**, **OLAP 5대 연산** 및 **SCD Type 1·2·3·6** 을 정확한 실무 용어로 모두 커버한다.
- **일반적 실무 패턴**: DW 설계 핵심이 테이블 수가 아니라 **Grain(입도) 정의와 Conformed Dimension(공통 차원)** 에 있음을 명시해 KPI 불일치 원인을 짚는다.
- **답안 제언**: 전통적 전용 DW에서 **Lakehouse(Parquet/Iceberg) + 시맨틱 레이어(BI/Text2SQL 공통)** 로 진화해 사람(BI)과 AI 에이전트가 동일한 지표를 조회하도록 제언한다.

## 7. 결론

DW와 OLAP 차원 모델링은 클라우드·레이크하우스 시대에도 여전히 신뢰성 있는 비즈니스 지표와 다차원 분석의 근간이다. OLTP와의 철저한 분리, Inmon/Kimball의 절충, Star/Galaxy 스키마와 SCD Type 2 이력 관리, 그리고 공통 시맨틱 레이어를 정립해야 일관된 데이터 기반 의사결정이 가능하다.

## 연계 서브노트

- [LDW와 DW 다차원 모델링: Star/Snowflake Schema]({{< relref "/docs/subnotes/03_DataProcessing/dw-ldw-dimensional-modeling" >}})
- [OLAP vs OLTP: 비교와 분리운영]({{< relref "/docs/subnotes/03_DataProcessing/olap-oltp-comparison" >}})
- [데이터 레이크와 데이터 패브릭]({{< relref "/docs/subnotes/03_DataProcessing/data-lake-data-fabric" >}})
