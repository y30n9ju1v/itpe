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

## 1. 답안 개요

**정의**: 메모리 중심 아키텍처(Memory-Centric Architecture)는 프로세서 연산력 대비 메모리 대역폭·용량 격차(Memory Wall)를 해소하기 위해 **초고대역폭 수직적층(HBM)**, **캐시 일관성 기반 용량 확장·풀링(CXL)**, **메모리 내 연산 오프로드(PIM/PNM)** 를 계층적으로 결합한 차세대 컴퓨팅 구조이다.

**핵심 논지**: AI 추론(특히 LLM Decode 단계)은 연산보다 **가중치·KV 캐시 메모리 이동** 이 지배하는 Memory-Bound 문제이므로 `고대역폭 온패키지(HBM3E/HBM4) + 탄력적 대용량 공유 풀(CXL 3.x 풀링) + 데이터 이동 자체 제거(PIM/PNM)` 3축 조합으로 전력당 처리량(Perf/W)과 TCO를 최적화해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 폰 노이만 병목·Memory Wall, LLM Memory-Bound 특성 | 0.4p |
| II. HBM 세대 진화 & CXL 3대 프로토콜 | HBM3/3E/4(TSV·인터포저·대역폭), **`CXL.io·cache·mem`** · Type 1/2/3 | 0.8p |
| III. CXL 3.x 풀링 및 PIM vs PNM | CXL 3.x Fabric/Sharing·Pooling, **PIM vs PNM** 구조·적용 워크로드 비교 | 0.9p |
| IV. 쟁점·개선방안 | HBM 발열·CoWoS 패키징 수율, CXL 지연, PIM 컴파일러/SW 생태계 성숙 | 0.7p |
| V. 결론 | 연산 중심에서 데이터 이동 최소화 중심의 이종 메모리 계층 제언 | 0.2p |

## 3. 핵심 도식

```text
┌──────────────────────── [On-Package (초고대역폭)] ────────────────────┐
│  [GPU / NPU / CPU Die] ◄──(1024/2048-bit TSV·Interposer)──▶ [HBM3E/4]│
│     • HBM3 (~819GB/s) → HBM3E (~1.2TB/s) → HBM4 (2048-bit, ~2TB/s)   │
└─────────────────────────────────┬────────────────────────────────────┘
                                  │  PCIe 5.0/6.0 물리계층
                                  ▼  CXL.io · CXL.cache · CXL.mem
┌──────────────────────────────────────────────────────────────────────┐
│ [CXL 3.x Switch / Fabric]  이종 메모리 확장·공유·동적 풀링(Pooling)   │
│  • Type 1 (SmartNIC: io+cache) • Type 2 (GPU: io+cache+mem)          │
│  • Type 3 (메모리 확장/풀링: io+mem) ──▶ [다수 서버 간 메모리 공유]  │
└─────────────────────────────────┬────────────────────────────────────┘
                                  ▼
┌──────────────────────────────────────────────────────────────────────┐
│ [PIM vs PNM (메모리 중심 연산)]                                       │
│  • PIM (Processing-in-Memory): DRAM 뱅크 내부 ALU 직접 탑재(초근접)   │
│  • PNM (Processing-near-Memory): DRAM 옆 로직/버퍼 다이·CXL 컨트롤러 │
└──────────────────────────────────────────────────────────────────────┘
```

## 4. 상세 전개

### 4.1 HBM · CXL · PIM/PNM 핵심 비교

| 기술 | 해결하는 병목 | 물리 연결/구조 | 대표 대역폭·특성 | 주요 한계 |
| :--- | :--- | :--- | :--- | :--- |
| **HBM (3/3E/4)** | **대역폭 벽** (AI 학습/추론) | TSV·마이크로범프(하이브리드 본딩) 3D 적층 + 실리콘 인터포저 | 스택당 **HBM3 ~819GB/s**, **HBM3E ~1.2TB/s**, **HBM4 (2048-bit) ~1.5–2TB/s+** | 고비용·CoWoS 수율·발열·용량 제한 |
| **CXL 3.x** | **용량·단편화 벽** (Stranded Memory) | PCIe 5.0/6.0 기반 저지연 캐시 일관성 인터커넥트 | 다중 호스트 **동적 메모리 풀링/공유**, 수백 GB~수 TB 확장 | 로컬 DRAM 대비 추가 지연(수십~수백 ns) |
| **PIM** | **데이터 이동 에너지 병목** | **DRAM 뱅크 내부**에 소형 ALU 직접 내장 | 내부 대역폭 수배 향상·에너지 대폭 절감(GEMV 최적) | 발열·칩 면적·**SW 프로그래밍 난이도↑** |
| **PNM** | 대역폭·용량 균형 연산 | **메모리 버퍼/베이스다이/CXL 컨트롤러**에 연산기 배치 | PIM보다 설계·SW 유연성 우수, 실용화 빠름 | DRAM 내부 접근 대비 이동 거리 소폭 존재 |

