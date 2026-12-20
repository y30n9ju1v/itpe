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

## 1. 답안 개요

**정의**: DB 성능 최적화는 SQL 실행계획(옵티마이저) 분석, 워크로드 맞춤형 인덱스 설계, 물리적 I/O·메모리·대기 이벤트(Wait Event) 튜닝을 통해 최소의 블록 I/O와 CPU 자원으로 목표 응답시간·처리량을 확보하는 엔지니어링 체계이다.

**핵심 논지**: 무작정 인덱스를 추가하면 쓰기 증폭과 옵티마이저 오판이 악화되므로 `통계정보 기반 CBO 실행계획 검증 → 데이터 분포·패턴별 인덱스 선정(B+Tree·GIN·Bitmap·LSM) → 조인 기법(NL·Sort-Merge·Hash) 및 부분범위처리 최적화 → Wait Event·실행통계 기반 상시 진단`의 과학적 튜닝 절차를 따라야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | DB 병목이 전체 응답시간에 미치는 영향, 계층형 튜닝 순서(설계→SQL→엔진→HW) | 0.4p |
| II. 옵티마이저 및 3대 조인 비교 | RBO vs CBO, NL vs Sort-Merge vs Hash Join 비교표, 통계정보 중요성 | 0.8p |
| III. 인덱스 구조·Clustering Factor·부분범위 | Clustered/Non-Clustered, Bitmap·GIN/GiST·LSM-Tree, 부분범위처리 | 0.9p |
| IV. 쟁점·개선·Wait Event 튜닝 | 바인드 변수 피킹, 데이터 스큐, 쓰기 증폭, 실행통계 진단 및 KPI | 0.7p |
| V. 결론 | 감(感)이 아닌 실행통계·블록 I/O 근거 중심 성능 거버넌스 제언 | 0.2p |

## 3. 핵심 도식

```text
[SQL 질의] ──▶ [파싱/검증] ──▶ [CBO 옵티마이저 (통계정보·히스토그램·카디널리티)]
                                        │
                    ┌───────────────────┴───────────────────┐
                    ▼                                       ▼
          [인덱스/액세스 경로]                        [조인 알고리즘]
  • B+Tree (범위/OLTP · Clustering Factor)      • Nested Loop (소량·OLTP·부분범위)
  • Bitmap (저카디널리티 · OLAP Bit연산)        • Sort-Merge (정렬됨·비등가 조인)
  • GIN / GiST (전문·JSONB·공간·배열)            • Hash Join (대량 등가 조인·배치)
  • LSM-Tree (쓰기 집약 · MemTable→SSTable)
                    │                                       │
                    └───────────────────┬───────────────────┘
                                        ▼
        [실행통계 / Wait Event 진단]: Logical Reads · Buffer Hit · I/O·Lock Wait
```

## 4. 상세 전개

### 4.1 RBO vs CBO 및 3대 조인 알고리즘 비교

| 구분 | Nested Loop Join | Sort-Merge Join | Hash Join |
| :--- | :--- | :--- | :--- |
| **핵심 원리** | 선행(Outer) 결과마다 후행(Inner) 인덱스 탐색 | 양쪽을 조인 키로 정렬 후 병합 | 작은 쪽으로 Build Hash Table 후 Probe |
| **적합 워크로드** | **소량 데이터 · OLTP · 부분범위처리** | **대량 · 이미 정렬됨 · 비등가(`>`, `<`)** | **대량 · 등가(`=`) 조인 · 배치/OLAP** |
| **선결 조건/병목** | 후행 조인 키 **인덱스 필수** (랜덤 I/O) | 정렬 부하(`Temp/Work Mem` 스필) | 메모리 초과 시 **Grace Hash 디스크 스필** |

- **RBO vs CBO**: **RBO(규칙 기반)** 는 정해진 우선순위 규칙만 따라 데이터 분포를 무시(레거시) / **CBO(비용 기반)** 는 테이블·컬럼·인덱스 **통계정보와 히스토그램** 으로 예상 카디널리티와 I/O·CPU 비용을 산정해 최저 비용 실행계획 선택.

### 4.2 핵심 인덱스 구조 및 튜닝 지표

