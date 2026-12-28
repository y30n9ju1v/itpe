---
title: "HBM·CXL·PIM 메모리 중심 아키텍처"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "HBM", "CXL", "PIM", "메모리벽"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/04_ComputerSystems/hbm-cxl-pim", "/docs/subnotes/04_ComputerSystems/memory-hierarchy-wall"]
---

# HBM·CXL·PIM 메모리 중심 아키텍처

> **출제 포인트**: LLM 추론·초거대 데이터의 '메모리 벽(Memory Wall)'을 돌파하는 HBM(3/3E/4), CXL 3.x 3대 프로토콜(`CXL.io`·`CXL.cache`·`CXL.mem`)·Type 1/2/3·메모리 풀링, 그리고 PIM vs PNM 메모리 중심 아키텍처를 통합 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: Memory Wall 해소를 위해 **수직적층 초고대역(HBM)**, **캐시 일관성 풀링(CXL)**, **메모리 연산(PIM/PNM)**을 결합한 구조.
- **핵심 논지**: LLM Decode는 Memory-Bound이므로 `온패키지 HBM3E/4 + 공유 풀 CXL 3.x + 이동 제거 PIM/PNM` 3축으로 Perf/W·TCO를 최적화해야 함.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 폰 노이만 병목·Memory Wall, LLM 특성 | 0.4p |
| II. HBM & CXL | HBM3/3E/4(TSV), `CXL.io·cache·mem`·Type 1/2/3 | 0.8p |
| III. CXL 풀링 & PIM/PNM | CXL 3.x Sharing·DCD, PIM vs PNM 비교 | 0.9p |
| IV. 쟁점과 개선방안 | HBM 발열·수율, CXL 지연·보안, PIM SW | 0.7p |
| V. 결론 | Workload-Aware 이종 메모리 계층 제언 | 0.2p |

## 2. 핵심 도식

```text
[On-Package] GPU/NPU ◄─TSV·인터포저─▶ HBM3(~819G)→3E(~1.2T)→4(2048-bit, ~2TB/s)
       │  PCIe 5.0/6.0 (CXL.io · CXL.cache · CXL.mem)
[CXL 3.x Fabric] Type1(io+cache) · Type2(io+cache+mem) · Type3(io+mem: Sharing·DCD)
       │
[메모리 연산] PIM(DRAM 뱅크 내부 ALU: GEMV) vs PNM(버퍼/CXL 컨트롤러: 실용↑)
```

## 3. 핵심 전개

### 3.1 HBM · CXL 3.x · PIM · PNM 비교

| 기술 | 해결 병목 | 구조·대역폭 | 한계 |
| :--- | :--- | :--- | :--- |
| **HBM(3/3E/4)** | 대역폭 벽 | TSV 3D 적층 / ~819G·~1.2T·~1.5–2TB/s+ | 고비용·발열·수율 |
| **CXL 3.x** | 용량·단편화 | PCIe 6.0 Fabric, 다중 호스트 **Sharing·DCD** | 로컬 대비 지연↑ |
| **PIM** | 이동 에너지 | **DRAM 뱅크 내부** ALU(GEMV 최적) | 발열·면적·SW 난이도 |
| **PNM** | 대역폭·실용 | **버퍼/베이스다이·CXL 컨트롤러** 연산 | 내부 대비 이동 소폭 |

### 3.2 CXL 3대 프로토콜 및 Type 1/2/3

- **프로토콜**: **`CXL.io`**(PCIe 필수: 검색·초기화·DMA) · **`CXL.cache`**(장치의 호스트 메모리 캐싱) · **`CXL.mem`**(호스트의 장치 메모리 Load/Store).
- **유형**: **Type 1**(`io+cache`, SmartNIC) · **Type 2**(`io+cache+mem`, GPU/FPGA) · **Type 3**(`io+mem`, **메모리 풀링**).

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **HBM 발열·수율** | 12·16단 적층 열 저항·TSV 불량 | **하이브리드 본딩(Cu-Cu)**, DLC 액냉, HBM4 베이스다이 최적화 |
| **CXL 지연·보안** | 스위치 홉 지연, 다중 호스트 공유 위협 | OS **계층화(Hot→HBM/DDR5, Cold→CXL)** + **CXL IDE** 암호화 |
| **PIM SW 미성숙** | 범용 CUDA/PyTorch 직접 실행 불가 | **PNM 우선 도입** + LLVM/MLIR 추상화·GEMV 커널 오프로드 |

## 5. 차별화 및 결론

- **차별화**: ① **`CXL.io` 포함** 3대 프로토콜·Type 1/2/3·DCD 및 HBM3/3E/4 수치 대비 ② **PIM vs PNM** 도입 순서 구분 ③ LLM **Prefill(GPU/HBM)** vs **Decode/KV(PIM·HBM+CXL)** 배치 제언.
- **결론**: AI 핵심 병목은 데이터 이동이므로 HBM·CXL 3.x·PIM/PNM 3계층과 OS 계층화 SW를 통합해 메모리 벽을 돌파해야 한다.

## 연계 서브노트

- [차세대 초고속 메모리 기술 HBM/CXL/PIM]({{< relref "/docs/subnotes/04_ComputerSystems/hbm-cxl-pim" >}})
- [메모리 계층구조와 메모리 벽 (Memory Hierarchy & Memory Wall)]({{< relref "/docs/subnotes/04_ComputerSystems/memory-hierarchy-wall" >}})
