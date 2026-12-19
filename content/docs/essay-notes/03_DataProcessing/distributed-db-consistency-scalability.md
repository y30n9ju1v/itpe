---
title: "분산 DB 일관성·확장성 설계"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "분산DB", "CAP", "PACELC", "샤딩", "복제"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/03_DataProcessing/db-cap-pacelc", "/docs/subnotes/03_DataProcessing/db-partitioning-sharding"]
---

# 분산 DB 일관성·확장성 설계

> **출제 포인트**: CAP을 평상시 선택으로 오해하지 말고, 분할 시 C/A와 정상 시 Latency/Consistency를 업무별로 설계한다.

## 1. 답안 개요

**정의**: 분산 DB 설계는 데이터를 여러 노드에 분할·복제하면서 일관성, 가용성, 지연, 확장성, 장애복구 간 트레이드오프를 업무 요구에 맞게 결정하는 활동이다.

## 2. 핵심 도식

```text
              [업무 요구: 정합성·지연·가용성]
                           ↓
 [Partition] --Shard Key--> [Nodes] --Replication--> [Copies]
       │                       │                       │
 Rebalance/Hotspot       Consensus/Quorum       Failover/Read
                           ↓
      CAP(분할 시 C↔A) + PACELC(평상시 L↔C)
```

## 3. 권장 목차

1. 분산 DB 필요성과 난제
2. CAP·PACELC·일관성 모델
3. 파티셔닝·샤딩·복제·합의 구조
4. 업무 유형별 설계안
5. 장애·재샤딩·운영 개선

## 4. 설계 의사결정

| 항목 | 선택지 | 고려사항 |
| :--- | :--- | :--- |
| 샤드 키 | Range·Hash·Directory | 균등분산·범위조회·재배치 |
| 복제 | Leader-Follower·Multi-Leader·Leaderless | 쓰기충돌·지연·가용성 |
| 읽기 | Strong·Bounded·Eventual | 업무 정합성·사용자 체감 |
| 합의 | Raft/Paxos 계열·Quorum | 장애허용·쓰기지연 |
| 트랜잭션 | 2PC·Saga·Outbox | 원자성·결합도·보상 가능성 |

## 5. 업무별 적용

- 금융 원장: 강한 일관성·직렬화·감사로그 우선
- 상품 카탈로그: 읽기확장·최종 일관성 허용
- 재고/예약: 조건부 쓰기·멱등성·보상 트랜잭션
- 글로벌 서비스: 지역성·데이터 주권·지연을 포함한 복제전략

## 6. 운영 위험과 개선

Hot Shard는 키 재설계·Salting으로, Replication Lag은 읽기정책으로, 재샤딩 위험은 온라인 마이그레이션과 이중쓰기 검증으로 통제한다. 정합성 수준과 장애 시 동작을 SLA에 명시하고 Chaos Test로 검증한다.

## 7. 결론

분산 DB에는 절대적으로 우수한 조합이 없다. 데이터 항목별 불변조건과 허용 지연을 먼저 정의하고, CAP/PACELC를 설계 언어로 사용해 의도된 실패 동작까지 결정해야 한다.

## 연계 서브노트

- [CAP·PACELC]({{< relref "/docs/subnotes/03_DataProcessing/db-cap-pacelc" >}})
- [파티셔닝·샤딩]({{< relref "/docs/subnotes/03_DataProcessing/db-partitioning-sharding" >}})
