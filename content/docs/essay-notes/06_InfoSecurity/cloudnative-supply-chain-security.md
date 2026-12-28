---
title: "클라우드 네이티브·공급망 보안"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "SLSA_v1", "SBOM_VEX", "eBPF_Cilium_Falco", "CNAPP"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security", "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom", "/docs/subnotes/06_InfoSecurity/tpm-hardware-root-of-trust"]
---

# 클라우드 네이티브·공급망 보안

> **출제 포인트**: 소프트웨어 공급망 무결성 체계(SLSA v1.0, SBOM SPDX/CycloneDX/VEX, Sigstore)와 컨테이너·쿠버네티스 런타임 보안(OPA/Kyverno, eBPF/Cilium/Falco, CNAPP)을 통합 설계하고, 일반 DevSecOps 파이프라인과의 경계를 논하라.

## 1. 개요 및 3페이지 목차

- **정의**: 빌드 산출물 출처·무결성 보증(SLSA·SBOM·Sigstore)과 K8s 배포 정책(OPA/Kyverno)·커널 런타임(eBPF·Cilium·Falco)·CNAPP으로 전 생애주기를 방어하는 아키텍처.
- **핵심 논지**: 코드 테스트(`02/DevSecOps`: SAST/DAST)와 달리 **① 암호학적 출처 보증(SLSA/Sigstore/SBOM+VEX)**과 **② 클러스터·커널 런타임 방어(eBPF·CNAPP)**에 집중함.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | SolarWinds·XZ Utils 공급망 위협과 클라우드 네이티브 | 0.4p |
| II. 공급망 보증 | SLSA v1.0(L0~L3), SPDX vs CycloneDX+VEX, Sigstore | 0.8p |
| III. K8s·런타임·CNAPP | OPA/Kyverno, eBPF(Cilium/Falco), TPM 2.0, CNAPP | 0.9p |
| IV. 쟁점과 개선방안 | SBOM 경보폭증, 레거시 서명, eBPF·CNAPP 파편화 | 0.7p |
| V. 결론 | 제로트러스트 기반 공급망·클러스터 거버넌스 제언 | 0.2p |

## 2. 핵심 도식

```text
[소스] ─► [SLSA v1.0 L3 격리빌드: Provenance+SBOM+VEX] ─► [Sigstore(Cosign·Fulcio·Rekor) Keyless 서명]
 ─► [K8s(CNAPP): Admission(OPA/Kyverno) → Net(eBPF/Cilium) → Runtime(Falco) → Node(TPM 2.0)]
```

## 3. 핵심 전개

### 3.1 SLSA v1.0 · SBOM(SPDX/CycloneDX)·VEX · Sigstore

| 구분 | 핵심 요구사항 / 특징 | 방어 효과 |
| :--- | :--- | :--- |
| **SLSA L1~L3** | L1(Provenance) → L2(호스팅·서명) → **L3(격리·일회용 빌드·위조불가)** | 빌드 오염·교차 간섭 차단 |
| **SPDX / CycloneDX** | SPDX(ISO 5962, 라이선스·법무) vs CycloneDX(ECMA-424, VEX·ML-BOM) | 공공 감사 vs CI/CD 취약점 |
| **VEX / Sigstore** | VEX(비실행 `Not Affected` 증명) / Sigstore(OIDC+Fulcio+Cosign+Rekor) | 오탐 70~90%↓·Keyless 서명 |

### 3.2 CNAPP 통합 및 eBPF 런타임 보안

- **CNAPP**: **CSPM**(설정·IaC) + **CWPP**(워크로드 런타임, **eBPF/Falco**) + **CIEM**(NHI 최소권한) + **OPA/Kyverno**·**Cilium**.
- **eBPF**: 커널 수정 없이 바이트코드 실행 → iptables/사이드카 대비 오버헤드 절감, 비정상 syscall 실시간 탐지.

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **SBOM 경보 폭증** | 전이 의존성 비실행 CVE 대량 발생 | **VEX** 의무 연계 + **EPSS·KEV** 기반 우선 패치 |
| **레거시 서명 미지원** | 기존·벤더 이미지 Sigstore 서명 부재 | OPA/Kyverno `Audit`·Allowlist 관리 후 `Enforce` 전환 |
| **eBPF·CNAPP 파편화** | 구형 커널(4.x) BTF 미지원, 경보 단절 | 커널 5.10+ 표준화 + Attack Path 그래프 통합 CNAPP |

## 5. 차별화 및 결론

- **차별화**: ① `DevSecOps(02)`와 인프라 신뢰경계 구분 ② **SBOM+VEX+Sigstore 3종** 결합 ③ **TPM 2.0**~런타임 수직 신뢰사슬.
- **결론**: SLSA·SBOM+VEX·Sigstore를 배포 관문(OPA/Kyverno)에 연동하고, eBPF·CNAPP으로 무결성을 상시 유지해야 한다.

## 연계 서브노트

- [공급망 보안(SBOM)과 클라우드 네이티브 보안(CNAPP)]({{< relref "/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security" >}})
- [오픈소스 라이선스 정책 변경과 SBOM 공급망 관리]({{< relref "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom" >}})
- [TPM 하드웨어 신뢰 모듈 (Trusted Platform Module)]({{< relref "/docs/subnotes/06_InfoSecurity/tpm-hardware-root-of-trust" >}})
