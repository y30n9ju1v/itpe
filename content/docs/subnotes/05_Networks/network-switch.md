---
title: "네트워크 스위치 유형과 L4/L7 스위치"
date: 2026-07-12T18:13:12+09:00
tags: ["네트워크", "스위치", "VLAN", "STP", "L4스위치", "L7스위치", "서브노트"]
draft: false
past_exam_refs: ["PECS 135회 (server-redundancy)"]
core_topic_refs: ["nw/topic3-3"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 네트워크 스위치 유형과 L4/L7 스위치 서브노트

> **두음 머리에 박기 🧠**
> - **학·포·필·플** (스위치 4대 동작: MAC **학**습 Learning, **포**워딩 Forwarding, **필**터링 Filtering, **플**러딩 Flooding)
> - **L2·L3·L4·L7** (판단 기준: L2 MAC, L3 IP, L4 IP+포트, L7 HTTP URL/Cookie)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **네트워크 스위치(Network Switch) 및 L4/L7 스위치** |
| **정의** | 수신 패킷의 목적지 주소를 분석해 해당 포트로만 선택 전달하고 포트별 충돌 도메인을 분리하는 중계 장비로, 분석 계층에 따라 L2~L7로 구분한다. |
| **키워드** | MAC Learning, VLAN, STP/RSTP, LACP, L4 로드밸런싱, L7 SSL 오프로딩 |
| **개념도** | `[L2] MAC 테이블 포트 선택 전달 (C·D 차단)`<br>`[L4] IP+TCP 포트 기반 서버 선택  │  [L7] URL(/api)·Cookie·Host 기반 콘텐츠 라우팅` |
| **구성요소** | 1. **계층별 분류**: L1 허브(복사) / L2(MAC·VLAN·STP) / L3(IP 라우팅) / L4(IP+포트 LB·NAT) / L7·ADC(HTTP URL·Cookie·SSL 오프로딩)<br>2. **L2 핵심기술**: MAC Learning(소스MAC 학습), STP/RSTP(루프·브로드캐스트 스톰 차단), VLAN(도메인 분리), LACP(링크 집계)<br>3. **L4 스위치**: 전송계층 헤더만 분석해 고속 처리, Round Robin 등 IP/포트 기반 부하분산(SSL 처리 불가)<br>4. **L7 스위치**: 응용계층(URL·Cookie) 페이로드 분석, 콘텐츠 기반 라우팅·세션 유지·SSL 오프로딩 지원 |
| **비교** | **L4 스위치 (전송계층)**<br>- IP+포트 분석, 고속 처리, SSL 불가 / DB·게임·금융 저지연(AWS NLB)<br><br>**L7 스위치 (응용계층)**<br>- URL·Cookie 분석, 상대적 저속, SSL 오프로딩 가능 / MSA·API 게이트웨이(AWS ALB, Nginx) |
| **차별화** | 1. **[실무 패턴] 워크로드별 L4/L7 선택**: 금융·게임은 L4 NLB+DSR로 마이크로초 저지연 확보, MSA·K8s는 L7 Ingress/ALB로 경로 라우팅·인증 일괄처리<br>2. **[표준 권고] RSTP/MSTP 전환**: 기존 STP(802.1D) 수렴 지연을 RSTP(802.1w)·MSTP(802.1s)로 대체해 장애 절체 가속 |
