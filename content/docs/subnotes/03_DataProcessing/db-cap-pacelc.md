---
title: "분산 데이터베이스의 CAP 및 PACELC 이론"
date: 2026-07-11T11:26:36+09:00
tags: ["자료처리", "데이터베이스", "분산DB", "CAP정리", "PACELC", "일관성", "가용성", "Quorum", "서브노트"]
draft: false
past_exam_refs: ["PEIM 139회 (distributed-db-transparency)"]
core_topic_refs: ["db/topic20-2", "db/topic21-1"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 분산 데이터베이스의 CAP 및 PACELC 이론 서브노트

> **두음 머리에 박기 🧠**
> - **일·가·분 / PA·EL vs PC·EC** (CAP: **일**관성·**가**용성·**분**할허용 / PACELC: 분할(P) 시 A vs C, 평상시(E) 시 L vs C)
> - **R + W > N** (Quorum 강한 일관성: 읽기 노드 **R** + 쓰기 노드 **W** > 전체 복제본 **N**)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **분산 DB의 CAP 정리(Brewer) 및 PACELC 정리(Abadi)** |
| **정의** | CAP 정리는 네트워크 분할(P) 시 일관성(C)과 가용성(A) 중 하나를 택해야 한다는 이론이며, PACELC 정리는 평상시(E) 지연시간(L)과 일관성(C)의 트레이드오프까지 확장 명시한다. |
| **키워드** | 일·가·분, PA/EL vs PC/EC, 결과적 일관성(Eventual), Quorum(R+W>N), 2PC/Saga, Raft |
| **개념도** | `[분산 DB] ─┬─ 분할(P) 시: A(가용성) vs C(일관성)`<br>`          └─ 평상시(E): L(지연시간) vs C(일관성)`<br>`대표 조합: PA/EL(Cassandra·DynamoDB) | PC/EC(Spanner·RDBMS 2PC)` |
| **구성요소** | 1. **일관성(C)**: 모든 노드가 동일 시점에 최신 데이터 상태 조회 보장<br>2. **가용성(A)**: 일부 노드 장애 시에도 정상 노드가 오류 없이 응답 반환<br>3. **분할 허용(P)**: 노드 간 네트워크 단절·지연 상황에서도 시스템 지속 동작<br>4. **지연시간(L)**: 정상 상태에서 복제 동기화 수행 시 발생하는 응답 지연 |
| **비교** | **CAP 정리 (Brewer)**<br>- 네트워크 분할 장애(P) 상황만 분석 → 평상시 성능·동기화 트레이드오프 미설명<br><br>**PACELC 정리 (Abadi)**<br>- 장애(P)+평상시(E) 전 구간 포괄 → 분산DB 제품 특성(PA/EL vs PC/EC) 명확 분류 |
| **차별화** | 1. **[실무 패턴] Quorum 정족수 제어**: 복제본 $N$에서 $R+W>N$으로 강한 일관성 확보, 쓰기 지연 최소화 시 $W=1, R=N$ 조정<br>2. **[답안 제언] 분산 트랜잭션·합의 보완**: 2PC 블로킹 한계 → MSA는 비동기 **Saga 패턴**, 메타데이터 정합성은 **Raft/Paxos** 분산 합의로 보완 |
