---
title: "슬라이딩 윈도우 및 혼잡 제어"
date: 2026-07-11T11:19:35+09:00
tags: ["네트워크", "TCP", "흐름제어", "혼잡제어", "슬라이딩윈도우", "BBR", "QoS", "폴리싱", "쉐이핑", "서브노트"]
draft: false
past_exam_refs: ["PEIM 137회 (congestion-control-sliding-window)", "PECS 135회·PECS 140회 (traffic-policing-shaping)", "PEIM 140회 (fifo-vs-wfq-queueing)"]
core_topic_refs: ["nw/topic8-3"]
source_status: "기출+핵토 통합"
priority: "B"
verified_at: "2027-01-02"
weight: 2
---

# [B] 슬라이딩 윈도우 및 혼잡 제어 서브노트

> **두음 머리에 박기 🧠**
> - **rwnd·cwnd** — 수신 측 허용량·송신 측 혼잡 윈도우
> - **SS·CA·FR** — Slow Start·Congestion Avoidance·Fast Recovery

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **TCP 슬라이딩 윈도우와 혼잡 제어** |
| **정의** | TCP는 확인 응답이 도착하면 전송 가능한 범위를 앞으로 이동한다. 수신자가 알리는 수신 윈도우와 송신자가 망 상태에 따라 조정하는 혼잡 윈도우가 함께 미확인 데이터의 양을 제한한다. |
| **키워드** | rwnd, cwnd, 미확인 바이트, ssthresh, 빠른 재전송 |
| **개념도** | `[수신 여유 rwnd] + [망 상태 cwnd] → [전송 상한 min(rwnd, cwnd)]` |
| **구성요소** | 1. **흐름 제어** — 수신 버퍼의 여유 반영<br>2. **혼잡 제어** — 손실·지연 등 신호에 따라 전송량 조정<br>3. **전통적 TCP** — 느린 시작과 혼잡 회피의 전환에 ssthresh 활용<br>4. **손실 대응** — 빠른 재전송·빠른 회복, 알고리즘별 차이 |
| **비교** | **rwnd 제한** — 수신 애플리케이션 처리 지연 확인<br>**cwnd 제한** — 경로 손실·왕복시간과 혼잡 제어 동작 확인 |
| **차별화** | [답안 제언] rwnd 64 KiB, cwnd 40 KiB, 미확인 25 KiB면 두 윈도우 기준 추가 여유는 15 KiB |

**근거 자료**　[RFC 5681](https://www.rfc-editor.org/rfc/rfc5681.html)
