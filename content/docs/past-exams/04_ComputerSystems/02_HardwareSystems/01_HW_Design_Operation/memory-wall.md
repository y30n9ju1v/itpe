---
title: "메모리 벽 (Memory Wall)"
date: 2026-09-07T22:56:39+09:00
tags: ["pecs", "하드웨어시스템", "HW설계", "메모리벽", "CXL", "메모리대역폭", "폰노이만병목"]
draft: false
exam_pecs: ["140회"]
---

## 개요

메모리 벽(Memory Wall)은 CPU/GPU의 연산 속도 발전 속도가 메모리(DRAM)의 접근 속도 발전 속도를 크게 앞지르면서, 프로세서가 데이터를 기다리며 유휴 상태에 빠지는 근본적인 성능 병목 현상을 말한다. AI·빅데이터 시대에 연산 능력보다 메모리 대역폭이 시스템 성능을 결정짓는 핵심 요인으로 부상했다.

## 핵심 내용

### 발생 원인

| 원인 | 설명 |
|------|------|
| **속도 격차 심화** | CPU 클럭·연산능력은 매년 큰 폭 증가(무어의 법칙), DRAM 접근 지연은 상대적으로 완만하게 개선 |
| **폰노이만 병목(Von Neumann Bottleneck)** | 연산장치와 메모리가 분리된 구조상 데이터가 버스를 통해 이동해야 하는 근본적 한계 |
| **핀 수·버스 폭의 물리적 한계** | 메모리 대역폭을 늘리려면 버스 폭 확장이 필요하나 칩 面적·전력·핀 수 제약 존재 |
| **AI 워크로드의 메모리 집약성** | LLM 등은 연산량 대비 데이터 이동량이 많은 메모리 바운드(Memory-Bound) 워크로드가 많아 병목이 더욱 심화 |

### 메모리 벽의 영향

- GPU/NPU가 연산 유닛을 100% 활용하지 못하고 메모리 응답을 기다리며 정체(Stall)
- 이론적 최대 FLOPS 대비 실제 활용률(MFU: Model FLOPS Utilization)이 크게 저하
- 대형 AI 모델의 학습·추론 비용 증가 및 지연시간 악화

### 해결을 위한 고성능 인터페이스: CXL(Compute Express Link) 3.0 구조

CXL 3.0은 PCIe 6.0 물리 계층 기반으로 CPU-가속기-메모리 간 캐시 코히런트 통신을 지원하여 메모리 벽 문제를 완화한다.

| CXL 3.0 특징 | 메모리 벽 해소 기여 |
|-------------|---------------------|
| **메모리 풀링(Pooling)→공유(Sharing)** | 유휴 메모리를 여러 호스트가 공유·재할당하여 실효 대역폭·용량 확장 |
| **Fabric 토폴로지(Multi-switch)** | 다수의 CPU·가속기·메모리 노드를 유연하게 연결, 메모리 확장 경로 다변화 |
| **PCIe 6.0 기반(64GT/s, PAM4)** | 기존 대비 2배 물리 대역폭으로 인터커넥트 병목 완화 |
| **CXL.mem 프로토콜** | 원격 메모리를 로컬 메모리처럼 Load/Store로 직접 접근 → 메모리 용량 부족 시 CXL-attached DRAM으로 투명 확장 |
| **DCD(Dynamic Capacity Device)** | 필요 시점에 동적으로 메모리 용량 할당·회수하여 메모리 활용 효율 극대화 |

즉, CXL 3.0은 메모리를 CPU에 종속된 자원이 아닌 **공유 가능한 풀(Pool) 자원**으로 전환하여, 물리적 버스 폭 한계를 인터커넥트 확장과 메모리 풀링으로 우회하는 구조적 해법을 제공한다.

## 실무 적용 예시

대형 LLM 추론 서버에서 GPU의 HBM 용량 한계에 도달하면, CXL 3.0으로 연결된 별도의 DRAM 풀을 로컬 메모리처럼 확장 사용하여 메모리 벽으로 인한 성능 저하 없이 더 큰 모델을 서빙한다.

## 출제 포인트

- 메모리 벽의 발생 원인(연산-메모리 속도 격차, 폰노이만 병목)
- AI 워크로드가 메모리 바운드인 이유와 메모리 벽의 영향(MFU 저하)
- CXL 3.0의 메모리 풀링/공유·Fabric 구조가 메모리 벽을 완화하는 원리

## 연관 개념

- [CXL (Compute Express Link)]({{< relref "/docs/past-exams/04_ComputerSystems/06_InfraArchitecture/cxl-compute-express-link" >}}) — 메모리 벽 해소를 위한 핵심 인터커넥트 표준
- [메모리 계층구조]({{< relref "/docs/past-exams/04_ComputerSystems/02_HardwareSystems/01_HW_Design_Operation/memory-hierarchy" >}}) — 메모리 벽이 발생하는 계층적 배경
- [고대역 초고속 메모리(HBM)]({{< relref "/docs/past-exams/04_ComputerSystems/06_InfraArchitecture/high-bandwidth-memory" >}}) — 메모리 벽에 대한 또 다른 해법(대역폭 자체 확장)

## 참고 기출

- 140회 3교시 1번 (PECS)
