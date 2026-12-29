---
title: "NoSQL 유형, 모델링 패턴, 인메모리/그래프 DB"
date: 2026-07-12T15:22:16+09:00
tags: ["데이터처리", "NoSQL", "NewSQL", "그래프DB", "인메모리DB", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: ["db/topic20-4", "db/topic20-1", "db/topic20-3", "db/topic20-5"]
source_status: "핵토 기반"
priority: "A"
verified_at: "2026-12-19"
weight: 1
---

# [A] NoSQL 유형, 모델링 패턴, 인메모리/그래프 DB 서브노트

> **두음 머리에 박기 🧠**
> - **도·키·컬·그 / 임·레·버** (NoSQL 4유형: **도**큐먼트·**키**밸류·**컬**럼패밀리·**그**래프 / 모델링: **임**베딩·**레**퍼런싱·**버**킷팅)
> - **베이·소·이** (BASE: **B**asically Available · **S**oft-state · **E**ventually Consistent)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **NoSQL 유형·모델링, NewSQL, 인메모리 DB, Graph DB** |
| **정의** | 비관계형 모델·분산 확장에 초점을 둔 NoSQL 4대 유형과 Query-Driven 모델링, ACID·수평확장을 결합한 NewSQL·인메모리·그래프 DB 체계이다. |
| **키워드** | 도·키·컬·그, Query-Driven(임·레·버), BASE, NewSQL(Spanner), Redis(AOF/RDB), Index-Free Adjacency |
| **개념도** | `[RDBMS: 관계·ACID]` ↔ `[NoSQL: 도·키·컬·그]` ↔ `[NewSQL: 관계·ACID·수평확장]`<br>`[모델링] 요구사항 → 쿼리 패턴 분석 → Embedding / Referencing / Bucketing` |
| **구성요소** | 1. **NoSQL 4유형**: Document(MongoDB)·Key-Value(Redis)·Column-family(Cassandra)·Graph(Neo4j)<br>2. **모델링 3패턴**: Embedding(단일읽기)·Referencing(중복최소)·Bucketing(대량묶음)<br>3. **NewSQL**: 관계모델·SQL·ACID + 분산합의·자동샤딩(Spanner·CockroachDB·TiDB)<br>4. **인메모리·Graph**: DRAM 처리+AOF/RDB 영속화(Redis) / Index-Free Adjacency 이웃 직접탐색(Neo4j) |
| **비교** | **RDBMS vs NoSQL**<br>- RDBMS: 스키마·ACID·조인 강점 / NoSQL: 액세스 패턴·유연 스키마·수평확장(일관성 제품별 상이)<br><br>**Embedding vs Referencing**<br>- Embedding: 단일 읽기 고속(중복 유의) / Referencing: 독립 갱신 유리(다중 조회 비용) |
| **차별화** | 1. **[실무 패턴] Polyglot Persistence**: 도메인별 최적 DB 조합(RDBMS·Redis·Graph) 및 Query-Driven 모델링 준수<br>2. **[설계 기준] NewSQL·영속성**: 글로벌 ACID 필수 시만 NewSQL 도입, Redis는 Cache-Aside+RPO 맞춤 AOF/RDB 튜닝 |
