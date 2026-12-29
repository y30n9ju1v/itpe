---
title: "TCAM (Ternary Content Addressable Memory)"
date: 2026-12-13T22:25:00+09:00
tags: ["컴퓨터시스템", "TCAM", "CAM", "연상메모리", "라우팅테이블", "ACL", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: []
source_status: "표준·기본서 보강"
priority: "C"
verified_at: "2026-12-13"
weight: 3
---

# [C] TCAM (Ternary Content Addressable Memory) 서브노트

> **두음 머리에 박기 🧠**
> - **0·1·X** (TCAM 3가지 상태: **0**, **1**, Don't Care(**X**) → 마스크 기반 최장접두사일치 LPM)
> - **라·방·에스** (3대 활용사례: 고속 **라**우터 LPM, **방**화벽/ACL 패킷 필터링, **S**DN 플로우 테이블)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **TCAM (Ternary Content Addressable Memory)** |
| **정의** | 주소가 아닌 저장된 데이터 내용으로 전체 메모리를 단일 클럭 사이클에 병렬 탐색하는 특수 연상 메모리이다. 0·1 외에 Don't Care(X) 상태까지 지원해 와일드카드·접두사 매칭을 초고속 수행한다. |
| **키워드** | TCAM, CAM(연상메모리), Don't Care(X), LPM(최장접두사일치), O(1) 병렬검색, ACL·라우팅 |
| **개념도** | `[입력 패킷 헤더(목적지 IP)]` ──(1클럭 전수 병렬비교: 0/1/X)──▶ `[매칭 주소 출력(Next Hop / Permit·Deny)]` |
| **구성요소** | 1. **동작 원리**: 입력 키를 모든 엔트리와 동시에 하드웨어 비교 → O(1) 단일 사이클에 매칭 인덱스 반환<br>2. **3치 상태(Ternary)**: 0, 1, X(Don't Care) 저장 가능 → 서브넷 마스크·포트 범위 등 와일드카드 매칭 지원<br>3. **대표 활용**: 라우터 LPM(Longest Prefix Match), 방화벽 ACL, SDN OpenFlow 플로우 테이블<br>4. **한계점**: 셀당 트랜지스터 수 많아 고가·저집적도·고전력(병렬 비교 시 전력·발열 급증) |
| **비교** | **RAM (SRAM/DRAM)**<br>- 접근: 주소 입력 → 데이터 출력 (검색 시 O(n)/O(log n))<br>- 비용·전력: 저비용·고집적·저전력<br><br>**TCAM**<br>- 접근: 데이터(0/1/X) 입력 → 매칭 주소 출력 (단일 클럭 O(1))<br>- 비용·전력: 고비용·저집적·고전력 |
| **차별화** | 1. **[일반적 실무 패턴] 하이브리드 룩업 설계**: 빈출·복잡 규칙만 TCAM에 배치하고 대용량 테이블은 SRAM 트라이(Trie)로 분산해 전력·비용 절감<br>2. **[일반적 실무 패턴] SDN/P4 프로그래머블 스위치**: 멀티필드 패킷 분류 핵심 엔진으로 TCAM 엔트리 압축 알고리즘 필수 적용 |
