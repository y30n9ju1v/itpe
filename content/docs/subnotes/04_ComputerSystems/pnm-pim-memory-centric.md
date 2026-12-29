---
title: "PNM(Processing Near Memory)과 PIM(Processing In Memory)"
date: 2026-12-13T22:25:00+09:00
tags: ["컴퓨터시스템", "PNM", "PIM", "폰노이만병목", "메모리중심컴퓨팅", "CXL", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (memory-wall)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "B"
verified_at: "2026-12-13"
weight: 2
---

# [B] PNM(Processing Near Memory)과 PIM(Processing In Memory) 서브노트

> **두음 머리에 박기 🧠**
> - **근·내** (연산 위치 대비: PNM=메모리 **근**처(컨트롤러·인터포저), PIM=메모리 **내**부(셀·뱅크))
> - **대·전·지** (도입 3대 효과: 메모리 **대**역폭 극대화, 데이터 이동 **전**력 절감, **지**연시간 단축)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **PNM(Processing Near Memory)과 PIM(Processing In Memory)** |
| **정의** | CPU와 메모리 간 데이터 이동으로 생기는 폰노이만 병목(Memory Wall)을 해소하기 위해, 연산 유닛을 메모리 근처(PNM)나 메모리 다이 내부(PIM)에 배치하는 차세대 컴퓨팅 아키텍처이다. |
| **키워드** | PNM, PIM, 폰 노이만 병목(Memory Wall), HBM-PIM, CXL-PNM, 메모리 중심 컴퓨팅 |
| **개념도** | `[전통 CPU↔메모리 병목]` → `[PNM: 메모리 컨트롤러/버퍼칩에 연산기 배치]` → `[PIM: DRAM 뱅크/셀 내부에 연산기 내장]` |
| **구성요소** | 1. **등장 배경**: AI·LLM 추론의 Memory-bound 특성으로 연산보다 데이터 이동 전력·지연이 지배적<br>2. **PNM (Near Memory)**: 메모리 모듈 컨트롤러·CXL 확장장치·베이스 다이에 연산기 배치 → 상용화·프로그래밍 용이<br>3. **PIM (In Memory)**: DRAM 뱅크·서브어레이 내부에 직접 연산기(MAC) 집적 → 최대 대역폭·최저 전력<br>4. **활용 분야**: 대규모 LLM 추론(GEMV), 추천시스템 임베딩 조회, 그래프·인메모리 DB 가속 |
| **비교** | **PNM (Processing Near Memory)**<br>- 연산 위치: 메모리 인접(컨트롤러·CXL·인터포저)<br>- 특징: 대역폭·집적도는 중간, 설계 변경·호환성·상용화 유리<br><br>**PIM (Processing In Memory)**<br>- 연산 위치: 메모리 칩 내부(DRAM 뱅크/셀)<br>- 특징: 초고대역폭·초저전력이나 공정·열·SW 프로그래밍 난이도 높음 |
| **차별화** | 1. **[일반적 실무 패턴] CXL-PNM 확장**: CXL 메모리 풀에 PNM 연산기를 탑재해 LLM KV-Cache·벡터 검색을 호스트 CPU 개입 없이 가속<br>2. **[특정 제품 구현] SW 생태계 과제**: 컴파일러·런타임 자동 오프로딩과 기존 PyTorch/CUDA 프레임워크 호환성 확보가 핵심 |
