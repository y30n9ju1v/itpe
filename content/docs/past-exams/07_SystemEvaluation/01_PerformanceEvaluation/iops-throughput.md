---
title: "IOPS와 Throughput (시스템 성능평가 지표)"
date: 2026-09-07T22:56:39+09:00
tags: ["pecs", "시스템평가", "성능평가", "IOPS", "Throughput", "스토리지성능", "벤치마크"]
draft: false
exam_pecs: ["140회"]
---

## 개요

IOPS(Input/Output Operations Per Second)와 Throughput(처리율)은 스토리지·시스템의 입출력 성능을 평가하는 핵심 지표다. IOPS는 초당 처리 가능한 I/O 연산 횟수를, Throughput은 초당 전송 가능한 데이터량(MB/s, GB/s)을 나타내며 두 지표는 워크로드 특성에 따라 상호 보완적으로 사용된다.

## 핵심 내용

### IOPS (Input/Output Operations Per Second)

- **정의**: 저장장치가 1초당 처리할 수 있는 읽기/쓰기 연산(I/O Operation) 횟수
- **영향 요소**: I/O 크기(Block Size), 큐 깊이(Queue Depth), 랜덤 vs 순차 접근, 저장매체 종류(HDD/SSD/NVMe)
- **적합 워크로드**: 다수의 소규모 랜덤 I/O가 발생하는 환경 — DB 트랜잭션 처리, 가상화 호스트

### Throughput (처리율/대역폭)

- **정의**: 초당 전송 가능한 데이터의 총량 (MB/s, GB/s)
- **영향 요소**: I/O 크기가 클수록 유리, 순차 접근 시 극대화
- **적합 워크로드**: 대용량 순차 데이터 처리 — 동영상 스트리밍, 백업, 빅데이터 배치 처리

### IOPS와 Throughput의 관계

```
Throughput = IOPS × I/O 크기(Block Size)
```

| 시나리오 | IOPS | Throughput | 설명 |
|----------|------|------------|------|
| 소규모 랜덤 I/O (4KB) | 높음 | 낮음 | DB OLTP, 다수 소량 요청 |
| 대규모 순차 I/O (1MB+) | 낮음 | 높음 | 백업, 영상 스트리밍 |

### 성능 평가 시 고려사항

| 항목 | 설명 |
|------|------|
| **큐 깊이(Queue Depth)** | 동시 처리 대기 I/O 수, 클수록 IOPS 향상 가능(단, 지연시간 트레이드오프) |
| **지연시간(Latency)** | 응답시간과 함께 측정해야 실질 성능 판단 가능 (IOPS만으로 불충분) |
| **읽기/쓰기 비율** | 워크로드의 R/W 비율에 따라 벤치마크 조건 설정 |
| **벤치마크 도구** | FIO, IOmeter 등으로 워크로드 시뮬레이션 측정 |

## 실무 적용 예시

데이터베이스 서버는 소규모 랜덤 트랜잭션이 많아 IOPS가 핵심 지표이므로 NVMe SSD로 IOPS를 극대화하고, 백업 서버는 대용량 순차 전송이 많아 Throughput 중심으로 HDD 어레이 구성을 최적화한다.

## 출제 포인트

- IOPS와 Throughput의 정의 및 산식(Throughput = IOPS × Block Size) 관계
- 랜덤 I/O(IOPS 중심) vs 순차 I/O(Throughput 중심) 워크로드 구분
- 큐 깊이·지연시간을 포함한 종합적 스토리지 성능평가 방법론

## 연관 개념

- [SSD (Solid State Drive)]({{< relref "/docs/past-exams/04_ComputerSystems/02_HardwareSystems/01_HW_Design_Operation/ssd-solid-state-drive" >}}) — IOPS 성능이 우수한 저장매체
- [벤치마크/PoC/파일럿]({{< relref "/docs/past-exams/02_SoftwareEngineering/03_Implementation_Testing/benchmark-poc-pilot" >}}) — 시스템 성능평가 방법론
- [E-Government 성과지표]({{< relref "/docs/past-exams/07_SystemEvaluation/01_PerformanceEvaluation/e-government-performance-metrics" >}}) — 공공 정보시스템 성능평가 체계

## 참고 기출

- 140회 1교시 10번 (PECS)
