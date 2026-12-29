---
title: "메모리 인터리빙(Memory Interleaving)"
date: 2026-07-12T13:24:19+09:00
tags: ["컴퓨터시스템", "컴퓨터구조", "메모리인터리빙", "MemoryInterleaving", "뱅크", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (memory-hierarchy)", "PECS 140회 (memory-wall)", "PEIM 134회·PECS 137회·PECS 140회 (high-bandwidth-memory)"]
core_topic_refs: ["caos/topic14-1"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 메모리 인터리빙(Memory Interleaving) 서브노트

> **두음 머리에 박기 🧠**
> - **저·고** (인터리빙 2유형: **저**위(하위 비트=뱅크, 연속접근 최적) vs **고**위(상위 비트=뱅크, 독립접근 최적))

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **메모리 인터리빙 (Memory Interleaving)** |
| **정의** | 주기억장치를 k개 독립 뱅크(Bank)로 분할하고 연속 주소를 분산 배치해 동시 접근하는 대역폭 향상 기법으로, k-way 구성 시 이론상 k배 대역폭을 얻는다. |
| **키워드** | 저위/고위 인터리빙, 뱅크(Bank), 뱅크 충돌, 파이프라인 접근, DDR 채널 인터리빙 |
| **개념도** | `4-Way 저위: 주소 0→Bank0, 1→Bank1, 2→Bank2, 3→Bank3 (동시 접근 → 1/4 시간에 4워드)`<br>`고위: 주소 0~3→Bank0, 4~7→Bank1 (독립 뱅크 전담, 연속접근은 직렬)` |
| **구성요소** | 1. **저위 인터리빙(Low-Order)**: Bank=주소 mod k(하위비트), 연속주소 분산 배치로 캐시라인 채우기·파이프라인 최적(stride=k 시 뱅크충돌)<br>2. **고위 인터리빙(High-Order)**: Bank=주소/뱅크크기(상위비트), 멀티프로세서 독립 뱅크 전담에 유리하며 뱅크충돌↓<br>3. **파이프라인 연계**: 뱅크 접근시간(40ns)보다 짧은 간격(10ns)으로 순차 개시해 매 10ns마다 1워드 공급 |
| **비교** | **저위 인터리빙**<br>- 주소·성능: 하위비트 결정 / 연속접근 우수, stride=k 시 충돌<br>- 현대 적용: DDR 채널 인터리빙, RAID 0<br><br>**고위 인터리빙**<br>- 주소·성능: 상위비트 결정 / 독립접근 우수, 연속접근 직렬<br>- 현대 적용: NUMA 메모리 노드 분리, GPU VRAM 파티션 |
| **차별화** | 1. **[실무 패턴] AI 서버 채널 인터리빙**: DIMM 불균등 장착 시 대역폭 급감 → 채널 균등 장착 + `dmidecode`로 다채널(8채널 DDR5 등) 활성 확인<br>2. **[실무 패턴] GPU·SSD 응용**: CUDA stride 뱅크충돌은 패딩(Padding)으로 회피, SSD는 다중 NAND Die 인터리빙으로 처리량 확장 |
