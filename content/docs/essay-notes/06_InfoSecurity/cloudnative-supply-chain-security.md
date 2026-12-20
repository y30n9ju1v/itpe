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

## 1. 답안 개요

**정의**: 클라우드 네이티브·공급망 보안은 오픈소스·빌드 도구·컨테이너 이미지의 출처와 무결성을 보증(SLSA·SBOM·Sigstore)하고, 쿠버네티스 클러스터의 배포 정책(OPA/Kyverno)·네트워크/런타임 커널 관측(eBPF·Cilium·Falco)·멀티클라우드 통합 위험관리(CNAPP)로 전 생애주기를 방어하는 보안 아키텍처다.

**핵심 논지**: 일반 개발 파이프라인 보안(`02/DevSecOps`: SAST/DAST/SCA 테스트 자동화)이 코드 결함을 찾는다면, 본 영역은 **① 빌드 산출물의 암호학적 출처·무결성 보증(SLSA/Sigstore/SBOM)**과 **② 컨테이너·커널·클러스터 런타임 방어(OPA/Kyverno·eBPF·CNAPP)**에 초점을 맞춘다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | SolarWinds·XZ Utils 등 공급망 공격과 클라우드 네이티브 동적 환경 위협 | 0.4p |
| II. 공급망 보안: SLSA v1.0 · SBOM/VEX · Sigstore | Build L0~L3, SPDX vs CycloneDX + VEX, Keyless 서명(Fulcio/Rekor) | 0.8p |
| III. K8s 배포·런타임 보안: OPA/Kyverno · eBPF | Admission Control, eBPF(Cilium 네트워크/Falco 런타임), TPM 하드웨어 신뢰 | 0.9p |
| IV. CNAPP 통합 플랫폼 및 실무 쟁점 | CSPM·CWPP·CIEM·DSPM 통합, 경보 피로·성능·VEX 운영 쟁점 개선 | 0.7p |
| V. 결론 | 제로트러스트 기반 소프트웨어 공급망·클러스터 통합 거버넌스 제언 | 0.2p |

## 3. 핵심 도식

```text
[클라우드 네이티브 · 소프트웨어 공급망 통합 방어 파이프라인]

  [소스/오픈소스] ──► [하드닝 빌드(SLSA v1.0 L3)] ──► [아티팩트 레지스트리]
   • 커밋 서명         • 격리/재현 가능 빌드            • 컨테이너 이미지 + SBOM
   • 취약점·라이선스   • 출처 증명(Provenance)          • Sigstore(Cosign/Fulcio/Rekor)
                       • SBOM(SPDX/CycloneDX) + VEX       키리스 서명·투명성 로그
                                                                  │
                                                                  ▼
  ┌─────────────────────────── Kubernetes 클러스터 (CNAPP 관제) ───────────────────────────┐
  │  1. Admission Control (OPA Gatekeeper / Kyverno): 미서명·root 이미지 배포 차단!         │
  │  2. Network Layer (eBPF / Cilium): L3/L4/L7 신원 기반 제로트러스트 마이크로 세그멘테이션│
  │  3. Runtime Layer (eBPF / Falco): 커널 syscall 실시간 탐지 (비정상 쉘/파일 변조 차단)   │
  │  4. Node Root of Trust: TPM 2.0 Measured Boot (하드웨어 신뢰 기반 무결성 검증)          │
  └────────────────────────────────────────────────────────────────────────────────────────┘
```

## 4. 상세 전개

### 4.1 SLSA v1.0 (Supply-chain Levels for Software Artifacts) Build 트랙

| 레벨 | 핵심 요구사항 | 방어 대상 위협 |
| :---: | :--- | :--- |
| **Build L0** | 보증 없음 (수동·비문서화 빌드) | 방어 불가 |
| **Build L1** | 문서화·자동화 빌드 + **Provenance(출처증명)** 생성 | 실수·식별 불가 빌드 |
| **Build L2** | **호스팅 빌드 서비스** + 서명된 Provenance (변조 방지) | 아티팩트 업로드 이후 변조 |
| **Build L3** | **격리·일회용(Ephemeral) 빌드 환경** + 빌드 시크릿 접근 차단 + 위조 불가 서명 | 빌드 환경 오염·교차 빌드 간섭 |

### 4.2 SBOM 표준(SPDX vs CycloneDX) 및 VEX · Sigstore

| 구분 | SPDX (ISO/IEC 5962) | CycloneDX (OWASP/ECMA-424) |
| :--- | :--- | :--- |
| **강점 / 초점** | **라이선스·법적 컴플라이언스**, 국제표준화 | **보안 취약점(VEX)·의존성·AI/ML(ML-BOM)** |
| **포맷** | JSON, YAML, Tag-Value, RDF | JSON, XML, Protobuf |
| **활용** | 공공·법무·오픈소스 라이선스 감사 | CI/CD 취약점 관리·공급망 위협 대응 |

