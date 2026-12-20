---
title: "빅데이터 스트리밍·Lambda·Kappa"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "스트리밍", "Lambda", "Kappa", "Kafka"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/03_DataProcessing/bigdata-platform-lambda-kappa-kafka", "/docs/subnotes/03_DataProcessing/data-lake-data-fabric", "/docs/subnotes/03_DataProcessing/elk-stack-observability"]
---

# 빅데이터 스트리밍·Lambda·Kappa

> **출제 포인트**: 실시간 이벤트 처리에서 Lambda vs Kappa 아키텍처를 비교하고, 시간 의미론(Event vs Processing Time)·윈도우 3유형·전달 보장(Exactly-Once)·Apache Kafka/Flink/Spark 기반 통합 스트리밍 플랫폼을 설계하라.

## 1. 답안 개요

**정의**: 빅데이터 스트리밍 아키텍처는 대용량 연속 이벤트를 분산 로그 브로커(Kafka)로 수집·보관하고, 배치와 실시간 처리를 결합(Lambda)하거나 단일 스트림 재처리(Kappa)로 저지연 분석과 장기 정합성을 달성하는 플랫폼 구조이다.

**핵심 논지**: 배치와 스트림 코드를 이중 유지하는 운영 부채(Lambda)와 지연·순서 역전·중복 이벤트 문제를 해소하려면 `Event Time + Watermark 기반 윈도우 처리 → 멱등/트랜잭션 Exactly-Once 보장 → Kappa(또는 통합 엔진 Flink/Spark)와 Lakehouse 테이블 연동`으로 단일 로직·다중 소비 체계를 구현해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 배치 한계와 실시간 의사결정 수요, 스트리밍 처리 핵심 과제 | 0.4p |
| II. Lambda vs Kappa 및 Kafka/엔진 | Lambda vs Kappa 비교표, Kafka 토픽·파티션, Flink vs Spark Streaming | 0.8p |
| III. 시간·윈도우·전달 보장 설계 | Event vs Processing Time, Tumbling/Sliding/Session, At-most/At-least/Exactly-once | 0.9p |
| IV. 쟁점·개선방안 | 늦은 데이터, 백프레셔, Hot Partition, 스키마 진화·운영 관측성(ELK) | 0.7p |
| V. 결론 | 단일 코드·재처리 가능한 실시간+배치 융합 스트리밍 플랫폼 제언 | 0.2p |

## 3. 핵심 도식

```text
[Lambda 아키텍처]                     [Kappa 아키텍처 (단일 스트림)]
        ┌─▶ [Batch Layer] ─┐
[수집]──┤   (정확성·전체)   ├─▶[Serving]  [수집]──▶ [Kafka 장기보관/Replay]
        └─▶ [Speed Layer] ─┘                          │  offset 재처리
            (저지연·근사)     (코드 이중화)            ▼
                                          [Stream Layer: Flink / Spark]
                                          (Event Time · Watermark · 상태저장)
                                                      │
                                      ┌───────────────┴───────────────┐
                                      ▼                               ▼
                              [실시간 서빙/경보]            [Lakehouse/ELK 저장]
                             (Redis/OLAP/대시보드)          (Iceberg/OpenSearch)
```

## 4. 상세 전개

### 4.1 Lambda vs Kappa 및 Flink vs Spark Streaming 비교

| 구분 | Lambda 아키텍처 | Kappa 아키텍처 |
| :--- | :--- | :--- |
| **파이프라인 구조** | Batch Layer + Speed Layer + Serving Layer | **단일 Stream Layer** + 장기 로그 저장소(Kafka) |
| **재처리 방법** | 배치 레이어에서 원본 전체 재계산 | **Kafka Offset을 과거로 되돌려(Replay) 재실행** |
| **코드 유지보수** | **이중 구현**(배치/스트림 불일치 위험) | **단일 코드베이스** (운영 단순) |
| **적합 환경** | 복잡한 배치 SQL·역사 데이터 다중 조인 필수 | 로그/IoT/클릭스트림·동일 로직 실시간·재처리 |

| 구분 | Apache Flink | Spark Structured Streaming |
| :--- | :--- | :--- |
| **처리 모델** | **True Event-at-a-Time 스트리밍** | Micro-batch (Continuous 모드 일부 지원) |
| **지연 시간** | **밀리초(ms) 초저지연** | 수백 ms ~ 초 단위 |
| **강점** | 정교한 상태관리(RocksDB)·Watermark·CEP | 기존 Spark 배치·DataFrame·ML 생태계 통합 |

