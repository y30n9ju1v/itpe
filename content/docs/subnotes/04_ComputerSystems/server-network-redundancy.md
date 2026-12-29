---
title: "서버·네트워크 이중화 실무 (L4/SW/공공망 사례)"
date: 2026-07-11T11:37:56+09:00
tags: ["컴퓨터시스템", "인프라아키텍처", "서버이중화", "L4스위치", "백업복구", "BCP", "서브노트"]
draft: false
past_exam_refs: ["PECS 138회 (public-network-backup-recovery)", "PECS 135회 (server-redundancy)", "PECS 140회 (five-nines-availability)", "PEIM 140회 (rto-rpo)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 서버·네트워크 이중화 실무 (L4/SW/공공망 사례) 서브노트

> **두음 머리에 박기 🧠**
> - **RR·LC·IP·WRR** (L4 알고리즘: **R**ound **R**obin·**L**east **C**onnection·**IP** Hash·**W**eighted RR)
> - **인·백·이 / 3·2·1** (공공망 3축: **인**프라·**백**업·**이**중화 / 백업: **3**사본·**2**매체·**1**원격)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **서버·네트워크 이중화(L4/SW) 및 공공망 백업복구 실무** |
| **정의** | 단일 서버 장애를 차단하는 L4 스위치·SW 기반 **서버 이중화**와, 화재·정전 등 공공망 장애에 대비한 **인프라·백업복구·이중화** 대응 체계이다. |
| **키워드** | VIP/Health Check, HAProxy/Keepalived(VRRP), 로드밸런싱, RTO/RPO, 3-2-1, N+1 |
| **개념도** | `[L4] 클라이언트 → L4(VIP·Health Check) → 서버 1·2·3 (장애 자동 제외)`<br>`[SW] HAProxy1(Master, VIP) ◀─VRRP(Keepalived)─▶ HAProxy2(Backup, VIP 이관)` |
| **구성요소** | 1. **L4 스위치**: VIP(단일 진입), Health Check(장애 제외), 세션 유지(IP/Cookie), 알고리즘(RR·LC·IP Hash·WRR)<br>2. **SW 이중화**: HAProxy·Nginx(오픈소스 LB), Keepalived(VRRP VIP 이관), Pacemaker/Corosync<br>3. **공공망 인프라**: BMS 배터리 상시 모니터링, 절연저항 점검, 온도경보·자동소화 화재 예방<br>4. **백업·이중화**: RTO/RPO 기준, 삼중 전원(한전+발전기+UPS), 3-2-1 백업, N+1·지리적 이중화(기관별 재해권 분리) |
| **비교** | **L4 스위치 이중화**: 고가·전용HW 고속처리 / 유연성↓(펌웨어) / 대규모 온프레미스<br><br>**SW 기반 이중화**: 저가(오픈소스)·CPU 처리 / 유연성↑(코드·자동화) / 클라우드·컨테이너 |
| **차별화** | 1. **[실무 패턴] RTO/RPO 역산 설계**: 목표 복구수준에 맞춰 L4 vs SW, Active-Active vs Standby 최소비용 역산<br>2. **[표준·권고] 공공망 SPOF 차단**: BMS+삼중전원+지리적 이중화 표준화, 3-2-1 백업과 연 1회 DR 실전훈련 병행 |
