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

## 1. 답안 개요

**정의**: DevSecOps·SBOM 기반 공급망 보안은 코드 작성부터 의존성 확보, 격리 빌드, 서명·배포, 운영 탐지까지 SW 생명주기 전반의 구성요소 투명성(SBOM)과 행위 무결성(SLSA·Provenance)을 자동 내장해 변조·취약점·라이선스 위험을 통제하는 체계이다.

**핵심 논지**: 사후 모의해킹이나 단순 취약점 스캔은 빌드 서버 침해·의존성 혼동을 막을 수 없으므로 `Shift-Left 정적/의존성 검사(SAST·SCA·Secret) → 격리·재현 빌드(SLSA L3) → Sigstore/in-toto 서명·Provenance → Admission Control 검증배포 + SBOM/VEX 실시간 대응`의 종단 간 신뢰 사슬을 구축해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 공급망 위협(SolarWinds·XZ Utils·의존성 혼동), DevSecOps·SBOM 필요성 | 0.4p |
| II. SLSA · Sigstore · in-toto 신뢰 사슬 | SLSA Build L0~L3 비교표, Keyless 서명(Sigstore/Cosign)·in-toto 증명 | 0.8p |
| III. DevSecOps 파이프라인 및 SBOM/VEX | 단계별 통제(SAST/SCA/DAST/IaC), SPDX vs CycloneDX, VEX 기반 우선순위화 | 0.9p |
| IV. 쟁점·개선·운영 지표 | 오탐·배포 병목, 서명키 탈취, 예외 관리, MTTR·커버리지 KPI | 0.7p |
| V. 결론 | 마찰 없는 보안 자동화(Secure-by-Default)와 운영형 SBOM 제언 | 0.2p |

## 3. 핵심 도식

```text
[Code/SCM]         [Build (격리·임시)]       [Release/Registry]     [Deploy/Operate]
• MFA·브랜치보호   • SLSA L3 격리 빌더       • SBOM 생성            • Admission Control
• Secret 스캔      • 고정 Lock/내부 미러       (SPDX / CycloneDX)     (서명·SLSA 검증)
• SAST · SCA       • in-toto Provenance     • Sigstore(Cosign)     • CNAPP/런타임탐지
• IaC 스캔           자동 생성(서명)          키리스 서명 + Rekor    • VEX 영향분석·패치
    │                      │                        │                      │
    └──── Policy as Code (OPA/Kyverno) · 취약점/예외 피드백 폐루프 ───────┘
```

## 4. 상세 전개

### 4.1 SLSA Build 레벨 (v1.0) 및 핵심 서명·증명 기술

| SLSA 레벨 | 빌드·증명 요구수준 | 방어 가능한 위협 |
| :--- | :--- | :--- |
| **Build L0** | 보증 없음 (수동·비문서화 빌드) | 기본 방어 없음 |
| **Build L1** | 빌드 프로세스 문서화·**Provenance 생성** | 실수 식별·기본 출처 가시성 확보 |
| **Build L2** | **호스팅 빌드 플랫폼 + 서명된 Provenance** | 빌드 후 아티팩트 변조 차단 |
| **Build L3** | **강화된 격리·임시(Ephemeral) 빌더, 위조 불가 Provenance** | 빌드 간 오염·소스 외 경로 주입·빌드 스크립트 위변조 차단 |

- **Sigstore (Cosign · Fulcio · Rekor)**: OIDC 기반 단기 인증서(Fulcio)로 장기 개인키 관리 부담 없이 아티팩트 서명(Cosign)하고, 공개·불변 투명성 로그(Rekor)에 기록해 키 탈취·변조를 탐지.
- **in-toto**: 코드→빌드→테스트→패키징 각 단계의 수행자·입력·출력 해시 관계를 암호학적 Attestation(Layout·Link)으로 묶어 종단 간 무결성 증명.

### 4.2 SBOM 표준 비교 및 VEX · DevSecOps 도구 매핑

