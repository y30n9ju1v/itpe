---
title: "개인정보 거버넌스·PIA·PET"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "개인정보보호법", "ISO27701_2025", "ISMS_P_101", "PET_FHE_ZKP"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/privacy-governance-pbd-pia-iso", "/docs/subnotes/06_InfoSecurity/pet-privacy-enhancing-technology", "/docs/subnotes/06_InfoSecurity/pseudonymization-data-safe-zone"]
---

# 개인정보 거버넌스·PIA·PET

> **출제 포인트**: 개인정보보호법(제33조 영향평가·가명정보 특례·전송요구권), ISO/IEC 27701:2025 독립표준화 및 ISMS-P(101개 항목) 거버넌스, 익명화 모델(k·l·t)과 PET(FHE·SMPC·ZKP·차분프라이버시), 데이터안심구역·결합전문기관을 통합 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: **PbD**·개인정보보호법(§33 PIA·가명정보·전송요구권)·표준(ISO 27701:2025·ISMS-P 101개)에 **PET**·결합전문기관·데이터안심구역을 결합한 체계.
- **핵심 논지**: AI·마이데이터 시대에는 `법·표준 거버넌스(PIA·ISO 27701:2025·ISMS-P) + PET(k/l/t·FHE·SMPC·ZKP·DP) + 안전공간(결합전문기관·데이터안심구역)` 삼위일체가 필수임.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | AI·데이터 경제와 PbD 기반 보호·활용 균형 | 0.4p |
| II. 법령·표준 거버넌스 | 개보법(§33 PIA·가명·전송), ISO 27701:2025, ISMS-P(101개) | 0.8p |
| III. 익명화·PET·안전공간 | k/l/t, FHE(CKKS/BGV)·SMPC·ZKP·DP, 결합·안심구역 | 0.9p |
| IV. 쟁점과 개선방안 | AI 재식별, FHE/SMPC 병목, 중복감사·전송 API 보안 | 0.7p |
| V. 결론 | 보호-활용 선순환 거버넌스 제언 | 0.2p |

## 2. 핵심 도식

```text
[거버넌스] 개보법(§33 PIA · 가명정보 · 전송요구권) · ISO/IEC 27701:2025(Standalone) · ISMS-P(101개)
  ├── 통계 비식별: 가명처리 · k-익명성(연결) → l-다양성(동질성) → t-근접성(쏠림·EMD)
  ├── 암호 PET  : FHE(CKKS/BGV·BFV) · SMPC(다자간) · ZKP(영지식) · DP(ε 노이즈)
  └── 안전 공간  : 결합전문기관(결합키 분리·적정성심사) · 데이터안심구역(원본 반출금지)
```

## 3. 핵심 전개

### 3.1 법령 및 국제·국내 표준

- **개인정보보호법**: **§33 PIA**(공공 민감·고유 5만, 연계 50만, 일반 100만↑ 의무), **§28조의2~7 가명정보**(통계·연구·공익 동의 없이 처리, 추가정보 분리), **§35조의2 전송요구권**(전산업 마이데이터).
- **표준·인증**: **ISO/IEC 27701:2025**(독립 Standalone PIMS 개정), **ISMS-P**(관리 16+보호 64+개인정보 21 = **101개**).

### 3.2 익명화(k·l·t) · PET · 안전 활용 공간

| 분류 | 핵심 원리 | 용도 / 제약 |
| :--- | :--- | :--- |
| **k / l / t 모델** | QI k개↑(연결) → 민감 l종↑(동질성) → 분포차 ≤t(쏠림) | 강화 시 유용성 저하 |
| **FHE (동형암호)** | 암호문 직접연산: **CKKS(실수·AI)** vs **BGV/BFV(정수·통계)** | 연산 폭증 → GPU 가속 |
| **SMPC/ZKP/DP** | 비밀분산 공동계산 · 값 비공개 증명 · ε 노이즈 주입 | 통신부하·정확도 저하 |
| **결합·안심구역** | KISA 결합키 분리→적정성심사 / 미개방 원본 격리·결과만 반출 | 이종 결합·안전 분석 |

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **AI 결합 재식별** | 외부 데이터·AI 결합으로 k-익명성 단독 한계 | k/l/t 병행 + **결합전문기관 심사** + 재식별 감사 |
| **FHE/SMPC 병목** | 암호문 팽창·부트스트래핑 지연 | **CKKS+GPU 가속** + 민감 계층 선별 **하이브리드 PET** |
| **중복감사·전송 보안** | 인증 중복 공수, 중계기관 대량정보 표적화 | **UCF 매핑·GRC 자동화** + **OAuth 2.1/mTLS** |

## 5. 차별화 및 결론

- **차별화**: ① FHE **CKKS(AI 실수)** vs **BGV/BFV(정수)** 구분 ② **ISO 27701:2025 독립형** 반영 ③ **ISMS-P 101개(16+64+21)** 정합.
- **결론**: 법·표준 거버넌스 위에 k/l/t·PET·결합전문기관·데이터안심구역을 조합해야 안전한 활용 생태계가 완성된다.

## 연계 서브노트

- [개인정보 보호 거버넌스 — PbD·ISO 29100/27701·PIA]({{< relref "/docs/subnotes/06_InfoSecurity/privacy-governance-pbd-pia-iso" >}})
- [PET (개인정보 보호 강화기술)]({{< relref "/docs/subnotes/06_InfoSecurity/pet-privacy-enhancing-technology" >}})
- [가명처리 기법과 개인정보 안심구역·데이터안심구역]({{< relref "/docs/subnotes/06_InfoSecurity/pseudonymization-data-safe-zone" >}})
