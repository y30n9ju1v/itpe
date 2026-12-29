---
title: "메모리 계층구조와 메모리 벽 (Memory Hierarchy & Memory Wall)"
date: 2026-09-07T23:11:52+09:00
tags: ["컴퓨터시스템", "하드웨어시스템", "메모리계층", "메모리벽", "MemoryWall", "CXL", "HBM", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (memory-hierarchy)", "PECS 140회 (memory-wall)", "PECS 137회 (dma-direct-memory-access)", "PEIM 134회·PECS 137회·PECS 140회 (high-bandwidth-memory)"]
core_topic_refs: ["caos/topic14-1"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 메모리 계층구조와 메모리 벽 (Memory Hierarchy & Memory Wall) 서브노트

> **두음 머리에 박기 🧠**
> - **레·캐·주·보 / 시·공** (계층: **레**지스터·**캐**시·**주**기억·**보**조기억 / 지역성: **시**간·**공**간)
> - **속·폰·핀·AI** (메모리 벽 4원인: **속**도격차·**폰**노이만 병목·**핀**수/버스폭·**AI** 집약성)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **메모리 계층구조 (Memory Hierarchy) 및 메모리 벽 (Memory Wall)** |
| **정의** | 지역성을 활용해 저장장치를 계층 배치하는 **메모리 계층구조**와, 연산·메모리 속도 격차(**메모리 벽**)를 HBM 대역폭 확장·CXL 3.0 풀링으로 완화하는 구조이다. |
| **키워드** | 지역성(시·공), Roofline/메모리바운드, 폰노이만 병목, MFU, HBM, CXL.mem/DCD |
| **개념도** | `[레지스터 <1ns] → [캐시 1~10ns] → [DRAM/HBM ~100ns] → [SSD/HDD μs~ms]`<br>`[AI 메모리바운드 → Stall → 메모리 벽] ──해소──▶ HBM(대역폭↑) + CXL 3.0(풀링·DCD)` |
| **구성요소** | 1. **계층·지역성**: 하위 계층일수록 속도↓·용량↑·단가↓; 시간·공간 지역성이 캐싱 근거<br>2. **메모리 벽(속·폰·핀·AI)**: CPU≫DRAM 격차, 폰노이만 병목, 핀수·버스폭 한계, AI 집약성<br>3. **AI 영향(Roofline·MFU)**: 메모리바운드 구간 Stall↑ → MFU 저하<br>4. **CXL 3.0**: PCIe 6.0(64GT/s) Fabric, `CXL.mem` 직접접근, 풀링·공유·DCD 동적재할당 |
| **비교** | **HBM(대역폭 확장)**: 실리콘 인터포저 결합, 1024-bit(HBM3 ~819GB/s·3E ~1.2TB/s/스택) / 온패키지 용량 한계<br><br>**CXL 3.0(용량 공유)**: 스위치 원격 풀링·DCD 동적 재할당(스케일아웃) / HBM 대비 접근 지연↑ |
| **차별화** | 1. **[실무 패턴] HBM+CXL 조합**: 활성 가중치·KV캐시는 HBM, 콜드 파라미터는 CXL 풀 배치<br>2. **[표준·권고] MFU·DCD 최적화**: 실측 MFU 저조 시 커널·배치 튜닝, CXL 3.0 DCD로 유휴 메모리 회수 |
