---
title: "DevSecOps·SBOM 기반 공급망 보안"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "DevSecOps", "SBOM", "공급망보안", "SLSA"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/devsecops-security-quality", "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom", "/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security"]
---

# DevSecOps·SBOM 기반 공급망 보안

> **출제 포인트**: 코드 취약점 검사뿐 아니라 개발도구·의존성·빌드·아티팩트·배포 경로의 신뢰성을 종단 간 보장한다.

## 1. 답안 개요

**정의**: 소프트웨어 공급망 보안은 개발·빌드·배포·운영 전 과정의 구성요소와 행위를 식별·검증하고, DevSecOps 자동화와 SBOM 투명성으로 변조·취약점·라이선스 위험을 통제하는 체계이다.

## 2. 핵심 도식

```text
Plan → Code → Build → Test → Release → Deploy → Operate
 정책   SAST   격리빌드  DAST   서명·SBOM  검증배포  탐지·대응
  │      │       │       │       │         │        │
  └──── Policy as Code + 증적 + 취약점 피드백 ──────┘
```

## 3. 3페이지 전개

| 구간 | 내용 |
| :--- | :--- |
| 개요 | SolarWinds·오픈소스 의존성·CI/CD 자격증명 위험 |
| 위협 | 악성 커밋, 의존성 혼동, 빌드 변조, 서명키 탈취 |
| 통제 | SAST/SCA/DAST, 비밀탐지, 격리빌드, 서명·검증 |
| SBOM | SPDX/CycloneDX, 생성·배포·취약점 매핑·VEX |
| 운영 | 예외승인, 패치 SLA, 사고대응, 공급자 평가 |

## 4. 핵심 통제 항목

- 최소권한·MFA·단기 자격증명으로 SCM/CI 보호
- 잠금파일·내부 레지스트리·해시 검증으로 의존성 통제
- 재현 가능한 격리빌드와 Provenance로 빌드 출처 증명
- 아티팩트 서명·Admission Control로 승인된 산출물만 배포
- SBOM-취약점-CMDB 연계로 영향범위 즉시 식별
- False Positive와 긴급배포를 위한 위험기반 예외 절차

## 5. 성과지표와 개선

| KPI | 의미 |
| :--- | :--- |
| 취약점 MTTR | 발견 후 안전 버전 배포 시간 |
| SBOM 커버리지 | 제품·컴포넌트 식별 완전성 |
| 서명 검증률 | 검증된 아티팩트 배포 비율 |
| 예외 만료율 | 임시 예외의 장기 방치 방지 |

## 6. 결론

보안 게이트를 추가하는 것보다 개발자의 정상 경로에 자동 통제를 내장하는 것이 중요하다. SBOM은 목록 자체가 목적이 아니라 취약점 발견 시 제품·고객·대응 우선순위를 연결하는 운영 데이터가 되어야 한다.

## 연계 서브노트

- [DevSecOps]({{< relref "/docs/subnotes/02_SoftwareEngineering/devsecops-security-quality" >}})
- [오픈소스 라이선스·SBOM]({{< relref "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom" >}})
