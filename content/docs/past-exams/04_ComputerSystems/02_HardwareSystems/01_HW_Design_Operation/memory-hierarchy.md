---
title: "메모리 계층구조 (Memory Hierarchy)"
date: 2026-09-07T22:56:39+09:00
tags: ["pecs", "하드웨어시스템", "HW설계", "메모리계층", "지역성", "메모리대역폭", "HBM"]
draft: false
exam_pecs: ["140회"]
---

## 개요

메모리 계층구조는 속도·용량·비용이 서로 다른 저장장치를 레지스터부터 보조기억장치까지 피라미드 형태로 배치하여, 지역성(Locality) 원리를 활용해 평균 접근 시간을 최소화하면서 대용량 저장을 경제적으로 구현하는 컴퓨터 시스템 설계 원칙이다.

## 핵심 내용

### 계층 구조와 특성

| 계층 | 속도 | 용량 | 비용/GB | 접근시간 |
|------|------|------|---------|----------|
| **레지스터** | 최고속 | 수백 byte~KB | 최고가 | < 1ns |
| **캐시(L1/L2/L3)** | 매우 빠름 | KB~수십 MB | 고가 | 1~10ns |
| **주기억장치(DRAM/HBM)** | 빠름 | GB~수백 GB | 중가 | 수십~100ns |
| **보조기억장치(SSD)** | 중간 | TB급 | 저가 | 수십μs |
| **보조기억장치(HDD)** | 느림 | TB~PB급 | 최저가 | ms 단위 |

계층이 내려갈수록 속도는 느려지고 용량과 경제성은 증가 — CPU에 가까울수록 빠르고 작은 메모리, 멀수록 느리고 큰 메모리 배치

### 지역성(Locality) 원리

- **시간적 지역성(Temporal Locality)**: 최근 접근한 데이터가 곧 다시 접근될 가능성이 높음 → 캐싱의 근거
- **공간적 지역성(Spatial Locality)**: 접근한 주소 인근 데이터가 곧 접근될 가능성이 높음 → 블록 단위 캐시 라인 로드의 근거

### AI 시대 메모리 대역폭의 중요성

- **Roofline 모델 관점**: AI 연산(특히 LLM 추론)은 연산량 대비 메모리 접근량이 많은 **메모리 바운드(Memory-Bound)** 워크로드가 많음 — GPU 연산 능력(FLOPS)이 아무리 높아도 메모리에서 데이터를 공급하는 속도(대역폭)가 병목이 되면 실질 성능이 제한됨
- 트랜스포머 모델의 어텐션·가중치 로드는 반복적으로 대량의 데이터를 메모리에서 읽어와야 하므로, 연산 유닛이 데이터를 기다리며 유휴 상태(Stall)에 빠지는 경우가 빈번

### HBM(High Bandwidth Memory) 수요 증가 이유

1. **파라미터 규모 폭증**: LLM 파라미터가 수천억~조 단위로 증가 → 매 추론마다 읽어야 할 가중치 양 폭증
2. **GDDR의 물리적 한계**: 버스 폭을 넓히려면 칩 면적·핀 수가 급증 → GDDR로는 대역폭 확장에 한계
3. **3D 적층+TSV 구조**: HBM은 DRAM을 수직 적층하고 실리콘 관통전극(TSV)으로 연결해 GDDR 대비 수배 넓은 버스 폭(8192bit)을 짧은 배선으로 구현 → 대역폭과 전력효율 동시 확보
4. **메모리 바운드 워크로드 해소**: 연산 유닛(GPU/NPU)의 유휴 시간을 줄여 AI 가속기의 실질 처리량(Throughput) 극대화

## 실무 적용 예시

NVIDIA H100/H200 GPU는 HBM3/HBM3e를 탑재해 초당 수 TB/s의 메모리 대역폭을 확보함으로써, 대형 LLM 추론 시 GPU 연산 유닛이 가중치 로드를 기다리며 대기하는 시간을 최소화한다.

## 출제 포인트

- 메모리 계층구조의 속도-용량-비용 트레이드오프와 지역성 원리
- AI 워크로드가 메모리 바운드(Memory-Bound)인 이유(Roofline 모델)
- HBM 수요 증가의 근본 원인: LLM 파라미터 증가 + GDDR 한계 + 3D 적층 구조

## 연관 개념

- [캐시 메모리]({{< relref "/docs/past-exams/04_ComputerSystems/02_HardwareSystems/01_HW_Design_Operation/cache-memory" >}}) — 메모리 계층 중 최상위 고속 계층
- [고대역 초고속 메모리(HBM)]({{< relref "/docs/past-exams/04_ComputerSystems/06_InfraArchitecture/high-bandwidth-memory" >}}) — 메모리 계층의 대역폭 병목을 해소하는 핵심 기술
- [메모리 벽(Memory Wall)]({{< relref "/docs/past-exams/04_ComputerSystems/02_HardwareSystems/01_HW_Design_Operation/memory-wall" >}}) — 메모리 계층구조에서 발생하는 근본 병목 문제
- [CXL]({{< relref "/docs/past-exams/04_ComputerSystems/06_InfraArchitecture/cxl-compute-express-link" >}}) — 메모리 계층을 확장하는 인터커넥트 기술

## 참고 기출

- 140회 2교시 3번 (PECS)