### 4.2 CXL 3대 프로토콜 및 디바이스 Type 1 / 2 / 3

| 프로토콜 | 핵심 역할 |
| :--- | :--- |
| **`CXL.io`** | **PCIe 기반 필수 프로토콜** — 장치 검색(Discovery)·열거·초기화·구성·레지스터 접근·DMA |
| **`CXL.cache`** | 가속기/장치가 호스트 CPU의 시스템 메모리를 **캐시 일관성 있게 직접 참조·캐싱** |
| **`CXL.mem`** | 호스트 CPU가 장치 측 부착 메모리를 **Load/Store 주소 공간으로 직접 매핑·접근** |

| 디바이스 유형 | 지원 프로토콜 | 대표 적용 장치 |
| :--- | :--- | :--- |
| **Type 1** | `CXL.io` + `CXL.cache` | SmartNIC, DPU (호스트 메모리 일관성 캐싱) |
| **Type 2** | `CXL.io` + `CXL.cache` + `CXL.mem` | GPU, FPGA, AI 가속기 (양방향 메모리·캐시 공유) |
| **Type 3** | `CXL.io` + `CXL.mem` | **메모리 확장기·CXL 메모리 풀(Memory Expander/Pooling)** |

*(※ CXL 3.0/3.1: PCIe 6.0(64 GT/s·PAM4) 기반 다계층 스위칭 패브릭, **True Memory Sharing(동일 물리 페이지 다중 호스트 공유)** 및 동적 용량 할당(DCD)으로 서버별 미사용 메모리 낭비 획기적 감축)*

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **HBM 적층 발열·수율·패키징 병목** | 12·16단 초고층 적층 시 열 저항·TSV 불량 | **하이브리드 본딩(Cu-Cu)**, DLC 액냉 결합, 베이스 다이(HBM4) 로직 공정 최적화 |
| **CXL 원격 메모리 접근 지연으로 성능 저하** | 로컬 DRAM 대비 스위치 홉·지연(100~250ns↑) | OS **계층화 메모리(Hot→HBM/DDR5, Cold→CXL)** 자동 페이지 마이그레이션(DAMON 등) |
| **PIM 전용 SW 생태계·컴파일러 부족** | 범용 CUDA/PyTorch 코드 그대로 실행 불가 | **PIM-PNM 추상화 라이브러리·LLVM/MLIR 컴파일러**, GEMV/임베딩 등 특화 커널 오프로드 |
| **CXL 메모리 공유 시 보안·격리 위협** | 다중 호스트 간 물리 메모리 동시 접근 | **CXL IDE(무결성·암호화)**, 하드웨어 테넌트 도메인 격리·Zero-out 해제 정책 |
| **DRAM 비용 상승 및 전력 효율 압박** | AI DC 전체 전력 중 메모리 비중 급증 | **HBM(고대역·소용량) + CXL(대용량·저단가) + NVMe(KV 오프로드)** 3계층 계층화 |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: CXL 3대 프로토콜(**`CXL.io` 필수 포함** + `CXL.cache` + `CXL.mem`)과 **Type 1/2/3**, **CXL 3.x 풀링·공유**를 누락 없이 정확히 기술하고, HBM3(~819GB/s)·3E(~1.2TB/s)·4(2048-bit) 대역폭 수치를 비교한다.
- **일반적 실무 패턴**: **PIM(뱅크 내부 연산)** 과 **PNM(메모리 근접 연산: CXL-PNM/베이스 다이)** 을 실용성·SW 호환성 관점에서 명확히 구분해 현실적 도입 순서를 제시한다.
- **답안 제언**: LLM 추론 단계별로 **Compute-Bound(Prefill → GPU/HBM)** 와 **Memory-Bound(Decode/KV Cache → PIM·HBM + CXL 확장)** 로 이종 계층 배치하는 **Workload-Aware 메모리 설계** 를 제언한다.

## 7. 결론

초거대 AI 시대의 핵심 병목은 연산기(FLOPS)가 아니라 메모리 대역폭·용량·데이터 이동 에너지이다. 온패키지 HBM3E/4, CXL 3.x 캐시 일관성 풀링·공유, 그리고 PIM/PNM 메모리 중심 연산을 계층적으로 통합하고 OS/컴파일러 계층화 SW를 결합해 진정한 메모리 벽 돌파를 달성해야 한다.

## 연계 서브노트

- [차세대 초고속 메모리 기술 HBM/CXL/PIM]({{< relref "/docs/subnotes/04_ComputerSystems/hbm-cxl-pim" >}})
- [메모리 계층구조와 메모리 벽 (Memory Hierarchy & Memory Wall)]({{< relref "/docs/subnotes/04_ComputerSystems/memory-hierarchy-wall" >}})