| 인덱스 구조 | 특징·내부 원리 | 최적 활용 사례 |
| :--- | :--- | :--- |
| **B+Tree (Clustered vs Non-Clustered)** | Clustered는 리프=실제 행(테이블당 1개), Non-Clustered는 리프=포인터/PK(Lookup 발생) | OLTP 등가·범위(`BETWEEN`, `LIKE 'abc%'`) |
| **Bitmap Index** | 값별 비트맵 배열(AND/OR 고속) | **저카디널리티**·읽기 전용 DW/OLAP *(OLTP 갱신 락 최악)* |
| **GIN / GiST** | 역색인(GIN) · 일반화 검색 트리(GiST) | **JSONB·배열·전문검색(FTS)·공간(GIS)** |
| **LSM-Tree** | 순차 쓰기(WAL+MemTable) → SSTable 병합(Compaction) | **쓰기 집약** NoSQL·시계열(RocksDB/Cassandra) *(읽기 증폭→Bloom Filter)* |

- **Clustering Factor (클러스터링 팩터)**: 인덱스 키 순서와 실제 테이블 데이터 블록 물리 정렬 순서의 유사도. 낮을수록(테이블 블록 수에 근접) **범위 스캔 시 랜덤 I/O 급감**, 높을수록 풀스캔보다 느려질 수 있음.
- **부분범위처리 (Partial Range Processing)**: 정렬·집계로 전체를 멈추지 않고 선두 `N`건만 빠르게 반환(`LIMIT / ROWNUM` + 인덱스 정렬 순서 활용) → 대용량 페이징 OLTP 핵심.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **CBO 실행계획 급변·오판** | 오래된 통계정보, 컬럼 값 편중(Skew), 상관관계 | 주기적 **`ANALYZE`·히스토그램·확장 통계** 수집, 바인드 피킹(Bind Peeking) 감시 |
| **인덱스 과다로 쓰기 성능 저하** | 조회 SQL마다 개별 단일 인덱스 추가 | **복합 인덱스 선두 컬럼·Covering Index** 재설계, 미사용/중복 인덱스 정기 정리 |
| **인덱스 가공·묵시적 형변환으로 미사용** | `WHERE YEAR(dt)=2026`, 문자열-숫자 비교 | 좌변 가공 금지(`dt >= ... AND dt < ...`), 데이터 타입 엄격 일치 |
| **고빈도 페이징 시 `OFFSET` 대량 스캔** | 앞부분 행을 모두 읽고 버림 | **Keyset(Cursor) 페이징**(`WHERE id > :last_id LIMIT 20`) 전환 |
| **SQL 튜닝 외 대기 병목 미식별** | 실행계획만 보고 CPU/I/O/Lock 대기 무시 | DBMS 범용 **Wait Event·실행통계** 분석(예: `EXPLAIN ANALYZE`, AWR/ASH·`pg_stat_statements`) |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: 특정 벤더 명령에만 매몰되지 않고 범용 DBMS 관점의 **Wait Event · 실행통계(Logical/Physical Reads, Buffer Hit Ratio)** 및 **CBO·3대 조인·Clustering Factor·부분범위처리** 를 체계적으로 제시한다.
- **일반적 실무 패턴**: 전통적 RDBMS **B+Tree** 와 함께 분석/검색/쓰기 집약 환경을 아우르는 **Bitmap · GIN/GiST · LSM-Tree(Bloom Filter·Compaction)** 까지 4종 인덱스를 비교해 현대적 폴리글랏 역량을 드러낸다.
- **답안 제언**: "SQL 튜닝 → 인덱스 → DB 파라미터 → HW 증설" 순서를 지키고, 배포 전 **CI SQL 실행계획·Logical Reads 임계치 회귀 검사** 로 성능 저하를 Shift-Left 차단할 것을 제언한다.

## 7. 결론

DB 성능 튜닝은 고가 장비 증설이나 임시방편 힌트 남발이 아니라 옵티마이저가 올바른 실행계획을 세우도록 데이터 모델·통계·인덱스를 정교하게 설계하는 일이다. CBO 원리와 조인·인덱스 구조, Clustering Factor, 부분범위처리 및 Wait Event 기반 실측 진단을 결합해 지속 가능한 고성능 데이터 계층을 유지해야 한다.

## 연계 서브노트

- [데이터베이스 튜닝]({{< relref "/docs/subnotes/03_DataProcessing/db-performance-tuning" >}})
- [DB 인덱스: 클러스터드 vs 논클러스터드]({{< relref "/docs/subnotes/03_DataProcessing/db-index-structures" >}})
- [관계대수, SQL JOIN, 옵티마이저]({{< relref "/docs/subnotes/03_DataProcessing/sql-join-optimizer" >}})
- [LSM-Tree (로그 구조 병합 트리)]({{< relref "/docs/subnotes/03_DataProcessing/lsm-tree" >}})
