---
title: "HTTP 프로토콜과 QUIC"
date: 2026-07-12T18:13:12+09:00
tags: ["네트워크", "HTTP", "QUIC", "HTTP2", "HTTP3", "HOL Blocking", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: ["nw/topic16-1"]
source_status: "핵토 기반"
priority: "C"
verified_at: "2027-01-02"
weight: 3
---

# [C] HTTP 프로토콜과 QUIC 서브노트

> **두음 머리에 박기 🧠**
> - **TCP·QUIC** — HTTP/2와 HTTP/3의 전송 기반
> - **HPACK·QPACK** — HTTP/2와 HTTP/3의 헤더 압축

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **HTTP 버전별 전송 구조와 QUIC** |
| **정의** | HTTP는 요청과 응답의 의미를 정의하는 무상태 응용 프로토콜이다. HTTP/2는 하나의 TCP 연결에 여러 스트림을 싣고 HTTP/3는 QUIC의 독립적인 스트림 전달 기능을 사용한다. |
| **키워드** | 지속 연결, 다중화, HOL 대기, QUIC, QPACK |
| **개념도** | `[HTTP 요청·응답] → [HTTP/2: TCP 다중화] ↔ [HTTP/3: QUIC 스트림]` |
| **구성요소** | 1. **HTTP/1.1** — 지속 연결, 파이프라이닝 시 응답 순서 제약<br>2. **HTTP/2** — 프레임 기반 다중화, TCP 순서 복구 대기<br>3. **HTTP/3** — UDP 기반 QUIC 사용, TLS 1.3 통합 |
| **비교** | **HTTP/2** — TCP 손실 복구가 다른 스트림 전달에도 영향<br>**HTTP/3** — 스트림 간 전송 순서 의존 완화, 같은 스트림 내 대기와 공유 혼잡 제어 영향은 존재 |
| **차별화** | [답안 제언] 협상 버전·연결 재사용·손실률을 통제한 뒤 첫 바이트 지연과 전체 완료시간 비교 |

**근거 자료**　[RFC 9114 HTTP/3](https://www.rfc-editor.org/rfc/rfc9114.html)
