---
title: "양자안전 암호 전환 전략"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "PQC_FIPS203_204_205", "FIPS140_3_KpqC", "Shor_Grover", "암호민첩성"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/ecc-pqc-quantum-cryptography", "/docs/subnotes/06_InfoSecurity/pki-digital-signature"]
---

# 양자안전 암호 전환 전략

> **출제 포인트**: 양자컴퓨터 위협(Shor vs Grover)과 HNDL 공격에 대응하여, NIST PQC 표준(FIPS 203·204·205), FIPS 140-3, KpqC 국내 표준, 하이브리드 암호 적용 및 암호 민첩성(Crypto Agility) 기반 전환 전략과 키·인증서 크기 증가 쟁점을 논하라.

## 1. 개요 및 3페이지 목차

- **정의**: 양자컴퓨터로 붕괴되는 공개키 암호(RSA·ECC)를 PQC(NIST FIPS 203/204/205·KpqC)와 QKD로 대체하고, 알고리즘을 신속 교체하는 **암호 민첩성(Crypto Agility)** 전환 전략.
- **핵심 논지**: **HNDL** 위협이 이미 진행 중이므로 `CBOM 식별 → 하이브리드(ECC+ML-KEM) 전환 → FIPS 140-3·KpqC 정합 및 MTU 팽창 최적화`의 단계적 이행이 필수임.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | Shor/Grover 위협과 HNDL 시급성 | 0.4p |
| II. PQC·FIPS 140-3·QKD | FIPS 203/204/205, KpqC, FIPS 140-3, QKD 비교 | 0.9p |
| III. 암호민첩성·하이브리드 | CBOM, 4단계 로드맵, 하이브리드 TLS 1.3 | 0.8p |
| IV. 쟁점과 개선방안 | 키·서명 팽창(MTU), 임베디드·취약점·CBOM | 0.7p |
| V. 결론 | 장기 기밀 우선 전환 제언 | 0.2p |

## 2. 핵심 도식

```text
[4단계] ① CBOM 식별(HNDL) → ② 암호민첩성·MTU 검증 → ③ 하이브리드(고전+PQC) → ④ 전면 PQC
[하이브리드 TLS 1.3] Client ─(X25519[32B]+ML-KEM-768 PK[1,184B])─► Server
                     Client ◄─(X25519[32B]+ML-KEM-768 CT[1,088B])── Server
                     ▶ 공유비밀 = KDF(SS_X25519 || SS_ML-KEM) (하나만 안전해도 안전)
```

## 3. 핵심 전개

### 3.1 Shor vs Grover 및 PQC vs QKD

- **Shor**: 공개키(RSA·ECC·DH) 다항시간 붕괴 → **PQC** 전면 교체.
- **Grover**: 대칭키·해시 `O(2ⁿ)→O(2^(n/2))` 단축 → 키·출력 2배(**AES-256**, **SHA-384/512**).
- **PQC vs QKD(BB84)**: PQC는 기존망 SW 통합·서명 가능 / QKD는 전용 광섬유·거리 제약으로 백본 핵심구간 보조.

### 3.2 NIST PQC(FIPS 203/204/205) · KpqC · FIPS 140-3

| 표준 | 알고리즘 | 용도 / 기반 | 크기 (Lv3) |
| :--- | :--- | :--- | :--- |
| **FIPS 203** | **ML-KEM**(Kyber) | 키 캡슐화 / 격자(MLWE) | PK 1,184B / CT 1,088B |
| **FIPS 204** | **ML-DSA**(Dilithium) | 전자서명 / 격자(MLWE/SIS) | PK 1,952B / 서명 **3,309B** |
| **FIPS 205** | **SLH-DSA**(SPHINCS+) | 서명 백업 / **해시(무상태)** | PK 48B / 서명 **16~49KB** |
| **KpqC/140-3** | HAETAE·AIMer·NTRU+·SMAUG-T | 국내 KCMVP / 암호모듈 부채널·무결성(Lv1~4) | 듀얼 정합 |

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **키·서명 팽창(MTU 초과)** | ECDSA(64B) 대비 ML-DSA(3.3KB·52배) 단편화 | **TCP/QUIC 조정**, 체인 압축, 루트CA만 SLH-DSA |
| **임베디드·수학 취약점** | 구형 MCU RAM 부족, 격자 미발견 취약점 우려 | NTT HW가속·ML-KEM-512 + **하이브리드·FIPS 205 백업** |
| **암호자산 가시성 부재** | 소스·바이너리 내 레거시 RSA/SHA-1 산재 | **CBOM** 자동 스캐닝 + RFP 암호민첩성 요건화 |

## 5. 차별화 및 결론

- **차별화**: ① 정량 비교(`X25519 32B vs ML-KEM 1,184B`, `ECDSA 64B vs ML-DSA 3,309B`)로 MTU 1,500B 초과 논증 ② **Mosca 부등식(`X+Y>Z`)**으로 장기 기밀 즉각 전환 입증 ③ FIPS 203~205/140-3 + 국내 KpqC·KCMVP 듀얼 로드맵.
- **결론**: CBOM 가시화 착수, 하이브리드 전환과 암호 민첩성 아키텍처로 HNDL 위협에 선제 대응해야 한다.

## 연계 서브노트

- [타원곡선 암호(ECC)와 양자내성암호(QKD/PQC)]({{< relref "/docs/subnotes/06_InfoSecurity/ecc-pqc-quantum-cryptography" >}})
- [PKI 및 전자서명 메커니즘]({{< relref "/docs/subnotes/06_InfoSecurity/pki-digital-signature" >}})
