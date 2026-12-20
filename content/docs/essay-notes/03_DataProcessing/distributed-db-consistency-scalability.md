---
title: "분산 DB 일관성·확장성 설계"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "분산DB", "CAP", "PACELC", "Raft"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/03_DataProcessing/db-cap-pacelc", "/docs/subnotes/03_DataProcessing/db-partitioning-sharding"]
---

# 분산 DB 일관성·확장성 설계

> **출제 포인트**: CAP·PACELC 이론에 따른 일관성-가용성-지연 트레이드오프를 설명하고, **Quorum(`R+W>N`) 기반 다중 복제 읽기/쓰기**와 **Raft/Paxos 합의(Consensus) 알고리즘**을 명확히 구분한 뒤 샤딩·분산 확장 전략을 설계하라.

## 1. 답안 개요

**정의**: 분산 DB 아키텍처는 대용량 트래픽과 데이터를 다수 노드에 복제·분할(파티셔닝·샤딩) 저장해 수평 확장성과 고가용성을 확보하며, CAP·PACELC 원칙 아래 Quorum 또는 합의(Consensus) 알고리즘으로 일관성을 조율하는 체계이다.

**핵심 논지**: 많은 답안이 Quorum과 합의를 동일시하는 오류를 범하지만 **Quorum(`R+W>N`)은 복제본 교집합 기반 가용성·최신성 조정 메커니즘**이고, **Raft/Paxos는 분산 로그의 단일 전역 순서·리더 선출을 확정하는 합의 프로토콜**이므로 양자를 구분하고 워크로드에 맞는 샤딩 전략(Consistent Hashing 등)을 설계해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 단일 DB 스케일업 한계, 분산 복제·샤딩 필요성 및 핵심 난제 | 0.4p |
| II. CAP · PACELC 이론과 적용 | CAP(CP vs AP), PACELC(PC/EC vs PA/EL), 대표 DBMS 매핑 | 0.8p |
| III. Quorum vs Raft/Paxos · 샤딩 전략 | **`R+W>N` vs 합의 알고리즘 명확 구분**, 파티셔닝/샤딩·Consistent Hashing | 0.9p |
| IV. 쟁점·개선방안 | Split-Brain, Hot Shard, 리밸런싱 비용, 크로스 샤드 조인 및 KPI | 0.7p |
| V. 결론 | 무조건적 강한 일관성 대신 도메인별 조정 가능 일관성 제언 | 0.2p |

## 3. 핵심 도식

```text
┌─────────────────── [분산 데이터 일관성 2대 메커니즘 구분] ───────────────────┐
│                                                                              │
│ 1. Quorum (리더리스/다중 복제: R + W > N)   2. Consensus (리더 기반 합의: Raft)│
│    Client ──(W=2)──▶ [N1] [N2] [N3]            Client ──▶ [Leader]           │
│    Client ──(R=2)──▶ [N1] [N2] [N3]                        │ AppendEntries   │
│    (교집합 ≥ 1노드 최신버전 보장,              [Follower]◄─┴─►[Follower]     │
│     전역 순서·원자성 자체는 미보장)            (Term·과반 ACK 후 Commit,      │
│                                                 단일 로그 순서·선형성 보장)  │
└──────────────────────────────────┬───────────────────────────────────────────┘
                                   ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│ [수평 확장: 샤딩 & 리밸런싱]  (Consistent Hashing · 가상 노드 vNode)          │
│   Range Sharding(범위 조회↑/Hotspot↑) · Hash Sharding(균등 분산/범위 조회↓)  │
└──────────────────────────────────────────────────────────────────────────────┘
```

## 4. 상세 전개

### 4.1 CAP vs PACELC 분류 및 대표 DB 매핑

- **CAP 정리**: 네트워크 분할(**P**) 발생 시 강한 일관성(**C**)과 가용성(**A**) 중 하나를 선택해야 함 (`CP` vs `AP`).
- **PACELC 확장**: 분할(**P**) 시 **A**와 **C** 중 선택, **그렇지 않을 때(E, 정상)** 도 지연(**L**)과 일관성(**C**) 중 선택!

| PACELC 유형 | 특성 (분할 시 / 정상 시) | 대표 분산 DB 예시 | 적합 업무 |
| :--- | :--- | :--- | :--- |
| **PC/EC** | 일관성 최우선 (장애·정상 모두) | Google Spanner, CockroachDB, HBase, etcd | 금융 원장·결제·메타데이터 |
| **PA/EL** | 가용성·저지연 최우선 | DynamoDB(기본), Cassandra, Riak | 장바구니·세션·IoT 로그·피드 |
| **PA/EC** | 분할 시 가용성, 정상 시 일관성 | MongoDB(기본 설정 조합) | 일반 웹/카탈로그 |

### 4.2 Quorum(`R+W>N`) vs Raft/Paxos 합의 알고리즘 명확 비교

