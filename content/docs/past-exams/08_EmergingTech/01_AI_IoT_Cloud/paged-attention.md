---
title: "페이지드 어텐션 (Paged Attention)"
date: 2026-09-07T22:56:39+09:00
tags: ["pecs", "최신기술", "AI", "PagedAttention", "LLM추론", "KV캐시", "vLLM"]
draft: false
exam_pecs: ["140회"]
---

## 개요

Paged Attention은 LLM 추론 시 어텐션 연산에 필요한 KV 캐시(Key-Value Cache)를 운영체제의 가상메모리 페이징 기법처럼 고정 크기 블록으로 나누어 비연속적으로 관리하는 메모리 관리 기법이다. vLLM 프레임워크가 제안했으며, GPU 메모리 낭비를 최소화하여 LLM 서빙 처리량(Throughput)을 대폭 향상시킨다.

## 핵심 내용

### 등장 배경 — 기존 KV 캐시 관리의 문제

- LLM 추론 시 각 토큰마다 Key/Value 벡터를 캐싱해 재계산을 방지(KV Cache)
- 기존 방식은 요청마다 **최대 시퀀스 길이만큼 연속된 메모리를 미리 할당** → 실제 사용량보다 훨씬 큰 메모리 예약
- 결과: 내부 단편화(Internal Fragmentation)로 GPU 메모리의 60~80%가 낭비되는 경우 발생

### 동작 원리

| 구성요소 | 역할 |
|---------|------|
| **KV 블록(Block)** | KV 캐시를 고정 크기(예: 16토큰)의 블록 단위로 분할 |
| **블록 테이블(Block Table)** | OS 페이지 테이블처럼 논리적 블록 → 물리적 GPU 메모리 블록 매핑 관리 |
| **비연속 할당** | 필요한 만큼만 블록을 동적으로 할당, 물리적으로 흩어져 있어도 논리적으로 연속된 것처럼 처리 |
| **블록 공유** | 동일 프롬프트(Prefix)를 공유하는 여러 요청이 같은 블록을 참조(Copy-on-Write)하여 메모리 절감 |

### 효과

- 메모리 낭비를 4% 이하로 감소 (기존 대비 최대 24배 처리량 향상 사례 보고)
- 병렬 샘플링(Beam Search, 다중 응답 생성) 시 공통 프리픽스 블록 공유로 효율 극대화
- 배치 크기 확대 가능 → GPU 활용률 및 서빙 처리량(Throughput) 증가

## 실무 적용 예시

vLLM, TensorRT-LLM 등 LLM 서빙 엔진이 Paged Attention을 적용하여, 다수의 동시 사용자 요청을 처리하는 챗봇/API 서비스에서 GPU 자원 효율과 응답 처리량을 크게 개선한다.

## 출제 포인트

- KV 캐시의 개념과 기존 연속 할당 방식의 메모리 낭비 문제
- OS 페이징 기법과의 유비(블록·블록 테이블·비연속 할당)
- Prefix 공유를 통한 메모리 절감 및 처리량 향상 효과

## 연관 개념

- [Self-Attention 메커니즘]({{< relref "/docs/past-exams/08_EmergingTech/01_AI_IoT_Cloud/self-attention-mechanism" >}}) — Paged Attention이 최적화하는 대상 연산
- [가상 메모리]({{< relref "/docs/past-exams/04_ComputerSystems/03_SystemSoftware/01_OS_Embedded/virtual-memory" >}}) — 페이징 기법의 원조 개념
- [TTFT/TPOT (LLM 성능지표)]({{< relref "/docs/past-exams/08_EmergingTech/01_AI_IoT_Cloud/ttft-tpot-llm-performance" >}}) — Paged Attention이 개선하는 서빙 성능 지표

## 참고 기출

- 140회 1교시 1번 (PECS)