### 4.2 시간 개념 · 윈도우 3유형 · 전달 보장

- **시간 의미론**: **Event Time**(실제 이벤트 발생 시각 — 네트워크 지연·순서 역전에 강건, 권장) vs **Processing Time**(엔진 처리 시각 — 지연 최소이나 결과 비결정적) vs **Ingestion Time**(브로커 도착 시각). **Watermark**로 지연 허용 한계(Out-of-Orderness)를 선언.
- **윈도우 3유형**:
  - **Tumbling (고정/텀블링)**: 겹침 없는 고정 크기 구간(예: 5분 단위 집계).
  - **Sliding (슬라이딩/호핑)**: 크기 $W$, 이동 간격 $S$ ($S < W$) 중첩 구간(예: 최근 10분 이동평균을 1분마다).
  - **Session (세션)**: 일정 비활동 간격(Inactivity Gap) 기준으로 동적 분할(사용자 행동 분석).
- **전달 보장(Delivery Semantics)**: **At-most-once**(유실 허용, 중복 없음) / **At-least-once**(유실 없음, 중복 가능 — 보편적) / **Exactly-once**(유실·중복 모두 없음 — **Kafka 멱등 프로듀서 + 2PC/트랜잭션 + Flink Chandy-Lamport 체크포인트** 또는 멱등 싱크).

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **늦은 도착(Late Data)·순서 역전** | 모바일 오프라인 재전송·네트워크 지터 | **Event Time + Watermark + Allowed Lateness**, 초과분은 **Side Output** 별도 보정 |
| **소비 지연·메모리 폭주(Backpressure)** | 하류 싱크/DB 처리 속도 < 유입 속도 | Kafka 파티션 수평 확장, Flink **신용 기반 흐름제어**, 비동기 I/O·배치 싱크 |
| **특정 파티션 편중(Hot Partition)** | 특정 키(인기 상품·공통 테넌트) 집중 해싱 | 복합 키·**Salting** 분산, 2단계 로컬/글로벌 사전 집계 |
| **스키마 변경으로 소비자 연쇄 장애** | JSON 필드 삭제·타입 변경 | **Schema Registry(Avro/Protobuf)** 호환성(Backward/Forward) CI 강제 |
| **Kappa 재처리 시 장기 보관 비용 폭증** | Kafka 로컬 디스크에 수년 치 로그 유지 | **Kafka Tiered Storage**(오브젝트 스토리지 오프로드) + Lakehouse(Iceberg) 연계 |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: 스트리밍 설계 3대 기둥인 **Event Time vs Processing Time**, **3대 윈도우(Tumbling·Sliding·Session)**, **전달 보장 3수준(Exactly-Once 구현 메커니즘 포함)** 을 누락 없이 정리한다.
- **일반적 실무 패턴**: Lambda의 이중 코드 부채와 Kappa의 장기 재처리 비용을 절충하는 최신 패턴인 **Kafka Tiered Storage + 단일 엔진(Flink) + Lakehouse(Iceberg/Delta)** 융합 구조를 제시한다.
- **답안 제언**: 단순 '전달 보장' 선언에 그치지 않고 **End-to-End 멱등성**(키 기반 Upsert, 오프셋과 결과 원자 저장)과 **ELK/OpenSearch 기반 Consumer Lag·Watermark 지연 관측** 을 핵심 운영 KPI로 제언한다.

## 7. 결론

빅데이터 스트리밍 플랫폼의 성패는 빠른 수집 도구가 아니라 늦은 이벤트·장애·재처리 상황에서도 일관된 결과를 보장하는 시간·상태·전달 보장 설계에 달려 있다. Lambda의 정합성과 Kappa의 단순성을 업무 특성에 맞게 취사선택하고, Event Time·Watermark·Exactly-Once 및 Schema Registry 기반 거버넌스를 내장해야 한다.

## 연계 서브노트

- [빅데이터 플랫폼 아키텍처: 람다·카파·하둡·카프카]({{< relref "/docs/subnotes/03_DataProcessing/bigdata-platform-lambda-kappa-kafka" >}})
- [데이터 레이크와 데이터 패브릭]({{< relref "/docs/subnotes/03_DataProcessing/data-lake-data-fabric" >}})
- [ELK 스택 (Elasticsearch, Logstash, Kibana)]({{< relref "/docs/subnotes/03_DataProcessing/elk-stack-observability" >}})
