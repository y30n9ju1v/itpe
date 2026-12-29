---
title: "IOPS와 Throughput (시스템 성능평가 지표)"
date: 2026-09-07T23:12:17+09:00
tags: ["시스템평가", "성능평가", "IOPS", "Throughput", "스토리지성능", "벤치마크", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (iops-throughput)", "PECS 140회 (ai-inference-benchmark)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "B"
verified_at: "2026-12-13"
weight: 2
---

# [B] IOPS와 Throughput 서브노트

> **두음 머리에 박기 🧠**
> - **블·큐·랜·매** (IOPS/Throughput 영향요소: **블**록크기 Block Size, **큐**깊이 Queue Depth, **랜**덤vs순차 접근, **매**체종류 HDD/SSD/NVMe)
> - **큐·지·읽·벤** (성능평가 고려사항: **큐**깊이, **지**연시간, **읽**기/쓰기 비율, **벤**치마크도구 FIO/IOmeter)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **IOPS(Input/Output Operations Per Second)와 Throughput(처리율)** |
| **정의** | IOPS는 초당 입출력 연산 횟수를, Throughput은 초당 전송 데이터량(MB/s·GB/s)을 뜻하는 스토리지·시스템 성능 평가의 핵심 지표이다. 랜덤·순차 등 워크로드 특성에 따라 상호보완적으로 활용한다. |
| **키워드** | Block Size, Queue Depth, Random/Sequential I/O, FIO, IOmeter |
| **개념도** | **[ IOPS-Throughput 관계 ]**<br>`Throughput = IOPS × Block Size`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▲`<br>`[ 소규모 랜덤I/O(4KB) ] : IOPS↑ Throughput↓ (DB OLTP)`<br>`[ 대규모 순차I/O(1MB+) ] : IOPS↓ Throughput↑ (백업·스트리밍)` |
| **구성요소** | 1. **IOPS**: 초당 R/W연산횟수 → DB트랜잭션·가상화호스트 적합<br>2. **Throughput**: 초당 전송데이터량(MB/s,GB/s) → 스트리밍·백업·빅데이터배치 적합<br>3. **관계식**: Throughput = IOPS × Block Size<br>4. **영향요소**: Block Size, Queue Depth, Random/Sequential 접근, 매체종류(HDD/SSD/NVMe)<br>5. **평가고려**: 큐깊이(IOPS↑ but 지연↑ 트레이드오프), 지연시간, R/W비율, FIO/IOmeter 시뮬레이션 |
| **비교** | **소규모 랜덤I/O (4KB)**<br>- 지표: IOPS 높음, Throughput 낮음<br>- 워크로드: DB OLTP, 다수 소량요청<br><br>**대규모 순차I/O (1MB+)**<br>- 지표: IOPS 낮음, Throughput 높음<br>- 워크로드: 백업, 영상스트리밍, 배치처리 |
| **차별화** | **워크로드 특성 기반 스토리지 성능최적화 실무 로드맵**<br>1. **[답안 제언] 매체 선정 이원화**: OLTP서버 NVMe SSD로 IOPS극대화, 백업서버 HDD어레이로 Throughput중심 구성<br>2. **[일반적 실무 패턴] 큐깊이 튜닝**: QD상향 시 IOPS개선되나 지연증가 트레이드오프 → SLA기준 병행모니터링<br>3. **[특정 제품 구현] 사전 벤치마크 검증**: FIO/IOmeter로 R/W비율·블록크기 실워크로드 반영 → 도입전 정량측정(IOPS만으론 불충분, 지연시간 병기) |
