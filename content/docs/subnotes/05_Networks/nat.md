---
title: "NAT(Network Address Translation) 핵심 기능"
date: 2026-07-12T18:13:12+09:00
tags: ["네트워크", "NAT", "PAT", "SNAT", "DNAT", "NAT-T", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: ["nw/topic2-1"]
source_status: "핵토 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] NAT(Network Address Translation) 핵심 기능 서브노트

> **두음 머리에 박기 🧠**
> - **스·다·팻** (NAT 3유형: **스**태틱 1:1, **다**이나믹 풀 할당, **팻** PAT/NAPT 포트 다중화)
> - **S·D** (변환 방향: 아웃바운드 소스 **S**NAT, 인바운드 목적지 **D**NAT)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **NAT (Network Address Translation)** |
| **정의** | RFC 1918 사설 IP(10.x·172.16.x·192.168.x)와 공인 IP를 상호 변환해 IPv4 주소 부족을 해소하고 외부 인터넷 접속을 제공하는 기술이다. |
| **키워드** | Static/Dynamic NAT, PAT(NAPT), SNAT/DNAT, Connection Tracking, STUN/TURN/ICE, NAT-T |
| **개념도** | `[사설망 192.168.1.10:1025] → [NAT 라우터(PAT: 1.2.3.4:5001)] → [공인 인터넷]` |
| **구성요소** | 1. **Static / Dynamic NAT**: 1:1 고정 매핑(서버 공개) / 공인 IP 풀(Pool) 동적 할당<br>2. **PAT(NAPT)**: 공인 IP 1개 + 포트(최대 65,535)로 다수 호스트 다중화<br>3. **SNAT / DNAT**: 아웃바운드 소스IP 변환(SNAT) / 인바운드 목적지IP 역변환(DNAT), Connection Tracking으로 세션 유지<br>4. **NAT 우회·연동**: P2P용 STUN/TURN/ICE, VoIP용 ALG, IPv6 혼재용 NAT64/DNS64 |
| **비교** | **NAT 장점**<br>- IPv4 주소 절약(1개 공인IP로 수천 대 접속), 내부망 토폴로지 비노출(보안)<br><br>**NAT 한계**<br>- P2P 인바운드 제약(Traversal 필요), IPSec ESP 무결성 충돌, SIP/RTP 페이로드 수정(ALG) 필요 |
| **차별화** | 1. **[표준 권고] IPSec NAT-T(RFC 3948)**: NAT 경유 시 ESP 헤더 변조 실패 → ESP를 UDP 4500으로 캡슐화해 통과, IPv6 전환기엔 NAT64/DNS64 병행<br>2. **[실무 패턴] 클라우드 NAT Gateway**: 프라이빗 서브넷 아웃바운드(`0.0.0.0/0→NAT GW`) 분리 및 DNAT·방화벽 ACL 쌍 관리 |
