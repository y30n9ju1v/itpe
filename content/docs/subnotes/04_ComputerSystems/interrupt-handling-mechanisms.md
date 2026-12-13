---
title: "인터럽트 처리 방식 (Polling·Daisy-Chain·Vector)"
date: 2026-12-13T22:25:00+09:00
tags: ["컴퓨터시스템", "인터럽트", "Polling", "DaisyChain", "VectorInterrupt", "입출력제어", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: ["caos/topic11-1"]
source_status: "핵토 기반"
priority: "B"
verified_at: "2026-12-13"
---

# 인터럽트 처리 방식 (Polling·Daisy-Chain·Vector) 서브노트

> **두음 머리에 박기 🧠**
> - **폴·데·벡** (인터럽트 식별 3방식: SW 순차 **폴**링, HW 직렬 **데**이지체인, 직접분기 **벡**터 인터럽트)
> - **저·중·고** (속도·HW복잡도 순서: 폴링(저) ➔ 데이지체인(중) ➔ 벡터 인터럽트(고))

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **인터럽트 처리 방식 (Polling·Daisy-Chain·Vector)** |
| **정의** | CPU 실행 중 발생하는 I/O 완료·예외 등 내·외부 이벤트를 감지해 요청 장치를 식별하고, 해당 인터럽트 서비스 루틴(ISR)으로 실행을 분기하는 컴퓨터 시스템의 이벤트 제어 메커니즘이다. |
| **키워드** | 인터럽트(Interrupt), Polling, Daisy-Chain, Vector Interrupt, ISR, 인터럽트 우선순위 |
| **개념도** | `[장치 인터럽트 요청]` → `[식별: Polling(SW) / Daisy-Chain(HW직렬) / Vector(주소직접전달)]` → `[문맥저장 → ISR 실행 → 복귀]` |
| **구성요소** | 1. **Polling(소프트웨어 폴링)**: CPU가 모든 장치의 상태 플래그를 순차 확인 → HW 단순하나 응답 지연·CPU 낭비<br>2. **Daisy-Chain(하드웨어 직렬)**: CPU에 가까운 장치부터 우선순위 신호(INTA) 직렬 전달 → HW 간단, 하위 장치 기아 가능<br>3. **Vector Interrupt(벡터 인터럽트)**: 요청 장치가 자신의 벡터 번호(ISR 주소 인덱스)를 데이터 버스로 직접 전달 → 최고속 분기<br>4. **우선순위 제어**: PIC/APIC 인터럽트 컨트롤러로 다중 인터럽트 중첩·마스킹 관리 |
| **비교** | **Polling (SW 방식)**<br>- 속도/비용: 느림 / HW 비용 최소, 우선순위 SW 변경 용이<br><br>**Daisy-Chain / Vector (HW 방식)**<br>- 속도/비용: 빠름(Vector 최고속) / 추가 HW(버스·컨트롤러) 필요 |
| **차별화** | 1. **고성능 네트워크 I/O(NAPI/DPDK)**: 초고속 패킷 유입 시 인터럽트 폭풍(Livelock) 방지를 위해 인터럽트와 폴링을 혼합 전환<br>2. **멀티코어 APIC**: MSI/MSI-X 메시지 시그널 인터럽트로 코어별 인터럽트 분산 처리 |
