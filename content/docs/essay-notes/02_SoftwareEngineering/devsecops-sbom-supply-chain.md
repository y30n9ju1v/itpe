---
title: "DevSecOps·SBOM 기반 공급망 보안"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "DevSecOps", "SBOM", "SLSA", "공급망보안"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/devsecops-security-quality", "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom", "/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security"]
---

# DevSecOps·SBOM 기반 공급망 보안

> **출제 포인트**: SolarWinds·오픈소스 의존성 침해 이후 부각된 SW 공급망 위협을 SLSA Build 레벨, Sigstore·in-toto 서명/증명, SBOM/VEX, DevSecOps 자동 통제로 종단 간 차단하는 체계를 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: 코드·의존성·격리 빌드·서명 배포·운영 탐지 전 주기에 구성요소 투명성(SBOM)과 행위 무결성(SLSA·Provenance)을 자동 내장하는 공급망 보안 체계다.
- **핵심 논지**: 사후 모의해킹은 빌드 침해를 못 막으므로 `Shift-Left(SAST·SCA) → SLSA L3 격리 빌드 → Sigstore/in-toto 서명 → Admission Control + SBOM/VEX` 신뢰 사슬을 구축해야 함.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 공급망 위협(SolarWinds·XZ Utils), 필요성 | 0.4p |
| II. SLSA·Sigstore·in-toto | SLSA v1.0 L0~L3, Keyless 서명·in-toto | 0.8p |
| III. 파이프라인·SBOM/VEX | SAST/SCA/DAST, SPDX vs CycloneDX, VEX | 0.9p |
| IV. 쟁점·개선방안 | 정적 SBOM, 오탐, 키 탈취·의존성 혼동 | 0.7p |
| V. 결론 | Secure-by-Default·운영형 SBOM 제언 | 0.2p |

## 2. 핵심 도식

```text
[Code: MFA·SAST·SCA] ─▶ [Build: SLSA L3 임시빌더·in-toto]
  ─▶ [Release: SBOM(SPDX/CycloneDX)·Sigstore(Cosign/Rekor)]
  ─▶ [Deploy/Ops: OPA Admission Control·CNAPP·VEX] ↺
```

## 3. 핵심 전개

### 3.1 SLSA Build 레벨 (v1.0) 및 서명·증명

| SLSA 레벨 | 빌드·증명 요구수준 | 방어 위협 |
| :--- | :--- | :--- |
| **L0 / L1** | L0 없음 / L1 문서화·**Provenance 생성** | 기본 출처 가시성 |
| **L2** | **호스팅 빌드 + 서명 Provenance** | 빌드 후 변조 |
| **L3** | **격리·임시 빌더, 위조 불가 Provenance** | 빌드 오염·위변조 |

- **Sigstore(Cosign·Fulcio·Rekor)**: OIDC 단기 인증서(Fulcio)로 키리스 서명(Cosign) 후 불변 로그(Rekor) 기록.
- **in-toto**: 단계별 입출력 해시를 암호학적 Attestation(Layout·Link)으로 묶어 종단 무결성 증명.

### 3.2 SBOM 표준(SPDX vs CycloneDX) 및 VEX

- **SPDX(ISO/IEC 5962)**: 라이선스·법적 준수 강점 / **CycloneDX(OWASP)**: 보안·취약점·VEX·ML-BOM 강점.
- **VEX**: 실제 악용 가능성(`affected / not_affected / fixed`) 판정으로 오탐 경보 80~90% 축소.

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **정적 SBOM·오탐 마비** | CMDB 미연계 / 무조건 빌드 차단 | Dependency-Track CVE 역추적 + **VEX·도달성 분석**, Critical/KEV 중심 차단 |
| **서명키 탈취·의존성 혼동** | 정적 키 하드코딩 / 공용 레지스트리 | **OIDC 단기 토큰**·Sigstore 키리스 + 내부 프록시·**Lock/해시 고정** |
| **보안 예외 남용** | 만료일 없이 게이트 우회 방치 | 위험기반 **TTL 명시 예외 워크플로**, 만료 시 자동 차단 |

## 5. 차별화 및 결론

- **차별화**: ① **SLSA v1.0(L0~L3)**·**Sigstore**·**in-toto**·**SPDX(ISO/IEC 5962)/CycloneDX**·**VEX** 신뢰 사슬 결속 ② 템플릿·Admission Control·VEX로 Golden Path 마찰 최소화 ③ MTTR·SBOM 커버리지·서명 검증률 KPI 및 ML/AI-BOM 확장.
- **결론**: 공급망 보안의 본질은 '무엇으로(SBOM), 어떻게(SLSA·in-toto), 누구 검증으로(Sigstore)' 만들었는지 배포까지 증명하는 운영형 신뢰 사슬이다.

## 연계 서브노트

- [DevSecOps와 소프트웨어 보안 품질]({{< relref "/docs/subnotes/02_SoftwareEngineering/devsecops-security-quality" >}})
- [오픈소스 라이선스 정책 변경과 SBOM 공급망 관리]({{< relref "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom" >}})
- [공급망 보안(SBOM)과 클라우드 네이티브 보안(CNAPP)]({{< relref "/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security" >}})
