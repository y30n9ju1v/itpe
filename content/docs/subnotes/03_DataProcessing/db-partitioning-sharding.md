---
title: "DB 파티셔닝 및 샤딩"
date: 2026-07-11T11:16:54+09:00
tags: ["자료처리", "데이터베이스", "파티셔닝", "샤딩", "샤드키", "복제", "서브노트"]
draft: false
past_exam_refs: ["PEIM 138회 (db-partitioning)"]
core_topic_refs: ["db/topic18-1", "db/topic18-2"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] DB 파티셔닝 및 샤딩 서브노트

> **두음 머리에 박기 🧠**
> - **범·해·리·컴** (수평 파티셔닝 분할 기준 4종: **범**위 Range, **해**시 Hash, **리**스트 List, **컴**포지트 Composite)
> - **파·샤·복** (대용량 DB 성능 및 가용성 확장 3대 축: **파**티셔닝, **샤**딩, **복**제 Replication)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **데이터베이스 파티셔닝 (Partitioning) 및 물리적 분산 샤딩 (Sharding)** |
| **정의** | 단일 DBMS 내부에서 대용량 테이블을 논리적으로 분할해 관리·조회 효율을 높이는 기술이 파티셔닝이다. 샤딩은 수평 확장(Scale-out)을 위해 데이터를 여러 독립 물리 노드에 분산 저장하는 기술이다. |
| **키워드** | 수직/수평 파티셔닝, 범·해·리·컴, 샤드 키(Shard Key), 핫스팟(Hotspot), Cross-Shard Join, 분산 트랜잭션 |
| **개념도** | `[대용량 테이블] → [파티셔닝: 단일 DB 내 논리 분할(Range/Hash/List/Composite)]`<br>`               → [샤딩: 앱/라우터(Shard Key) → 독립 물리 노드(Shard 1, 2, ...)]` |
| **구성요소** | 1. **수평/수직 파티셔닝**: 행(Row) 단위 분할(수평) vs 열(Column) 단위 분할(수직·정규화 유사)<br>2. **수평 분할 기준(범·해·리·컴)**: Range(날짜·구간)·Hash(모듈러 균등)·List(코드목록)·Composite(복합)<br>3. **샤딩·샤드 키**: 수평 확장(Scale-out)용 다중 노드 분산, 핫스팟 방지를 위해 고카디널리티 키 선정<br>4. **파티션 프루닝(Pruning)**: WHERE 조건의 파티션 키로 불필요 파티션 스캔 배제 |
| **비교** | **파티셔닝 (Partitioning)**<br>- 단일 DBMS 인스턴스 내 분할, SQL 수정 불필요, 로컬 ACID 트랜잭션 보장<br><br>**샤딩 (Sharding)**<br>- 다중 독립 물리 노드 분산, 샤드 라우터 필요, Cross-Shard Join·분산 트랜잭션(2PC) 부하 큼 |
| **차별화** | 1. **[실무 패턴] Consistent Hashing·가상노드**: 특정 샤드 핫스팟 방지 및 노드 증감 시 데이터 재분배(Rebalancing) 최소화<br>2. **[실무 패턴] Cross-Shard Join 회피**: 공통 마스터·코드 데이터는 전 샤드에 읽기전용 복제본 유지, 파티션 키 조건 강제로 Partition Pruning 확보 |
