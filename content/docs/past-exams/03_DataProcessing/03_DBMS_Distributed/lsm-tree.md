---
title: "LSM-Tree (Log-Structured Merge-Tree)"
date: 2026-09-07T22:56:39+09:00
tags: ["pecs", "자료처리", "DBMS분산파일처리", "LSM-Tree", "NoSQL", "쓰기최적화", "컴팩션"]
draft: false
exam_pecs: ["140회"]
---

## 개요

LSM-Tree(Log-Structured Merge-Tree)는 쓰기 연산을 메모리 버퍼에 순차적으로 누적한 뒤 일괄적으로 디스크에 정렬된 형태로 병합(Merge)하는 자료구조로, 랜덤 쓰기를 순차 쓰기로 변환해 쓰기 처리량을 극대화한다. Cassandra, RocksDB, LevelDB, HBase 등 대부분의 NoSQL·최신 스토리지 엔진의 핵심 구조다.

## 핵심 내용

### 구조와 동작 원리

| 구성요소 | 역할 |
|---------|------|
| **MemTable** | 메모리 내 정렬된 자료구조(Skip List, Red-Black Tree)에 쓰기 데이터를 임시 버퍼링 |
| **WAL (Write-Ahead Log)** | MemTable 반영 전 디스크에 순차 기록하여 장애 시 복구 보장 |
| **SSTable (Sorted String Table)** | MemTable이 가득 차면 디스크에 정렬된 불변(Immutable) 파일로 플러시(Flush) |
| **컴팩션(Compaction)** | 여러 SSTable을 주기적으로 병합·정리하여 중복/삭제 데이터 제거, 읽기 성능 유지 |

### 쓰기·읽기 흐름

1. **쓰기**: WAL 기록 → MemTable에 삽입 (O(log n), 순차 I/O) → 가득 차면 SSTable로 flush
2. **읽기**: MemTable 조회 → 최신 SSTable부터 순차 조회 (Bloom Filter로 불필요한 SSTable 탐색 스킵)
3. **컴팩션**: Size-Tiered 또는 Leveled 방식으로 SSTable을 병합해 읽기 증폭(Read Amplification) 최소화

### B-Tree와의 비교

| 구분 | B-Tree | LSM-Tree |
|------|--------|----------|
| **쓰기 방식** | 랜덤 쓰기(제자리 갱신) | 순차 쓰기(추가 후 병합) |
| **쓰기 성능** | 상대적으로 낮음 | 매우 높음 |
| **읽기 성능** | 빠름(단일 탐색) | 여러 SSTable 탐색 필요(Bloom Filter로 보완) |
| **적합 워크로드** | 읽기 중심(RDBMS) | 쓰기 집약적(로그, 시계열, NoSQL) |

## 실무 적용 예시

Cassandra·RocksDB 기반 시계열/로그 저장 시스템은 초당 대량의 쓰기 요청을 LSM-Tree 구조로 순차 디스크 쓰기로 변환하여 쓰기 처리량을 B-Tree 대비 수배 이상 향상시킨다.

## 출제 포인트

- LSM-Tree의 MemTable-WAL-SSTable-컴팩션 구조와 데이터 흐름
- B-Tree 대비 쓰기 성능 우위의 원리(랜덤→순차 쓰기 변환)
- Bloom Filter를 활용한 읽기 성능 보완 방법

## 연관 개념

- [블룸 필터]({{< relref "/docs/past-exams/03_DataProcessing/01_DataStructures/bloom-filter" >}}) — LSM-Tree 읽기 성능을 보완하는 확률적 자료구조
- [B-Tree 인덱스]({{< relref "/docs/past-exams/03_DataProcessing/03_DBMS_Distributed/db-index-clustered-nonclustered" >}}) — 전통적 RDBMS 인덱스 구조와의 비교 대상
- [SSD]({{< relref "/docs/past-exams/04_ComputerSystems/02_HardwareSystems/01_HW_Design_Operation/ssd-solid-state-drive" >}}) — LSM-Tree의 순차 쓰기 최적화가 유리한 저장매체

## 참고 기출

- 140회 2교시 2번 (PECS)