| 구분 | Quorum (Dynamo 스타일 정족수) | Consensus 합의 (Raft / Paxos) |
| :--- | :--- | :--- |
| **핵심 목적** | 다중 복제본에서 **읽기·쓰기 교집합으로 최신 값 조회 확률 보장** | 모든 정상 노드가 **동일한 상태·연산 순서(단일 로그)** 에 영구 합의 |
| **핵심 원리** | 복제수 $N$, 쓰기 응답 $W$, 읽기 응답 $R$ 일 때 **$R + W > N$** (및 $W > N/2$) | 리더 선출(Term)·과반(`⌊N/2⌋+1`) **로그 복제·Commit 확정** |
| **선형 일관성** | **단독으로는 불충분** (동시 쓰기 충돌·시계 오차·Read Repair/Sloppy Quorum 시 깨짐) | **강한 선형 일관성(Linearizability)** 보장 *(분산 락·원장 핵심)* |
| **성능·가용성** | $W, R$ 튜닝 유연(저지연 최적화 가능) | 리더 경유·과반 RTT 대기로 쓰기 지연↑ |
| **대표 사례** | Cassandra, DynamoDB, Riak | etcd(K8s), CockroachDB, TiDB, ZooKeeper |

### 4.3 파티셔닝(수직/수평) 및 샤딩 전략

| 샤딩 방식 | 특징 | 장점 | 단점 |
| :--- | :--- | :--- | :--- |
| **Range Sharding** | 키 구간(날짜·ID 범위) 분할 | 범위 검색(`BETWEEN`) 유리 | **최신 구간 Hot Shard(쓰기 편중)** |
| **Hash Sharding** | `hash(key) % K` 분산 | 쓰기·저장 균등 분산 | 범위 조회 산란, **노드 증설 시 대규모 재배치** |
| **Consistent Hashing** | 원형 해시 링 + 가상 노드(vNode) | 노드 증감 시 **데이터 이동 최소화**($O(1/K)$) | 키 분포 균일화에 vNode 설계 필수 |
| **Directory-based** | 룩업 테이블로 샤드 매핑 | 유연한 이동·테넌트 격리 | 룩업 서비스가 **SPOF·추가 홉** |

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **Split-Brain(다중 리더 동시 쓰기)** | 네트워크 단절로 양측이 스스로 리더 오판 | **홀수 노드(3·5대) 합의(Raft)**, Fencing Token·임대(Lease) 기반 구 리더 차단 |
| **특정 샤드 집중(Hot Shard)** | 인기 키·순차 시간 키의 단일 노드 편중 | **복합 샤드 키·Salting**, Consistent Hashing + vNode·읽기 캐시 오프로딩 |
| **크로스 샤드 조인·분산 트랜잭션 지연** | 다른 물리 노드에 놓인 데이터 결합 | **데이터 지역성(Co-location)** 샤드 키 설계, 필요 시 NewSQL(Spanner)·Saga 비동기화 |
| **Quorum과 합의를 혼동한 정합성 사고** | `R+W>N`만으로 중복차감/유일성 보장 착각 | 유일성·금전 원장은 **Raft/Paxos 기반 NewSQL** 또는 조건부 쓰기(LWT/CAS) 적용 |
| **물리 시계 오차(Clock Skew)로 쓰기 순서 역전** | NTP 오차로 LWW(Last-Write-Wins) 유실 | **Logical Clock(Lamport/Vector Clock)**·HLC(Hybrid Logical Clock)·TrueTime 채택 |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: **CAP** 에서 끝내지 않고 정상 상태 지연(**L**)까지 다루는 **PACELC(PC/EC·PA/EL)** 로 Spanner·Cassandra·CockroachDB를 정확히 분류한다.
- **일반적 실무 패턴**: **Quorum(`R+W>N`)과 합의 알고리즘(Raft/Paxos)** 을 엄격히 분리해 "교집합 읽기 ≠ 전역 순서 합의"라는 분산시스템의 핵심 이론적 경계를 짚는다.
- **답안 제언**: 분산 DB 설계 시 **모든 데이터에 PC/EC를 강제하지 말고**, 결제/원장(Raft·NewSQL), 피드/로그(AP·Quorum), 메타데이터(etcd)로 **일관성 계층을 혼합 설계** 할 것을 제언한다.

## 7. 결론

분산 DB 설계의 본질은 물리적 거리와 장애 확률이라는 현실 속에서 일관성·가용성·지연의 균형점을 데이터 특성에 맞게 고르는 일이다. PACELC 기반 분류, Quorum과 Raft/Paxos 합의의 정확한 구분, Consistent Hashing 기반 샤딩과 크로스 샤드 최소화 설계를 결합해 고가용·고확장 데이터 기반을 구축해야 한다.

## 연계 서브노트

- [분산 데이터베이스의 CAP 및 PACELC 이론]({{< relref "/docs/subnotes/03_DataProcessing/db-cap-pacelc" >}})
- [DB 파티셔닝 및 샤딩]({{< relref "/docs/subnotes/03_DataProcessing/db-partitioning-sharding" >}})
