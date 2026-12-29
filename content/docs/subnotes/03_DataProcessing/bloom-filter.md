---
title: "블룸 필터 (Bloom Filter)"
date: 2026-09-07T23:11:35+09:00
tags: ["자료처리", "자료구조", "블룸필터", "확률적자료구조", "해시함수", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (bloom-filter)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "B"
verified_at: "2026-12-13"
weight: 2
---

# [B] 블룸 필터 서브노트

> **두음 머리에 박기 🧠**
> - **무·오·불** (표준 블룸 필터 3대 특성: **무** False Negative 없음, **오**탐(False Positive) 가능, **불**가(표준형 삭제 불가; Counting 변형 시 가능))
> - **m·k·n** (오탐률 결정 3요소: 비트배열크기 **m**, 해시함수개수 **k**, 삽입원소수 **n**)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **블룸 필터 (Bloom Filter)** |
| **정의** | 극소량의 메모리로 원소의 미포함은 확실히, 포함 여부는 가능성으로 판별하는 확률적 자료구조이다. 오탐(False Positive)은 발생할 수 있으나 이론상 미탐(False Negative)은 발생하지 않는다(단, 구현·삭제 변형 시 예외 유의). |
| **키워드** | 비트배열(Bit Array), k개 해시함수, False Positive, Counting Bloom Filter, LSM-Tree 연동 |
| **개념도** | `[삽입] x → h1(x)..hk(x) 계산 → 해당 비트 k개를 1로 설정`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[조회] y → h1(y)..hk(y) 위치 확인`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`├─ 모두 1 → "Maybe(속할 수 있음)"`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`└─ 하나라도 0 → "Definitely Not(확실히 없음)"` |
| **구성요소** | 1. **비트배열(m)**: 크기 m, 0으로 초기화<br>2. **k개 해시함수**: 삽입 시 k개 비트위치 1로 설정<br>3. **삽입(Insert)**: 원소x → k개 해시 → 해당 비트 전부 1<br>4. **조회(Query)**: 원소y → k개 위치 확인 → all-1이면 Maybe, 1개라도 0이면 미존재 확정<br>5. **Counting Bloom Filter**: 비트→카운터로 확장, 삭제 미지원 문제 보완 |
| **비교** | **해시 테이블**<br>- 원소 자체 저장 → 메모리 大<br>- 정확한 멤버십 판정, 삭제 가능<br><br>**블룸 필터**<br>- 비트만 저장 → 메모리 極小<br>- False Positive 가능(False Negative 無), 기본형 삭제 불가 |
| **차별화** | **블룸 필터 실무 적용 전략**<br>1. **[특정 제품 구현] LSM-Tree I/O 절감**: SSTable별 블룸필터 선(先)확인 → 미존재 SSTable 디스크 읽기 대부분 사전 배제(RocksDB·Cassandra)<br>2. **[일반적 실무 패턴] 악성 URL 사전차단**: Google Safe Browsing류 → 방대한 블랙리스트를 소량 메모리로 사전 필터링<br>3. **[일반적 실무 패턴] 오탐률 설계**: 목표 FP율에 맞춰 m(배열크기)↑·k(해시개수) 최적화, n(원소수) 대비 여유용량 확보 |
