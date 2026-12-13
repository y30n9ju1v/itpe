---
title: "ASIC (주문형 반도체, Application-Specific Integrated Circuit)"
date: 2026-09-07T22:56:39+09:00
tags: ["pecs", "하드웨어시스템", "HW설계", "ASIC", "반도체", "AI가속기", "FPGA"]
draft: false
exam_pecs: ["140회"]
---

## 개요

ASIC(Application-Specific Integrated Circuit)은 특정 용도·응용을 위해 처음부터 전용으로 설계·제작되는 주문형 반도체다. 범용 CPU/GPU와 달리 특정 연산에 최적화된 회로 구조를 가져 성능과 전력 효율이 매우 우수하지만, 설계 후 기능 변경이 불가능하다.

## 핵심 내용

### CPU·GPU·FPGA·ASIC 비교

| 구분 | CPU | GPU | FPGA | ASIC |
|------|-----|-----|------|------|
| **유연성** | 매우 높음(범용) | 높음 | 재구성 가능 | 없음(고정) |
| **성능/전력 효율** | 낮음 | 중간 | 중간~높음 | 매우 높음 |
| **개발 기간·비용** | 없음(기성품) | 없음(기성품) | 짧음·저비용 | 김·매우 고비용(마스크 제작) |
| **적합 용도** | 범용 연산 | 병렬 연산 | 프로토타입, 소량생산 | 대량생산, 고정 워크로드 |

### ASIC 설계 흐름

1. **설계 요구사항 정의**: 목표 성능·전력·용도(추론용 AI 칩 등) 확정
2. **RTL 설계**: Verilog/VHDL로 하드웨어 동작 기술
3. **합성(Synthesis)**: RTL을 게이트 수준 회로로 변환
4. **P&R(Place & Route)**: 실제 칩 레이아웃 배치·배선
5. **검증(Verification)**: 시뮬레이션·타이밍 분석
6. **마스크 제작·파운드리 생산**: TSMC 등 파운드리에서 웨이퍼 생산 (초기비용 수백억원)

### 장단점

| 장점 | 단점 |
|------|------|
| 특정 연산에 최적화되어 최고 성능/전력 효율 | 설계·제작 비용 매우 높음(NRE 비용) |
| 대량생산 시 단가 절감 | 설계 완료 후 기능 수정 불가 |
| 고정 워크로드에서 GPU 대비 수배 효율 | 시장 변화·요구사항 변경에 대응 어려움 |

## 실무 적용 예시

구글 TPU(Tensor Processing Unit), 애플 Neural Engine, 비트코인 채굴기(ASIC 마이너)처럼 반복적이고 고정된 대량 연산에 ASIC을 적용해 범용 프로세서 대비 압도적인 성능/전력 효율을 확보한다.

## 출제 포인트

- ASIC vs CPU/GPU/FPGA의 유연성·성능·비용 트레이드오프 비교
- ASIC 설계 흐름과 NRE(초기 설계) 비용 구조
- 대량생산·고정 워크로드에 ASIC이 적합한 이유

## 연관 개념

- [NPU (신경망 처리장치)]({{< relref "/docs/past-exams/04_ComputerSystems/02_HardwareSystems/01_HW_Design_Operation/npu-neural-processing-unit" >}}) — AI 특화 ASIC의 대표 사례
- [GPU/TPU]({{< relref "/docs/past-exams/08_EmergingTech/01_AI_IoT_Cloud/gpu-tpu" >}}) — TPU는 구글의 AI 전용 ASIC

## 참고 기출

- 140회 1교시 3번 (PECS)
