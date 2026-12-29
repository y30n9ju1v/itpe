---
title: "타원곡선 암호(ECC)와 양자내성암호(QKD/PQC)"
date: 2026-07-11T11:38:05+09:00
tags: ["보안", "ECC", "타원곡선암호", "양자암호", "QKD", "PQC", "공개키암호", "서브노트"]
draft: false
past_exam_refs: ["PEIM 136회 (ecc-elliptic-curve-cryptography)", "PEIM 135회 (quantum-cryptography-qkd-pqc)"]
core_topic_refs: ["security/topic7-2", "security/topic7-3"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-19"
weight: 1
---

# [A] 타원곡선 암호(ECC)와 양자내성암호(QKD/PQC) 서브노트

> **두음 머리에 박기 🧠**
> - **P·G·k / DH·DHE·DSA** (ECDLP: `P=kG`에서 `k` 산출 불가 / ECC 활용: EC**DH**·EC**DHE**·EC**DSA**)
> - **격·해·코·다** (PQC 4대 난제: **격**자(ML-KEM/ML-DSA)·**해**시(SLH-DSA)·**코**드·**다**변수)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **타원곡선 암호(ECC) 및 양자내성암호(QKD·PQC)** |
| **정의** | 타원곡선 이산로그문제(ECDLP)로 짧은 키에서 RSA급 보안을 내는 ECC와, Shor 알고리즘 위협에 대응하는 물리 기반 QKD·수학 난제 기반 PQC 기술이다. |
| **키워드** | ECDLP(P=kG), ECDHE/ECDSA, Shor 알고리즘, BB84, FIPS 203/204/205(ML-KEM/ML-DSA/SLH-DSA), FIPS 140-3 |
| **개념도** | `[ RSA/ECC ] ─Shor 양자위협→ [ 전환 ]`<br>`QKD(양자채널+인증 고전채널→키분배) ｜ PQC(기존망 통합→KEM·전자서명)` |
| **구성요소** | 1. **ECC·키 효율**: `P=kG`(ECDLP) 기반, 128비트 보안강도 기준 RSA 3072b vs ECC 256b (ECDHE·ECDSA·EdDSA)<br>2. **QKD(BB84)**: 양자상태 측정 교란·기저대조로 오류율 검증(임계 초과 시 키 폐기), 인증된 고전채널 필수<br>3. **PQC NIST 표준**: FIPS 203 **ML-KEM**(키캡슐화) · FIPS 204 **ML-DSA** · FIPS 205 **SLH-DSA**(전자서명)<br>4. **FIPS 140-3**: 암호모듈 보안 요구사항(Level 1~4)으로 알고리즘 표준과 구분 |
| **비교** | **QKD (양자키분배)**<br>- 양자물리 교란 탐지 → 광채널·거리·전용장비 제약, 인증 고전채널 전제<br><br>**PQC (양자내성암호)**<br>- 격자·해시 계산 난제 → 기존 디지털망 SW 통합 가능, 키·서명 크기·상호운용성 과제 |
| **차별화** | 1. **[표준 권고] 하이브리드 전환 + HNDL 선제대응**: TLS 1.3 ECDHE+ML-KEM 병행 및 장기보존 데이터 우선 재암호화<br>2. **[답안 제언] QKD/PQC 이원화**: 국방·금융 핵심망은 QKD 전용회선, 일반 인터넷망은 PQC SW 교체로 계층 전환 |
