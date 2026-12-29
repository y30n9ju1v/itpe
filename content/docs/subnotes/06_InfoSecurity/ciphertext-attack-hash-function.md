---
title: "암호문 공격 4유형 및 해시함수·Rainbow Table 방어"
date: 2026-07-11T11:38:05+09:00
tags: ["보안", "암호분석", "암호문공격", "해시함수", "레인보우테이블", "솔트", "서브노트"]
draft: false
past_exam_refs: ["PEIM 137회 (ciphertext-attack)", "PEIM 138회 (hash-function-rainbow-table)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 암호문 공격 4유형 및 해시함수·Rainbow Table 방어 서브노트

> **두음 머리에 박기 🧠**
> - **COA·KPA·CPA·CCA** (암호문 공격 강도순: 암호문단독 → 기지평문 → 선택평문 → 선택암호문)
> - **역·제·충 / b·P·s·A** (해시 3특성: **역**상·**제**2역상·**충**돌저항 / 스트레칭: **b**crypt·**P**BKDF2·**s**crypt·**A**rgon2)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **암호문 공격 4유형(COA·KPA·CPA·CCA) 및 해시·Rainbow Table 방어** |
| **정의** | 공격자 정보 수준별 암호문 공격 4유형과, 단방향 해시함수를 노리는 Rainbow Table 공격을 Salt·Key Stretching으로 방어하는 기법이다. |
| **키워드** | COA/KPA/CPA/CCA, IND-CCA2, Rainbow Table, Salt, Key Stretching(Argon2), 충돌저항성 |
| **개념도** | `PW + Salt ─→ [ Hash 반복(Key Stretching) ] ─→ 저장 {Salt, Hash} (Rainbow Table 무력화)`<br>`강도순: COA(암호문) < KPA(평문쌍) < CPA(암호오라클) < CCA(복호오라클·패딩오라클)` |
| **구성요소** | 1. **암호문 공격**: COA(빈도분석)·KPA(에니그마)·CPA(IND-CPA)·CCA(CBC 패딩오라클, IND-CCA2 목표)<br>2. **해시 3특성**: 역상저항성(단방향) < 제2역상저항성 < 충돌저항성(임의 x≠x', H(x)=H(x') 불가)<br>3. **Rainbow Table**: 해시-환원함수(Reduction Function) 체인으로 저장공간 절약한 사전계산 테이블<br>4. **Salt·Stretching**: Salt(동일 PW→다른 해시) + Key Stretching(bcrypt·PBKDF2·scrypt·Argon2) |
| **비교** | **암호문 공격**: 알고리즘·키의 수학적 안전성 공격 → IND-CCA2·AEAD로 방어<br>**Rainbow Table**: 사전계산 기반 해시 PW 역추적 → Salt + Key Stretching으로 방어 |
| **차별화** | 1. **[표준 권고] IND-CCA2 인증암호(AEAD)**: RSA-OAEP·AES-GCM 채택으로 패딩오라클 등 CCA 차단<br>2. **[실무 패턴] Argon2 + SHA-256/SHA-3**: 메모리집약 Argon2로 GPU 크래킹 방어, MD5/SHA-1 배제 |
