---
title: "VXLAN (Virtual eXtensible LAN)"
date: 2026-12-13T22:25:00+09:00
tags: ["네트워크", "VXLAN", "오버레이네트워크", "VTEP", "VNI", "클라우드네트워크", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: []
source_status: "표준·기본서 보강"
priority: "B"
verified_at: "2026-12-13"
weight: 2
---

# [B] VXLAN (Virtual eXtensible LAN) 서브노트

> **두음 머리에 박기 🧠**
> - **VNI·VTEP·UDP** (VXLAN 3대 핵심: 24비트 **VNI**(1,600만), 캡슐화 종단 **VTEP**, L3 터널링 **UDP** 4789)
> - **4천 vs 1600만** (확장성 대비: 기존 VLAN 12비트(4,094개) ➔ VXLAN 24비트(약 1,677만개))

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **VXLAN (Virtual eXtensible LAN)** |
| **정의** | 기존 VLAN의 4,094개 세그먼트 한계와 L2 브로드캐스트 제약을 극복하는 네트워크 가상화 기술(RFC 7348)이다. L2 프레임을 L3 UDP 패킷으로 캡슐화(MAC-in-UDP)해 대규모 클라우드 L2 오버레이를 구현한다. |
| **키워드** | VXLAN, VNI(24-bit), VTEP, MAC-in-UDP, 오버레이 네트워크, EVPN-BGP |
| **개념도** | `[VM L2 프레임]` → `[VTEP 캡슐화: Outer IP + UDP(4789) + VXLAN(VNI 24bit) + Inner Frame]` → `[L3 Underlay 망]` → `[수신 VTEP 역캡슐화]` |
| **구성요소** | 1. **VNI (VXLAN Network Identifier)**: 24비트 식별자로 최대 약 1,677만 개 가상 테넌트 네트워크 격리<br>2. **VTEP (VXLAN Tunnel Endpoint)**: 캡슐화·역캡슐화 수행 종단점(하이퍼바이저 vSwitch 또는 ToR 스위치)<br>3. **MAC-in-UDP 캡슐화**: UDP 포트 4789 사용 → 기존 L3 ECMP(다중경로) 부하분산 그대로 활용<br>4. **제어평면 진화**: 초기 멀티캐스트 플러딩 한계 → BGP EVPN 제어평면으로 MAC/IP 학습 효율화 |
| **비교** | **VLAN (IEEE 802.1Q)**<br>- ID/범위: 12비트(4,094개) / 단일 L2 도메인, STP 경로 차단<br><br>**VXLAN (RFC 7348)**<br>- ID/범위: 24비트(1,677만개) / L3 망 위 L2 오버레이, ECMP 전경로 활용 |
| **차별화** | 1. **[일반적 실무 패턴] MTU 오버헤드 관리**: VXLAN 헤더 약 50바이트 추가 → 언더레이 망 Jumbo Frame(MTU 1600+ / 9000) 설정 필수<br>2. **[특정 제품 구현] 쿠버네티스 CNI 적용**: Flannel·Calico·Cilium 등 컨테이너 오버레이 네트워크 기본 터널링 프로토콜로 활용 |
