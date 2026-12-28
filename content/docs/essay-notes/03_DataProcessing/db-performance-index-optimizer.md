---
title: "DB 성능·인덱스·옵티마이저"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "DB튜닝", "인덱스", "옵티마이저", "LSM-Tree"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/03_DataProcessing/db-performance-tuning", "/docs/subnotes/03_DataProcessing/db-index-structures", "/docs/subnotes/03_DataProcessing/sql-join-optimizer", "/docs/subnotes/03_DataProcessing/lsm-tree"]
---

# DB 성능·인덱스·옵티마이저

> **출제 포인트**: 비용 기반 옵티마이저(CBO)의 동작 원리와 3대 조인 기법, B+Tree·Bitmap·GIN/GiST·LSM-Tree 등 인덱스 구조, Clustering Factor·부분범위처리 및 Wait Event 기반 DB 성능 튜닝 체계를 설명하라.

## 1. 개요 및 3페이지 목차

- **정의**: CBO 실행계획·인덱스 설계·Wait Event 튜닝으로 최소 블록 I/O에서 목표 성능을 확보하는 DB 최적화 체계.
- **핵심 논지**: `통계 기반 CBO 검증 → 인덱스 4종 선정 → 3대 조인·부분범위처리 → Wait Event 실측` 절차를 준수해야 함.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | DB 병목, 튜닝 순서(설계→SQL→엔진→HW) | 0.4p |
| II. 옵티마이저·조인 | RBO vs CBO, NL·SM·Hash Join | 0.8p |
| III. 인덱스·CF | B+Tree·Bitmap·GIN/GiST·LSM, CF·부분범위 | 0.9p |
| IV. 쟁점·Wait Event | 통계 오판, 가공·OFFSET, Wait Event | 0.7p |
| V. 결론 | 실행통계·I/O 근거 성능 거버넌스 | 0.2p |

## 2. 핵심 도식

```text
[SQL] ─▶ [CBO(통계·히스토그램)] ─┬─▶ [인덱스] B+Tree(CF) · Bitmap · GIN/GiST · LSM
                                 └─▶ [조인]   NL(OLTP) · Sort-Merge(비등가) · Hash(OLAP)
                                        ▼
               [Wait Event]: Logical Reads · Buffer Hit · I/O·Lock Wait
```

## 3. 핵심 전개

### 3.1 CBO 및 3대 조인 비교

| 구분 | Nested Loop | Sort-Merge | Hash Join |
| :--- | :--- | :--- | :--- |
| **원리/적합** | 건별 인덱스 탐색 / **소량·OLTP·부분범위** | 정렬 후 병합 / **대량·비등가** | Build 해시+Probe / **대량 등가(`=`)** |
| **병목** | 후행 **인덱스 필수**(랜덤 I/O) | 정렬 `Temp` 스필 | **Grace Hash** 디스크 스필 |

- **RBO vs CBO**: RBO(고정 규칙) vs **CBO**(통계·히스토그램 기반 카디널리티·I/O·CPU 비용 산정).

### 3.2 인덱스 구조 및 튜닝 지표

| 인덱스 | 내부 원리 | 최적 활용 |
| :--- | :--- | :--- |
| **B+Tree** | Clustered(리프=행, 1개) / Non-Clustered(포인터) | OLTP 등가·범위 |
| **Bitmap** | 값별 비트맵(AND/OR) | **저카디널리티** DW *(OLTP 락 불리)* |
| **GIN/GiST** | 역색인(GIN)·일반화 트리(GiST) | **JSONB·배열·FTS·GIS** |
| **LSM-Tree** | WAL+MemTable→SSTable Compaction | **쓰기 집약** *(Bloom Filter)* |

- **Clustering Factor(CF)**: 인덱스 순과 테이블 블록 물리 정렬 유사도(낮을수록 랜덤 I/O 급감) / **부분범위처리**: 인덱스 순 선두 `N`건 즉시 반환(`LIMIT/ROWNUM`).

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **CBO 오판·바인드 피킹** | 노후 통계, 데이터 스큐 | **`ANALYZE`·히스토그램·확장 통계** 갱신·플랜 감시 |
| **인덱스 과다·가공·OFFSET** | 단일 인덱스 남발, 좌변 가공 | **복합/Covering Index**, 가공 금지, **Keyset 페이징** |
| **대기(Wait) 병목 누락** | 실행계획만 보고 대기 무시 | **`EXPLAIN ANALYZE`·Wait Event**(AWR/`pg_stat_statements`) |

## 5. 차별화 및 결론

- **차별화**: ① 범용 **Wait Event·Logical Reads**와 CBO·3대 조인·CF·부분범위 통합 ② **B+Tree·Bitmap·GIN/GiST·LSM-Tree** 4종 비교 ③ "SQL→인덱스→파라미터→HW" 순서 및 **CI 실행계획 회귀 게이트** 제언.
- **결론**: DB 튜닝은 옵티마이저가 최적 계획을 수립하도록 모델·통계·인덱스를 정교화하고 Wait Event 실측 근거로 지속 관리하는 체계다.

## 연계 서브노트

- [데이터베이스 튜닝]({{< relref "/docs/subnotes/03_DataProcessing/db-performance-tuning" >}})
- [DB 인덱스: 클러스터드 vs 논클러스터드]({{< relref "/docs/subnotes/03_DataProcessing/db-index-structures" >}})
- [관계대수, SQL JOIN, 옵티마이저]({{< relref "/docs/subnotes/03_DataProcessing/sql-join-optimizer" >}})
- [LSM-Tree (로그 구조 병합 트리)]({{< relref "/docs/subnotes/03_DataProcessing/lsm-tree" >}})
