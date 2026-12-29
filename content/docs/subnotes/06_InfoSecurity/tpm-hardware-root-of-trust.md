---
title: "TPM (Trusted Platform Module)"
date: 2026-12-13T22:25:00+09:00
tags: ["정보보안", "TPM", "신뢰근간", "SecureBoot", "PCR", "하드웨어보안", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: []
source_status: "표준·기본서 보강"
priority: "C"
verified_at: "2026-12-13"
weight: 3
---

# [C] TPM (Trusted Platform Module) 서브노트

> **두음 머리에 박기 🧠**
> - **EK·SRK·PCR** (TPM 3대 핵심요소: 고유 보증키 **EK**, 저장루트키 **SRK**, 무결성 측정 **PCR**)
> - **부·암·증** (TPM 3대 기능: 보안 **부**팅 무결성 검증, 디스크 **암**호화 키 보호, 원격 플랫폼 **증**명)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **TPM (Trusted Platform Module)** |
| **정의** | 메인보드에 탑재되는 전용 암호화 보안 칩으로, 하드웨어 기반 신뢰 근간(Root of Trust)을 제공해 암호 키를 안전하게 생성·저장하고 부팅 과정의 펌웨어·OS 무결성을 검증하는 국제표준 보안 모듈(ISO/IEC 11889)이다. |
| **키워드** | TPM 2.0, Root of Trust, EK/SRK, PCR(Platform Configuration Register), Secure Boot, BitLocker, 원격 증명 |
| **개념도** | `[전원 ON]` → `[BIOS/UEFI 해시 측정 → PCR 저장]` → `[OS 로더 검증(Measured Boot)]` → `[PCR 일치 시 디스크 키(BitLocker) 해제]` |
| **구성요소** | 1. **하드웨어 신뢰 근간(RoT)**: 난수생성기·암호엔진·비휘발성 메모리를 칩 내부에 내장해 SW 공격으로부터 키 격리<br>2. **핵심 키 계층**: EK(제조사 내장 고유 보증키), SRK(저장 루트 키), AIK(원격 증명용 키)<br>3. **PCR 기반 무결성 측정**: 부팅 각 단계(BIOS→부트로더→OS)의 해시값을 PCR에 누적 기록(변조 시 키 해제 거부)<br>4. **활용 사례**: Windows BitLocker 디스크 암호화, Secure Boot, 클라우드 기밀 컴퓨팅(vTPM) 원격 증명 |
| **비교** | **TPM (신뢰 플랫폼 모듈)**<br>- 목적/대상: PC·서버 엔드포인트 플랫폼 무결성 검증 및 로컬 키 보호(저비용)<br><br>**HSM (하드웨어 보안 모듈)**<br>- 목적/대상: 금융·CA 등 엔터프라이즈 대용량 고속 암호 연산·키 수명주기 관리(FIPS 140-3 고가) |
| **차별화** | 1. **[표준·공식 권고] 제로트러스트 기기 신뢰**: TPM 원격 증명(Remote Attestation)으로 단말 무결성을 검증한 뒤에만 사내 자원 접근 허용<br>2. **[표준·공식 권고] TPM 2.0 발전**: SHA-1 의존 탈피(SHA-256/ECC 지원) 및 다중 암호 알고리즘 민첩성(Crypto Agility) 확보 |
