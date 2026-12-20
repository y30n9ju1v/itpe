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
---

# 타원곡선 암호(ECC)와 양자내성암호(QKD/PQC) 서브노트

> **두음 머리에 박기 🧠**
> - **P·G·k** (ECC 이산로그문제 ECDLP 3요소: **P**=공개키, **G**=기저점, **k**=개인키 — P=kG에서 k 계산 불가능)
> - **DH·DHE·DSA** (ECC 3대 활용 알고리즘: EC**DH** 키교환, EC**DHE** 전방향비밀성 키교환, EC**DSA** 전자서명)
> - **격·해·코·다** (PQC 4대 난제 기반 분류: **격**자기반(Kyber/Dilithium), **해**시기반(SPHINCS+), **코**드기반, **다**변수기반)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **타원곡선 암호(ECC, Elliptic Curve Cryptography) 및 양자컴퓨팅 대응 암호: QKD·PQC** |
| **정의** | 타원곡선 이산로그문제(ECDLP)의 난해성을 활용해 짧은 키로 RSA 수준의 보안을 제공하는 ECC와, Shor 알고리즘으로 기존 공개키 암호가 위협받는 양자 시대에 대응하는 QKD·PQC 기술이다. |
| **키워드** | ECDLP, ECDHE, ECDSA, secp256k1, Shor 알고리즘, BB84, ML-KEM/ML-DSA/SLH-DSA(NIST FIPS 203/204/205), FIPS 140-3(암호모듈 Level 1~4) |
| **개념도** | **[ 공개키 암호의 양자컴퓨팅 대응 ]**<br>`[ RSA/ECC ] ──대규모 내결함성 양자컴퓨터·Shor 위협──➔ [ 전환 필요 ]`<br>`[ QKD ] 양자채널+인증된 고전채널 → 키분배·오류율 검증`<br>`[ PQC ] 기존 디지털 시스템에 알고리즘 통합 → KEM·전자서명` |
| **구성요소** | 1. **ECC 기반**: 유한체 타원곡선 점 연산·ECDLP(P=kG에서 k 계산 난해)<br>2. **키 효율**: 128비트 보안강도 기준 RSA 3072비트 vs ECC 256비트<br>3. **ECC 알고리즘**: ECDH/ECDHE 키합의·ECDSA/EdDSA 서명<br>4. **QKD(BB84)**: 기저대조·오류율 추정 → 임계치 초과 시 키 폐기, 인증된 고전채널·구현 안전성 필수<br>5. **PQC NIST 표준**: FIPS 203 ML-KEM(키 캡슐화) / 204 ML-DSA·205 SLH-DSA(전자서명)<br>6. **FIPS 140-3**: 암호모듈 보안 요구사항 Level 1~4, 알고리즘 표준과 구분 |
| **비교** | **QKD**<br>- 근거: 양자상태 측정 교란 → 오류율 통계검증<br>- 전제: 인증된 고전채널·장치 보안·키 후처리<br>- 제약: 광채널·거리·장비·운영비<br><br>**PQC**<br>- 근거: 격자·해시 등 계산 난제<br>- 장점: 기존 디지털망·프로토콜에 통합 가능<br>- 제약: 키/서명 크기·성능·프로토콜/모듈 교체·상호운용성 검증 |
| **차별화** | **양자컴퓨팅 시대 대비 암호 전환(Crypto Agility) 로드맵**<br>1. **[표준·공식 권고] 하이브리드 전환**: TLS 1.3 ECDHE에 ML-KEM(Kyber, FIPS 203) 병행 적용 → PQC 미성숙 리스크 헤지하며 점진 전환<br>2. **[답안 제언] QKD/PQC 이원화**: 금융·국방 핵심망은 QKD 전용회선, 일반 인터넷은 저비용 PQC SW교체 → 계층적 전환<br>3. **[표준·공식 권고] 선제적 데이터 보호(Harvest Now, Decrypt Later 대응)**: 현재 ECC/RSA 암호화된 장기보존 민감데이터가 향후 양자컴퓨터로 복호화될 위험 → 장기보존 데이터부터 우선 PQC 재암호화 |
