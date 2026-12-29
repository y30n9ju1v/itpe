---
title: "ASN.1 Tag 인코딩과 BER/DER/CER 비교"
date: 2026-07-11T11:38:05+09:00
tags: ["보안", "ASN.1", "인코딩", "BER", "DER", "X.509", "서브노트"]
draft: false
past_exam_refs: ["PECS 138회 (asn1-tag-encoding)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] ASN.1 Tag 인코딩과 BER/DER/CER 비교 서브노트

> **두음 머리에 박기 🧠**
> - **T·L·V / B·D·C** (기본단위: **T**ag-**L**ength-**V**alue / 인코딩 규칙: **B**ER·**D**ER·**C**ER)
> - **1F·82·00** (Long-form Tag: 하위5bit=`11111(0x1F)` 시작 → MSB=1 계속(`82`) → MSB=0 종료(`00`), 하위7bit 연결)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **ASN.1 Tag 인코딩(Long-form Tag)과 BER·DER·CER 비교** |
| **정의** | 플랫폼 독립적 데이터 기술언어 ASN.1의 TLV 구조에서 태그번호 31 이상을 표현하는 Long-form Tag 인코딩과, X.509 인증서 등에 쓰이는 바이트 인코딩 규칙(BER·DER·CER)이다. |
| **키워드** | TLV, Long-form Tag(0x1F), BER/DER/CER, X.509, 유일성(Uniqueness), CVE-2020-0601 |
| **개념도** | `Tag 바이트: [클래스 2b][구성 1b][번호 5b] ─(5b=11111=0x1F)→ Long-form 시작`<br>`예시(태그 256): [1F] [82(MSB=1, 0000010)] [00(MSB=0, 0000000)] → 0000010_0000000 = 256` |
| **구성요소** | 1. **TLV 구조**: Tag(타입식별)·Length(길이)·Value(값) 순서의 ASN.1 기본 인코딩 단위<br>2. **Short/Long-form Tag**: 0~30은 1바이트(Short), 31 이상은 `0x1F` 시작 후 후속 바이트 MSB로 연속 표시·하위 7비트 연결(Long)<br>3. **BER(기본)**: 정형·부정형 길이 모두 허용 → 동일 값에 다수 인코딩 존재(유일성 미보장)<br>4. **DER·CER(유일)**: DER은 정형·최소바이트 강제(X.509·전자서명 필수), CER은 유일+부정형 허용(스트리밍·LDAP) |
| **비교** | **BER (기본 인코딩 규칙)**<br>- 유일성 미보장(다수 바이트열) → 서명대상 바이트 변동·서명우회 위험<br><br>**DER (구별 인코딩 규칙)**<br>- 유일성 보장(정형·최소바이트) → 동일데이터=동일바이트 → X.509 강제채택 |
| **차별화** | 1. **[표준 권고] DER 정규화 파서 강제**: 비정규 BER 인증서 거부 + Length 정수오버플로우·최대크기 제한<br>2. **[사례 연계] 파싱·검증 결함 대응**: CVE-2003-0818(ASN.1 파싱 버그)·CVE-2020-0601(CurveBall) 방지를 위해 태그 상한·곡선 파라미터 검증 |