| 구분 | SPDX (ISO/IEC 5962) | CycloneDX (OWASP) |
| :--- | :--- | :--- |
| **출발·강점** | 리눅스재단, **라이선스·법적 준수** 강점 | OWASP, **보안·취약점·VEX·ML/SaaS-BOM** 강점 |
| **포맷** | JSON·YAML·RDF·Tag-Value | JSON·XML·Protobuf |
| **표준화** | 국제표준(**ISO/IEC 5962**) | ECMA 표준·컨테이너/CNAPP 생태계 친화 |

- **VEX (Vulnerability Exploitability eXchange)**: SBOM에 포함된 취약 라이브러리가 실제로 호출·악용 가능한지(`affected / not_affected / fixed / under_investigation`) 판정해 **오탐 경보 피로를 80~90% 축소**.
- **파이프라인 통제**: Commit(`Secret·SAST·SCA`) → Build(`격리·SLSA Provenance·SBOM`) → Test(`DAST·IAST·Container/IaC 스캔`) → Deploy(`Policy-as-Code Admission Control`).

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **SBOM이 정적 파일로 방치됨** | 생성만 하고 자산·취약점·CMDB와 미연계 | 중앙 SBOM 저장소(Dependency-Track 등) 운영, 신규 CVE 발표 시 제품·담당자 자동 역추적 |
| **SAST/SCA 과도한 오탐으로 파이프라인 마비** | 취약점 도달성 미검토, 무조건 빌드 실패 | **VEX·도달성 분석(Reachability)** 적용, Critical/KEV 중심 차단 + 중·저위험 비동기 백로그 |
| **장기 서명키·CI/CD 자격증명 탈취** | 정적 PAT/SSH 키 하드코딩 | **OIDC 단기 토큰**·Sigstore 키리스 서명, 최소권한 실행기·Secret Manager 동적 주입 |
| **오픈소스 의존성 혼동·타이포스쿼팅** | 공용 레지스트리 직접 참조, 버전 미고정 | 내부 프록시 레지스트리(네임스페이스 격리), **Lock 파일·해시 고정**, 신규 패키지 심사 |
| **긴급 보안패치 시 예외 승인 남용** | 예외 만료일 없이 보안 게이트 우회 방치 | 위험기반 **만료일(TTL) 명시 예외 워크플로**, 만료 시 자동 차단 및 경영진 리포트 |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: **SLSA v1.0 Build L0~L3**, **Sigstore(Cosign·Fulcio·Rekor)**, **in-toto Attestation**, **SPDX(ISO/IEC 5962) vs CycloneDX**, **VEX** 를 정확한 명칭·역할로 연결한다.
- **일반적 실무 패턴**: 보안 게이트를 "배포 막는 경찰"이 아니라 **사전 빌드 템플릿·Admission Control·VEX 도달성 필터링** 으로 설계해 개발자 정상 경로(Golden Path)의 마찰을 최소화한다.
- **답안 제언**: 취약점 MTTR, SBOM 커버리지, 서명 검증률, 예외 만료율 4대 운영 KPI를 제시하고, 향후 **AI 모델/데이터를 포함한 ML-BOM·AI-BOM** 까지 공급망 가시성을 확장할 것을 제언한다.

## 7. 결론

소프트웨어 공급망 보안의 본질은 단편적 취약점 스캔이 아니라 '무엇으로(SBOM), 어디서·어떻게(SLSA·in-toto), 누구의 검증으로(Sigstore)' 만들어졌는지를 배포 시점까지 증명하는 신뢰 사슬이다. DevSecOps 자동화와 VEX 기반 위험 우선순위화를 결합하여 속도와 보안을 모두 지키는 운영형 공급망 방어체계를 구축해야 한다.

## 연계 서브노트

- [DevSecOps와 소프트웨어 보안 품질]({{< relref "/docs/subnotes/02_SoftwareEngineering/devsecops-security-quality" >}})
- [오픈소스 라이선스 정책 변경과 SBOM 공급망 관리]({{< relref "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom" >}})
- [공급망 보안(SBOM)과 클라우드 네이티브 보안(CNAPP)]({{< relref "/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security" >}})
