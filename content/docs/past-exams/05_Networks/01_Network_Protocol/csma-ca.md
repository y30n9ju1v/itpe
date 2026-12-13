---
title: "CSMA/CA (Carrier Sense Multiple Access with Collision Avoidance)"
date: 2026-09-07T22:59:25+09:00
tags: ["peim", "컴퓨터시스템및정보통신", "네트워크프로토콜", "CSMACA", "무선랜", "매체접근제어", "WiFi"]
draft: false
exam_peim: ["140회"]
---

## 개요

CSMA/CA는 무선 네트워크(Wi-Fi, IEEE 802.11)에서 여러 단말이 하나의 공유 매체(전파)에 접근할 때 충돌을 사전에 회피하는 매체접근제어(MAC) 방식이다. 유선 이더넷의 CSMA/CD가 충돌을 감지(Detection)하는 것과 달리, 무선에서는 충돌 감지가 어려워 회피(Avoidance) 전략을 사용한다.

## 핵심 내용

### 동작 원리

1. **반송파 감지(Carrier Sense)**: 전송 전 채널이 비어있는지(Idle) 확인
2. **IFS(Inter-Frame Space) 대기**: 채널이 비었어도 일정 시간(DIFS 등) 추가 대기
3. **랜덤 백오프(Random Backoff)**: 대기 후에도 임의 시간만큼 추가로 대기하여 동시 전송 확률 감소
4. **RTS/CTS(선택적)**: 전송 전 RTS(Request To Send)/CTS(Clear To Send) 핸드셰이크로 은닉 노드 문제 완화
5. **데이터 전송 후 ACK**: 수신측이 정상 수신 시 ACK 응답(무선은 충돌 감지 불가하여 ACK로 성공 여부 확인)

### CSMA/CD와의 비교

| 구분 | CSMA/CD (유선) | CSMA/CA (무선) |
|------|-----------------|------------------|
| **전략** | 충돌 감지 후 재전송(Detection) | 충돌 사전 회피(Avoidance) |
| **충돌 감지 방법** | 전송 중 신호 동시 감지 가능 | 무선은 송신 중 자신의 신호에 묻혀 충돌 감지 불가 |
| **핵심 메커니즘** | 충돌 시 즉시 중단 + 재전송 | 랜덤 백오프 + RTS/CTS + ACK |
| **대표 표준** | IEEE 802.3(이더넷) | IEEE 802.11(Wi-Fi) |

### 은닉 노드(Hidden Node) 문제와 해결

무선에서는 두 단말이 서로의 신호를 감지하지 못한 채(전파 도달범위 밖) 동시 전송하여 AP에서 충돌이 발생하는 은닉 노드 문제가 발생 → RTS/CTS 핸드셰이크로 주변 단말에게 전송 예정을 사전 공지하여 완화

## 실무 적용 예시

밀집된 사무실 Wi-Fi 환경에서 다수 단말이 동시 접속 시 CSMA/CA의 랜덤 백오프로 충돌을 줄이지만, 단말 수가 많아질수록 대기시간이 증가하는 성능 저하가 발생하여 QoS 기반 접근제어(WMM 등)로 보완한다.

## 출제 포인트

- CSMA/CD(유선)와의 핵심 차이: 감지(Detection) vs 회피(Avoidance)
- 은닉 노드 문제와 RTS/CTS 해결 메커니즘
- IFS·랜덤 백오프의 역할

## 연관 개념

- [CDMA]({{< relref "/docs/past-exams/05_Networks/01_Network_Protocol/cdma" >}}) — 코드분할 기반의 또 다른 다중접속 방식 (비교)
- [TDMA]({{< relref "/docs/past-exams/05_Networks/01_Network_Protocol/tdma" >}}) — 시분할 기반의 또 다른 다중접속 방식 (비교)
- [네트워크 프로토콜]({{< relref "/docs/past-exams/05_Networks/01_Network_Protocol/network-protocol" >}}) — MAC 계층 프로토콜의 상위 개념

## 참고 기출

- 140회 3교시 4번 (PEIM)