- **VEX (Vulnerability Exploitability eXchange)**: SBOM에 취약한 라이브러리가 포함돼도 실제 호출되지 않아 **영향 없음(Not Affected)**임을 기계 가독 형태로 증명 → 오탐 경보 70~90% 절감.
- **Sigstore**: 장기 비밀키 관리 부담 없이 **OIDC 신원 + Fulcio(단명 인증서) + Cosign(서명) + Rekor(불변 투명성 로그)**로 이미지·아티팩트를 Keyless 서명·검증.

### 4.3 CNAPP 핵심 구성요소 및 eBPF 런타임 보안

| 구성요소 | 보호 대상 및 핵심 기능 | 대표 연계 기술 |
| :--- | :--- | :--- |
| **CSPM** | 클라우드 설정 오류(공개 S3, 과권한 Security Group) 자동 점검 | IaC 스캔(Checkov/Trivy) |
| **CWPP** | VM·컨테이너·서버리스 워크로드 취약점 및 런타임 위협 탐지 | **eBPF / Falco** |
| **CIEM** | 클라우드·K8s 인간/비인간(NHI) 최소 권한 분석·회수 | IAM 그래프 분석 |
| **K8s Policy & Net** | 미서명·특권 컨테이너 배포 차단, L7 신원 기반 통신 통제 | **OPA/Kyverno, Cilium(eBPF)** |

- **eBPF(Extended Berkeley Packet Filter)**: 커널 수정·모듈 적재 없이 샌드박스 바이트코드를 커널에서 안전하게 실행 → 기존 iptables/사이드카 프록시 대비 **CPU·지연 오버헤드 대폭 절감** 및 컨테이너 탈출·비정상 syscall 가시성 확보.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **SBOM 취약점 경보 폭증** | 전이 의존성까지 모두 탐지되어 비실행 코드 CVE가 대량 발생 | **VEX 문서** 의무 연계, **EPSS·KEV**(실제 악용 가능성) 기반 우선순위 패치 |
| **레거시 이미지 서명 미지원** | 기존 운영 이미지·외부 벤더 이미지의 Sigstore 서명 부재 | OPA/Kyverno `Audit` 모드 선적용 → 예외(Allowlist) 관리 후 `Enforce` 단계 전환 |
| **eBPF 커널 호환성·성능** | 구형 커널(4.x 이하) 노드에서 BTF/CO-RE 미지원 | 클러스터 OS 커널 5.10+ 표준화, Cilium/Falco eBPF 리소스 쿼터 관리 |
| **CNAPP 도구 파편화·중복 경보** | CSPM/CWPP/CIEM 별도 도입으로 위험 상관관계 단절 | 그래프 기반 공격 경로(Attack Path) 통합 CNAPP 채택, 티켓 자동화·중복 제거 |

## 6. 답안 차별화 포인트

- **DevSecOps(`02`) vs 클라우드 네이티브·공급망(`06`) 경계 명시**: DevSecOps가 코드 품질·테스트(SAST/DAST)에 집중한다면, 본 논제는 **빌드 출처 보증(SLSA L3/Sigstore) + 클러스터 입구(Kyverno) + 커널 런타임(eBPF/Cilium/Falco)**의 인프라·신뢰 경계에 집중함을 분명히 한다.
- **SBOM만으로는 불충분 → "SBOM + VEX + Sigstore" 3종 세트**: "명세(SBOM) + 악용 가능성(VEX) + 위변조 방지(Sigstore/Provenance)"가 함께 갖추어져야 실효적 공급망 방어가 됨을 논증한다.
- **하드웨어 신뢰점(TPM 2.0) 연계**: 클라우드 노드 자체의 부팅 변조를 막기 위해 **Measured Boot/Attestation(TPM 2.0)**부터 컨테이너 런타임까지 이어지는 수직적 신뢰 사슬을 제시한다.

## 7. 결론

클라우드 네이티브·공급망 보안은 단발성 취약점 스캔이 아니라, 소스부터 커널 런타임까지 검증된 신뢰를 이어가는 구조적 설계다. 조직은 SLSA v1.0 L2~L3, SBOM+VEX, Sigstore 서명 검증을 배포 관문(OPA/Kyverno)에 연동하고, eBPF(Cilium/Falco)와 CNAPP으로 런타임 가시성과 최소 권한을 상시 유지해야 한다.

## 연계 서브노트

- [공급망 보안(SBOM)과 클라우드 네이티브 보안(CNAPP)]({{< relref "/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security" >}})
- [오픈소스 라이선스 정책 변경과 SBOM 공급망 관리]({{< relref "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom" >}})
- [TPM 하드웨어 신뢰 모듈 (Trusted Platform Module)]({{< relref "/docs/subnotes/06_InfoSecurity/tpm-hardware-root-of-trust" >}})
