---
title: "LSM-Tree (Log-Structured Merge-Tree)"
date: 2026-09-07T23:11:35+09:00
tags: ["자료처리", "DBMS및분산", "LSM-Tree", "NoSQL", "쓰기최적화", "컴팩션", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (lsm-tree)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "C"
verified_at: "2026-12-13"
weight: 3
---

# [C] LSM-Tree 서브노트

> **두음 머리에 박기 🧠**
> - **M·W·S·C** (LSM-Tree 4대 구성요소: **M**emTable, **W**AL, **S**STable, **C**ompaction)
> - **쓰·순·컴** (LSM-Tree 핵심 동작: **쓰**기는 메모리버퍼링, **순**차쓰기로 변환, **컴**팩션으로 병합정리)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **LSM-Tree (Log-Structured Merge-Tree)** |
| **정의** | 쓰기 요청을 메모리 버퍼에 누적한 뒤 정렬된 디스크 파일로 일괄 병합해 랜덤 쓰기를 순차 쓰기로 전환하는 자료구조이다. 쓰기 처리량을 극대화해 Cassandra·RocksDB·LevelDB·HBase 등 NoSQL의 핵심 엔진으로 쓰인다. |
| **키워드** | MemTable, WAL, SSTable, 컴팩션(Compaction), 순차쓰기, 읽기증폭(Read Amplification), 블룸필터 연동 |
| **개념도** | `[쓰기] WAL기록(순차) → MemTable삽입(O(log n)) → 가득참 시 SSTable로 Flush`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[읽기] MemTable조회 → 최신SSTable부터 순차조회 (Bloom Filter로 탐색스킵)`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[컴팩션] Size-Tiered/Leveled 방식 SSTable 병합 → 중복·삭제데이터 제거` |
| **구성요소** | 1. **MemTable**: 메모리 내 정렬구조(Skip List/RB-Tree) 임시버퍼<br>2. **WAL(Write-Ahead Log)**: MemTable반영 전 디스크 순차기록 → 장애복구 지원<br>3. **SSTable**: MemTable 임계치 도달 시 디스크에 정렬된 불변파일로 Flush<br>4. **컴팩션**: 다수 SSTable 주기병합 → 중복/삭제데이터 정리, 읽기증폭 최소화<br>5. **블룸필터 보완**: SSTable별 존재여부 사전판별 → 읽기 시 불필요탐색 스킵 |
| **비교** | **B-Tree**<br>- 랜덤쓰기(제자리 갱신) → 쓰기성능 낮음<br>- 단일탐색 → 읽기 빠름, 읽기중심(RDBMS)에 적합<br><br>**LSM-Tree**<br>- 순차쓰기(추가 후 병합) → 쓰기성능 매우높음<br>- 다수 SSTable탐색 필요(블룸필터로 보완), 쓰기집약(로그·시계열·NoSQL)에 적합 |
| **차별화** | **LSM-Tree 기반 시스템 설계 전략**<br>1. **[특정 제품 구현] 쓰기집약 워크로드 전환**: 대량 로그·시계열 수집 → Cassandra/RocksDB로 순차쓰기 전환, B-Tree 대비 수배 처리량 확보<br>2. **[일반적 실무 패턴] 읽기성능 보완**: 블룸필터로 미존재 SSTable 탐색 원천차단 → 읽기증폭 완화<br>3. **[일반적 실무 패턴] 컴팩션 전략 선택**: Size-Tiered(쓰기多)/Leveled(읽기多) 워크로드별 선택 → 공간증폭·읽기증폭 트레이드오프 관리<br>4. **[일반적 실무 패턴] WAL 적용 권장**: MemTable 휘발성 보완 → 장애 시 WAL재생으로 데이터유실 방지 |
