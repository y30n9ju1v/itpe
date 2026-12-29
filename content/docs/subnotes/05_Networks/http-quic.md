---
title: "HTTP 프로토콜과 QUIC"
date: 2026-07-12T18:13:12+09:00
tags: ["네트워크", "HTTP", "QUIC", "HTTP2", "HTTP3", "HOL Blocking", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: ["nw/topic16-1"]
source_status: "핵토 기반"
priority: "C"
verified_at: "2026-12-13"
weight: 3
---

# [C] HTTP 프로토콜과 QUIC 서브노트

> **두음 머리에 박기 🧠**
> - **1.0·1.1·2·3** (HTTP 진화: 매요청 새연결(1.0) → Keep-Alive(1.1) → 멀티플렉싱(2) → QUIC기반(3))
> - **연·홀·이·암** (QUIC 4대 혁신: **연**결설정 1RTT/0-RTT, **홀**블로킹 스트림별 독립 복구, **이**동 Connection ID로 유지, **암**호화 TLS1.3 내장)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **HTTP 프로토콜 진화 및 QUIC(HTTP/3)** |
| **정의** | 클라이언트와 서버 간 하이퍼텍스트를 전송하는 무상태(Stateless) 요청-응답 프로토콜이다. TCP 기반 HTTP/1.1·2의 HOL Blocking을 극복하기 위해 UDP 기반 QUIC을 채택한 HTTP/3(RFC 9114)로 진화했다. |
| **키워드** | HOL Blocking, 멀티플렉싱, HPACK/QPACK, Connection Migration, 0-RTT, TLS 1.3 내장 |
| **개념도** | `HTTP/1.1`: [연결1][연결2][연결3] 각각 req/res (다수 TCP 연결, HOL 있음)<br>`HTTP/2`: [TCP 연결1개] 내 [스트림1][스트림2][스트림3] 멀티플렉싱 (TCP 레벨 HOL 잔존)<br>`HTTP/3`: [QUIC 연결] 내 독립 스트림 (전송계층 스트림 간 HOL Blocking 제거) |
| **구성요소** | 1. **HTTP 버전별 혁신**: 1.0(1996, 요청마다 새연결) → 1.1(1997, Keep-Alive) → 2(2015, 멀티플렉싱·HPACK·서버푸시(현 폐기→`103 Early Hints`)) → 3(2022, QUIC 기반)<br>2. **QUIC 4대 혁신**: 연결설정(1RTT/0-RTT, 기존TCP+TLS 2~3RTT) / 전송계층 스트림 간(inter-stream) HOL 해소(스트림별 독립 손실복구) / 연결이동(Connection ID로 IP변경 후 세션유지) / 암호화(TLS 1.3 프로토콜레벨 내장)<br>3. **QUIC 스택**: [HTTP/3]-[QUIC(TLS1.3 내장)]-[UDP]-[IP] vs [HTTP/2]-[TLS1.3]-[TCP]-[IP]<br>4. **헤더압축**: HTTP/2는 HPACK, HTTP/3는 QPACK |
| **비교** | **HTTP/2**<br>- 전송 기반: TCP<br>- 멀티플렉싱: TCP HOL 잔존<br>- 연결 마이그레이션: 미지원<br>- 방화벽 친화성: 높음<br><br>**HTTP/3(QUIC)**<br>- 전송 기반: UDP<br>- 멀티플렉싱: 전송계층 스트림 간 HOL 제거<br>- 연결 마이그레이션: 지원(Connection ID)<br>- 방화벽 친화성: UDP 차단 이슈 있음 |
| **차별화** | **HTTP/3 도입 및 모바일 최적화 실무 전략**<br>1. **[일반적 실무 패턴] UDP 443 방화벽 사전검토**: 기업방화벽 UDP 443 차단 시 HTTP/2 자동폴백 → 방화벽 허용정책·CDN QUIC 지원 사전확인, Alt-Svc 헤더 기반 점진 마이그레이션<br>2. **[표준·공식 권고] 모바일 Connection Migration**: Wi-Fi↔LTE 핸드오버 시 Connection ID 기반 세션연속성 유지, TCP 재수립 지연 단축<br>3. **[표준·공식 권고] 레거시 HTTP/2 단계적 전환**: nginx http2 지시자 무중단 전환, HPACK 압축(반복 요청헤더 절감)+`103 Early Hints`로 초기로드 단축(HTTP/2 Server Push는 주요 브라우저·표준에서 폐기 추세) |
