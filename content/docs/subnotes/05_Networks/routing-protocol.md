---
title: "라우팅 프로토콜 분류 및 알고리즘"
date: 2026-07-11T11:19:35+09:00
tags: ["네트워크", "라우팅", "OSPF", "RIP", "BGP", "다익스트라", "벨만포드", "멀티캐스트", "IGMP", "PIM", "서브노트"]
draft: false
past_exam_refs: ["PEIM 134회·PEIM 137회 (igp-egp-routing)"]
core_topic_refs: ["nw/topic13-1", "nw/topic7-2"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 라우팅 프로토콜 분류 및 알고리즘 서브노트

> **두음 머리에 박기 🧠**
> - **디·벨 / 링·다 / 아·오·비** (거리벡터 **D**V-**Bel**lman-Ford / 링크상태 **L**S-**Di**jkstra / 대표: **R**IP·**O**SPF·**B**GP)
> - **스·포·홀** (거리벡터 루프방지: **스**플릿호라이즌, **포**이즌리버스, **홀**다운타이머)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **라우팅 프로토콜(IGP/EGP) 분류 및 최적 경로 알고리즘** |
| **정의** | L3 라우터 간 경로 정보를 동적 교환해 최적 경로를 계산하는 체계로, AS 내부 **IGP**(RIP·OSPF)와 AS 간 **EGP**(BGP) 및 멀티캐스트(PIM·IGMP)로 구성된다. |
| **키워드** | IGP vs EGP, RIP/OSPF/BGP, Bellman-Ford vs Dijkstra, 스·포·홀, AS_PATH, PIM/IGMP |
| **개념도** | `[AS 100 (IGP: OSPF 다익스트라 / RIP 벨만포드)] ◀── BGP(EGP, AS_PATH) ──▶ [AS 200]` |
| **구성요소** | 1. **거리벡터(DV/RIP)**: 인접 라우터와 주기적 전체 테이블 교환, Bellman-Ford로 최소 홉수(최대 15) 계산<br>2. **링크상태(LS/OSPF)**: LSA 플러딩으로 전체 토폴로지 구성 후 Dijkstra SPF 계산, 대역폭 기반 Cost·이벤트 델타 갱신<br>3. **경로벡터(PV/BGP)**: AS 간 정책 라우팅(TCP 179), `AS_PATH` 목록으로 루프 원천 차단<br>4. **멀티캐스트(PIM·IGMP)**: PIM-DM(플러딩→Prune, 소규모) / PIM-SM(RP 기반 명시적 Join, 표준), IGMPv3(SSM 소스필터링) |
| **비교** | **RIP (거리벡터)**<br>- Bellman-Ford / 홉수(최대 15) / 수렴 느림(30초 주기 전체 전송)<br><br>**OSPF (링크상태)**<br>- Dijkstra / 대역폭 Cost / 수렴 빠름(변화 시 델타 전송), Area 계층 분할 |
| **차별화** | 1. **[표준 권고] 루프·플래핑 방어**: DV Count-to-Infinity는 **Split Horizon+Poison Reverse(메트릭 16)**, BGP 요동은 **Route Dampening**(페널티·Suppress) 적용<br>2. **[실무 패턴] OSPF Area 분할**: 대형망을 백본(Area 0)+일반 영역으로 분할해 SPF 연산 범위와 메모리 소모 제한 |
