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
---

# NoSQL 유형, 모델링 패턴, 인메모리/그래프 DB 서브노트

> **두음 머리에 박기 🧠**
> - **도·키·컬·그** (NoSQL 4대 유형: **도**큐먼트 Document, **키**밸류 Key-Value, **컬**럼패밀리 Column-family, **그**래프 Graph)
> - **임·레·버** (NoSQL 모델링 3대 패턴: **임**베딩 Embedding, **레**퍼런싱 Referencing, **버**킷팅 Bucketing)
> - **베이·소·이** (BASE 특성: **베이**직 어베일러블 Basically Available, **소**프트-스테이트 Soft-state, **이**벤추얼 컨시스턴시 Eventually Consistent)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **NoSQL 유형 및 모델링, NewSQL, 인메모리 DB, Graph DB** |
| **정의** | NoSQL은 비관계형 데이터 모델과 분산 확장에 초점을 둔 DB군으로, 일관성·트랜잭션 수준은 제품별로 다르다. 도큐먼트·키밸류·컬럼패밀리·그래프 유형과 Query-Driven 모델링을 다룬다. |
| **키워드** | ACID vs BASE, Document/Key-Value/Column-family/Graph, Query-Driven 모델링, NewSQL(Spanner/CockroachDB), 인메모리 DB(Redis), Index-Free Adjacency |
| **개념도** | `[RDBMS: 관계모델·SQL·ACID]` ↔ `[NoSQL: 비관계모델·분산확장·제품별 일관성]` ↔ `[NewSQL: 관계모델·SQL·ACID·분산확장]`<br>&nbsp;&nbsp;&nbsp;&nbsp;`▼ (NoSQL 4대 유형)`<br>`[Document: MongoDB] [Key-Value: Redis] [Column-family: Cassandra] [Graph: Neo4j]`<br>&nbsp;&nbsp;&nbsp;&nbsp;`▼ (모델링: 쿼리 패턴 먼저 분석)`<br>`[요구사항] → [쿼리 패턴 분석] → [Embedding/Referencing/Bucketing] → [컬렉션 설계]` |
| **구성요소** | 1. **ACID·BASE 선택**: 상호배타적 DB 분류 아님 → 제품·설정별 일관성/가용성/트랜잭션 범위 확인<br>2. **NoSQL 4대유형(도·키·컬·그)**: Document(JSON/BSON)·Key-Value·Column-family·Graph<br>3. **모델링 3패턴(임·레·버)**: Embedding(읽기최적화)·Referencing(중복최소화)·Bucketing(대량 문서 묶음)<br>4. **NewSQL**: 관계모델·SQL·ACID + 분산합의·자동샤딩·수평확장(Spanner, CockroachDB, TiDB)<br>5. **인메모리 DB**: DRAM 중심 처리, 제품별 로그·스냅샷 영속화(Redis AOF/RDB 등)<br>6. **Graph DB**: Index-Free Adjacency 구현 시 이웃 직접접근 → 비용은 방문 노드·엣지 수와 차수에 비례 |
| **비교** | **RDBMS**<br>- 관계모델·SQL·스키마 제약 중심<br>- ACID 트랜잭션·조인에 강점, 수평확장 지원은 제품별 상이<br><br>**NoSQL**<br>- 비관계형 모델·액세스패턴 중심<br>- 스키마·수평확장·일관성·다중레코드 트랜잭션은 제품별 상이<br><br>**Embedding vs Referencing**<br>- Embedding: 단일읽기 최적화, 중복·문서크기 고려<br>- Referencing: 독립갱신 용이, 다중조회/조인 비용 고려 |
| **차별화** | **Polyglot Persistence 기반 실무 설계 전략**<br>1. **[일반적 실무 패턴] 워크로드별 적합 DB 선택**: MSA·클라우드 네이티브 환경 → 도메인특성별(정형 트랜잭션-RDBMS, 세션/캐시-Key-Value, 관계탐색-Graph, 시계열-Column-family) DB 개별선택하는 Polyglot Persistence 채택<br>2. **[일반적 실무 패턴] NoSQL 모델링 안티패턴 방지**: RDBMS식 정규화 중심 설계 → 애플리케이션 JOIN 폭증 위험 → 쿼리패턴 선분석 후 Embedding/Referencing/Bucketing 결정하는 Query-Driven 원칙 준수<br>3. **[일반적 실무 패턴] NewSQL 도입 기준 명확화**: 글로벌 멀티리전 Active-Active 등 ACID+수평확장 동시필수 시에만 NewSQL 도입, 단일리전은 RDBMS+Read Replica+샤딩으로 충분<br>4. **[일반적 실무 패턴] 인메모리 DB 영속성 트레이드오프**: Cache-Aside 패턴으로 캐시계층 배치, AOF/RDB 스냅샷 주기를 RPO 요건에 맞춰 튜닝 → 재시작 시 데이터유실 리스크 최소화 |
