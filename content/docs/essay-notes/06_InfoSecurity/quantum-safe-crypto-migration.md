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

## 1. 답안 개요

**정의**: 양자안전 암호(Quantum-Safe Cryptography) 전환은 대규모 양자컴퓨터 출현 시 붕괴되는 공개키 암호(RSA·ECC·DH)를 양자내성암호(PQC: NIST FIPS 203/204/205, KpqC)와 양자암호통신(QKD)으로 대체하고, 언제든 알고리즘을 신속 교체할 수 있는 **암호 민첩성(Crypto Agility)** 체계를 구축하는 중장기 보안 전환 전략이다.

**핵심 논지**: 현재 암호문을 수집해 미래 양자컴퓨터로 해독하는 **HNDL(Harvest Now, Decrypt Later)** 공격은 이미 진행 중이므로, 장기 기밀 데이터 보호를 위해 **① 암호 자산 인벤토리(CBOM) 식별 → ② 하이브리드 전환(고전 ECC + ML-KEM) → ③ FIPS 140-3·KpqC 정합성 및 MTU/인증서 팽창 최적화**의 단계적 이행이 필수다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | Shor/Grover 위협과 HNDL(선 수집 후 해독) 시급성 | 0.4p |
| II. PQC 표준(FIPS 203/204/205 · KpqC) 및 QKD 비교 | 격자/해시 기반 PQC, FIPS 140-3 암호모듈, QKD(BB84)와의 보완 관계 | 0.9p |
| III. 암호 민첩성 · 하이브리드 전환 로드맵 | CBOM 인벤토리, 4단계 전환, 하이브리드 TLS 1.3(X25519+ML-KEM-768) | 0.8p |
| IV. 실무 쟁점 및 개선방안 | 키·서명·인증서 크기 증가(MTU 단편화), 성능·호환성·하드웨어 제약 | 0.7p |
| V. 결론 | 공공·금융 장기 기밀 보호 우선 전환 제언 | 0.2p |

## 3. 핵심 도식

```text
[양자안전 암호 전환 로드맵 및 하이브리드 TLS 1.3 구조]

  Phase 1: 식별(Discovery)   Phase 2: 준비(Readiness)   Phase 3: 하이브리드 전환    Phase 4: 전면 PQC
  • CBOM(암호자산명세서)     • 암호 민첩성 아키텍처     • 고전+PQC 이중 적용        • 레거시 RSA/ECC 폐기
  • RSA/ECC·수명 장기 데이터  • 우선순위(HNDL 고위험)    • X25519 + ML-KEM-768      • FIPS 203/204/205
  • KCMVP/FIPS 140-3 점검   • 테스트베드(MTU 검증)     • ECDSA + ML-DSA           • KpqC 상용 전면 적용

  [하이브리드 TLS 1.3 키 교환 예시]
  Client ──(KeyShare: X25519 [32B] + ML-KEM-768 공개키 [1,184B])──► Server
  Client ◄──(X25519 [32B] + ML-KEM-768 암호문 [1,088B])────────────── Server
  ▶ 결합 공유비밀 = KDF(SS_X25519 || SS_ML-KEM)  ※ 둘 중 하나만 안전해도 전체 안전!
```

## 4. 상세 전개

### 4.1 양자 알고리즘 위협: Shor vs Grover

| 알고리즘 | 영향 대상 암호 | 복잡도 변화 | 대응 방안 |
| :--- | :--- | :--- | :--- |
| **Shor 알고리즘** | **공개키 암호** (RSA, ECC, ECDH, DSA) | 지수 시간 → **다항 시간(완전 붕괴)** | **PQC(FIPS 203/204/205, KpqC)** 전면 교체 |
| **Grover 알고리즘** | **대칭키·해시** (AES, SHA-2) | 전수 탐색 `O(2ⁿ)` → **`O(2^(n/2))`** (제곱근 단축) | **키·출력 길이 2배 상향** (AES-128→**AES-256**, SHA-256→SHA-384/512) |

### 4.2 NIST PQC 확정 표준(FIPS 203/204/205) · KpqC · FIPS 140-3

