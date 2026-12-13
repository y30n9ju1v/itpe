---
title: "CDMA (Code Division Multiple Access)"
date: 2026-09-07T22:59:25+09:00
tags: ["peim", "컴퓨터시스템및정보통신", "네트워크프로토콜", "CDMA", "다중접속", "확산코드", "이동통신"]
draft: false
exam_peim: ["140회"]
---

## 개요

CDMA(Code Division Multiple Access)는 여러 사용자가 동일한 시간·주파수 자원을 동시에 공유하되, 각 사용자에게 고유한 확산 코드(Spreading Code)를 부여하여 신호를 구분하는 다중접속 방식이다. 2G/3G 이동통신(IS-95, WCDMA)의 핵심 기술로 사용되었다.

## 핵심 내용

### 동작 원리

1. 각 사용자에게 서로 직교(Orthogonal)하는 고유 확산 코드 할당(예: Walsh 코드)
2. 송신 데이터를 확산 코드와 XOR 연산하여 넓은 대역폭으로 확산(Spread Spectrum) 전송
3. 여러 사용자의 신호가 동일 시간·주파수 대역에 중첩되어 전송
4. 수신측은 자신의 확산 코드로 역확산(Despreading)하여 원하는 신호만 복원, 다른 사용자 신호는 잡음처럼 상쇄

### 핵심 개념

| 개념 | 설명 |
|------|------|
| **확산 스펙트럼(Spread Spectrum)** | 원신호를 코드로 넓은 대역에 분산시켜 전송 |
| **직교 코드(Orthogonal Code)** | 사용자 간 코드의 상관관계가 0에 가까워 서로 간섭 최소화 |
| **처리 이득(Processing Gain)** | 확산으로 인한 잡음·간섭 대비 신호 강인성 향상 |
| **소프트 핸드오프(Soft Handoff)** | 인접 기지국과 동시 통신 유지하며 전환(단절 없음) |
| **원거리-근거리 문제(Near-Far Problem)** | 가까운 단말의 강한 신호가 먼 단말 신호를 압도 → 전력 제어(Power Control)로 해결 |

### 특징

- **주파수 재사용률 1**: 모든 셀이 동일 주파수 사용 가능(코드로 구분하므로)
- **보안성**: 확산 코드를 모르면 도청 어려움
- **용량**: 이론상 사용자 수 증가에 따라 점진적 성능 저하(Soft Capacity)

## 실무 적용 예시

한국의 2G(IS-95)·3G(WCDMA/CDMA2000) 이동통신망은 CDMA 기반으로 구축되어, 동일 주파수를 모든 셀에서 재사용하면서도 사용자 간 통화 품질을 확보했다.

## 출제 포인트

- 확산 코드를 이용한 신호 구분 원리(직교성)
- 원거리-근거리 문제와 전력 제어의 필요성
- TDMA·FDMA와의 차이(자원 공유 축: 코드 vs 시간 vs 주파수)

## 연관 개념

- [CSMA/CA]({{< relref "/docs/past-exams/05_Networks/01_Network_Protocol/csma-ca" >}}) — 무선랜의 매체접근제어 방식 (비교)
- [TDMA]({{< relref "/docs/past-exams/05_Networks/01_Network_Protocol/tdma" >}}) — 시분할 기반 다중접속 방식 (비교)

## 참고 기출

- 140회 3교시 4번 (PEIM)
