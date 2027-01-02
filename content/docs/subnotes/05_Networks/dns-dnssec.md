---
title: "DNS 및 DNSSEC 보안"
date: 2026-07-11T11:19:35+09:00
tags: ["네트워크", "DNS", "DNSSEC", "캐시포이즈닝", "RRSIG", "DNSKEY", "DoH", "DoT", "서브노트"]
draft: false
past_exam_refs: ["PECS 137회 (dns-security)"]
core_topic_refs: ["nw/topic12-1"]
source_status: "기출+핵토 통합"
priority: "B"
verified_at: "2027-01-02"
weight: 2
---

# [B] DNS 및 DNSSEC 보안 서브노트

> **두음 머리에 박기 🧠**
> - **DS·DNSKEY·RRSIG** — 하위 키 연결·공개키·레코드 집합 서명

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **DNS와 DNSSEC의 신뢰 사슬** |
| **정의** | DNS는 도메인 이름에 해당하는 주소와 각종 자원 레코드를 조회하는 분산 이름 서비스다. DNSSEC은 신뢰 기준점에서 이어지는 서명 검증을 통해 DNS 데이터의 출처와 무결성을 확인한다. |
| **키워드** | 재귀 질의, 권한 서버, 신뢰 기준점, DS, DNSKEY, RRSIG |
| **개념도** | `[검증기의 신뢰 기준점] → [상위 DS와 하위 DNSKEY 연결] → [응답 레코드 집합의 서명 검증]` |
| **구성요소** | 1. **DS** — 상위 존이 제공하는 하위 키의 다이제스트 등<br>2. **DNSKEY** — 서명 검증용 공개키<br>3. **RRSIG** — 레코드 집합에 대한 서명<br>4. **NSEC·NSEC3** — 레코드 부재 검증 |
| **비교** | **DNSSEC** — 데이터 출처와 무결성 확인<br>**DoT·DoH** — 클라이언트와 해석기 사이 전송 보호 |
| **차별화** | [답안 제언] DNSSEC 검증 실패와 서명되지 않은 응답 구분. 서명 만료·키 교체·검증기 시각 확인 |

**근거 자료**　[RFC 4033](https://www.rfc-editor.org/rfc/rfc4033/)
