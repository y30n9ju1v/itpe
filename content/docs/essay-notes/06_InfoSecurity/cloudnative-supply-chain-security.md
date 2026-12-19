---
title: "클라우드 네이티브·공급망 보안"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "클라우드 네이티브·공급망 보안"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security", "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom", "/docs/subnotes/06_InfoSecurity/tpm-hardware-root-of-trust"]
---

# 클라우드 네이티브·공급망 보안

> **출제 포인트**: 컨테이너와 CI/CD 공급망의 무결성을 보장하는 보안통제를 제시하라

## 1. 답안 개요

**정의**: 소프트웨어 공급망 보안은 소스·빌드·의존성·이미지·배포 산출물의 출처와 무결성을 검증하는 종단 통제다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 소스, 빌드 | 0.8p |
| III. 적용·운영 | 산출물, 배포 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [소스] → [빌드] → [산출물] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 소스 | Branch 보호·서명·Secret |
| 2. 빌드 | 격리 Builder·SLSA·Provenance |
| 3. 산출물 | SBOM·서명·Registry |
| 4. 배포 | Admission·Runtime·Attestation |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 의존성 오염 | Pinning·SCA·Private Repo |
| 빌드 변조 | Ephemeral Build·Provenance |
| 취약 이미지 실행 | 정책 Gate·서명검증 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

취약점 검색을 넘어 누가 무엇으로 어떻게 만들고 배포했는지 증명할 수 있어야 한다.

## 연계 서브노트

- [supply-chain-cloud-native-security]({{< relref "/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security" >}})
- [opensource-license-sbom]({{< relref "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom" >}})
- [tpm-hardware-root-of-trust]({{< relref "/docs/subnotes/06_InfoSecurity/tpm-hardware-root-of-trust" >}})