| 표준 | 구 명칭 | 용도 | 수학적 기반 | 대표 크기 (보안강도 Lv3 기준) |
| :--- | :--- | :--- | :--- | :--- |
| **FIPS 203** | **ML-KEM** (Kyber) | **키 캡슐화(KEM)** | 격자 (Module-LWE) | 공개키 1,184B / 암호문 1,088B |
| **FIPS 204** | **ML-DSA** (Dilithium) | **전자서명(일반)** | 격자 (Module-LWE/SIS) | 공개키 1,952B / 서명 **3,309B** |
| **FIPS 205** | **SLH-DSA** (SPHINCS+) | **전자서명(보수적 백업)** | **해시 기반** (무상태) | 공개키 48B / 서명 **16~49KB** |
| **KpqC** (국내) | HAETAE, AIMer, NTRU+, SMAUG-T | 국내 독자 PQC 공모·표준화 | 격자·MPC-in-the-Head | 국가·공공 KCMVP 연계 전환 추진 |

- **FIPS 140-3**: ISO/IEC 19790 기반 암호모듈 검증 국제표준(Level 1~4). PQC 알고리즘 탑재 시 물리적·부채널 보안성(전력·타이밍 분석 방어)과 **자체 무결성 테스트** 검증 필수.
- **PQC vs QKD(양자키분배, BB84)**: **PQC**는 소프트웨어/범용 HW 기반으로 인터넷 전 구간 확장 가능(인증·서명 포함). **QKD**는 물리적 광자 기반 키 분배로 도청 탐지가 가능하나 **전용 광섬유·거리 제한·중계기 신뢰 문제**가 있어 백본 핵심 구간 보조 수단으로 적합.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **키·서명·인증서 크기 폭증(MTU 초과)** | RSA-2048 서명(256B) 대비 ML-DSA(3.3KB), SLH-DSA(17KB+)로 TLS/DNS/IPsec 단편화 | **TCP 폴백/QUIC 조정**, 인증서 체인 압축, 서명은 **ML-DSA 우선**·장기 루트CA만 SLH-DSA |
| **임베디드/IoT 메모리·성능 제약** | 구형 MCU·스마트카드에서 격자 다항식 연산·큰 RAM 부족 | 하드웨어 가속(NTT 가속기/TPM), 경량 KpqC/FIPS 203(ML-KEM-512) 선별 적용 |
| **PQC 신규 수학적 취약점 우려** | SIKE 등 후보군 붕괴 사례처럼 격자 기반도 장기 안전성 완전 보장 불가 | **하이브리드 암호(고전+PQC)** 병행, **FIPS 205(해시 기반)** 백업 및 **암호 민첩성** 유지 |
| **레거시 하드코딩 암호 자산 파악 난해** | 소스·설정·서드파티 바이너리 내 RSA/SHA-1 산재 | **CBOM(Cryptographic BOM)** 자동 스캐닝 도구 도입, 조달 RFP에 PQC/암호민첩성 요건 반영 |

## 6. 답안 차별화 포인트

- **정량 크기 비교로 네트워크 영향 논증**: `ECDSA P-256 서명(64B) vs ML-DSA-65(3,309B, 약 52배!)`·`X25519(32B) vs ML-KEM-768(1,184B, 약 37배)` 수치를 인용해 왜 **Ethernet MTU 1,500B 초과·핸드셰이크 패킷 증가**가 실무 전환 최대 걸림돌인지 설명한다.
- **Mosca 부등식(Mosca's Theorem) 도입**: `X(데이터 기밀 유지기간) + Y(암호 전환 소요기간) > Z(양자컴퓨터 출현 시점)` 공식을 제시해 10년 이상 보관되는 의료·금융·국방 데이터가 **지금 당장 전환 대상(HNDL)**임을 논리적으로 입증한다.
- **FIPS 203/204/205 + 국내 KpqC·KCMVP 이중 정합성**: 글로벌 서비스는 NIST FIPS 203~205/140-3, 국내 공공망은 **KpqC·KCMVP** 전환 일정과 연계한 현실적 듀얼 로드맵을 제시한다.

## 7. 결론

양자안전 암호 전환은 단순 알고리즘 교체가 아니라 HNDL 위험에 선제 대응하는 **암호 민첩성(Crypto Agility) 아키텍처 혁신**이다. CBOM 기반 암호 자산 가시화를 즉시 착수하고, 고전+PQC 하이브리드 전환과 FIPS 203/204/205·KpqC 이중 대응을 추진하는 한편, 인증서 팽창 및 MTU 단편화를 검증해 무중단 전환을 달성해야 한다.

## 연계 서브노트

- [타원곡선 암호(ECC)와 양자내성암호(QKD/PQC)]({{< relref "/docs/subnotes/06_InfoSecurity/ecc-pqc-quantum-cryptography" >}})
- [PKI 및 전자서명 메커니즘]({{< relref "/docs/subnotes/06_InfoSecurity/pki-digital-signature" >}})
