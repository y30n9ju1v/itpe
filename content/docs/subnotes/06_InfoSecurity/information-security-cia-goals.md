---
title: "정보보안 3대 목적과 위협 공격 (CIA 트라이어드)"
date: 2026-07-12T15:26:34+09:00
tags: ["정보보안", "CIA", "기밀성", "무결성", "가용성", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: ["security/topic1-1"]
source_status: "핵토 기반"
priority: "B"
verified_at: "2026-12-13"
weight: 2
---

# [B] 정보보안 3대 목적과 위협 공격 (CIA 트라이어드) 서브노트

> **두음 머리에 박기 🧠**
> - **기·무·가** (정보보안 3대 목적: **기**밀성 Confidentiality, **무**결성 Integrity, **가**용성 Availability)
> - **누·니·푸·가** (기밀성을 위협하는 공격: 스**누**핑 Snooping, 스**니**핑 Sniffing, 스**푸**핑 Spoofing, **가**로채기 Interception)
> - **변·위·가·재·부** (무결성을 위협하는 공격: **변**경 Modification, **위**조 Fabrication, **가**장 Masquerading, **재**연 Replaying, **부**인 Repudiation)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **정보보안 3대 목적 (CIA Triad: Confidentiality, Integrity, Availability)** |
| **정의** | 인가되지 않은 접근·사용·폭로·수정·파괴로부터 정보와 정보시스템을 보호해 기밀성·무결성·가용성(CIA)을 확보하는 활동이다. 각 목적은 스니핑·스푸핑·변조·DoS 등 고유한 공격 유형의 위협을 받는다. |
| **키워드** | 기밀성, 무결성, 가용성, 스니핑/스푸핑, DoS/DDoS |
| **개념도** | `              기밀성(Confidentiality)`<br>`                    △`<br>`                   / \`<br>`                  /   \`<br>`                 /     \`<br>`    무결성 ——— ◎ ——— 가용성`<br>`  (Integrity)   정보   (Availability)`<br>`               시스템` |
| **구성요소** | 1. 기밀성(Confidentiality): 비인가 노출 방지 (암호화·접근제어·인증) — 위협: 스누핑·스니핑·스푸핑·가로채기<br>2. 무결성(Integrity): 비인가 변경 방지 (해시함수·디지털서명·MDC) — 위협: 변경·위조·가장·재연·부인<br>3. 가용성(Availability): 인가 사용자의 정상 접근 보장 (이중화·BCP·DRS·Anti-DDoS) — 위협: DoS·DDoS |
| **비교** | **기밀성 위협 공격**<br>- 스누핑: 네트워크상 정보·화면·데이터 몰래 열람/획득 (무선랜 도청, 어깨너머 훔쳐보기 등; ※스위치의 IGMP/DHCP Snooping은 정상 최적화·보안 기능으로 공격이 아님)<br>- 스니핑: 패킷·정보 훔쳐보기 (Switch Jamming, ARP/ICMP Redirect, 트래픽분석)<br>- 스푸핑: TCP/IP 구조결함 이용해 송신자·경로 위장 (ARP/IP/DNS 스푸핑)<br>- 가로채기: 전송 중 데이터·세션 탈취 (MITM, 세션 하이재킹 등; ※SQLi/XSS는 각각 인젝션·스크립트 삽입 공격)<br><br>**무결성 위협 공격**<br>- 변경: 차단·접근 후 이득되는 정보로 변경 (악성코드·바이러스·웜·랜섬웨어)<br>- 위조: 발신 근원지·데이터 허위 생성 (파밍, 가짜 메시지)<br>- 가장: 인증정보 탈취 후 사용자·은행사이트 사칭 (피싱, 스피어피싱)<br>- 재연: 메시지 사본 획득 후 재전송 (재생공격)<br>- 부인: 송/수신자가 메시지 전송·수신 사실 자체를 부인 (전자서명·감사로그 부재 시 발생; ※MITM은 가로채기·도청/변조 공격)<br><br>**가용성 위협 공격**<br>- DoS: 서버 리소스 독점 → 시스템 파괴·사용불가 (Ping of Death, Land Attack, Slowloris, Smurf)<br>- DDoS: 다중 공격자 분산배치로 트래픽 급증 (SYN/UDP/ICMP Flooding) |
| **차별화** | **CIA 목적별 대응방안 및 정보보안 전략 로드맵**<br>1. **[표준·공식 권고] 기밀성 대응**: 사용자인증(생체·토큰·2FA), 암호화(대칭/공개키, SSH, VPN, PGP, S/MIME), 접근제어(SAC·NAC·MAC·DAC·RBAC, 방화벽, 망분리)<br>2. **[표준·공식 권고] 무결성 대응**: 무결성검증(해시·MDC), 메시지인증(MAC·HMAC), 디지털서명(부인방지·PKI), 암호알고리즘(SHA-2·AES·SEED)<br>3. **[일반적 실무 패턴] 가용성 대응**: Anti-DDoS, Fault Tolerance(RAID·Replication), High Availability(Fail-Over·Clustering), 백업, DRS(RPO/RTO), BCP(BIA·MTPD)<br>4. **[표준·공식 권고] 기업 전략**: IT/정보보호 거버넌스 구축, 보안조직·컴플라이언스·통합보안관리, 24×365 모니터링, ISMS-P 획득으로 체계적 대응 |
