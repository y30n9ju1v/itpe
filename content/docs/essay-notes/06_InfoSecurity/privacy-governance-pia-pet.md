---
title: "개인정보 거버넌스·PIA·PET"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "개인정보 거버넌스·PIA·PET"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/privacy-governance-pbd-pia-iso", "/docs/subnotes/06_InfoSecurity/pet-privacy-enhancing-technology", "/docs/subnotes/06_InfoSecurity/pseudonymization-data-safe-zone"]
---

# 개인정보 거버넌스·PIA·PET

> **출제 포인트**: 데이터 활용과 정보주체 권리를 조화시키는 개인정보 보호체계를 논하라

## 1. 답안 개요

**정의**: 개인정보 거버넌스는 생명주기별 책임과 영향평가를 두고 PET를 적용해 목적 내 안전한 데이터 활용을 보장한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 원칙, 평가 | 0.8p |
| III. 적용·운영 | 기술, 운영 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [원칙] → [평가] → [기술] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 원칙 | 목적제한·최소수집·PbD |
| 2. 평가 | PIA·위험·정보주체 영향 |
| 3. 기술 | 가명·암호·DP·연합학습 |
| 4. 운영 | 동의·권리·파기·제3자 관리 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 재식별 | 결합위험 평가·접근통제 |
| 목적 외 이용 | 사용정책·Audit |
| 형식적 PIA | 설계 Gate·잔여위험 승인 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

준법 문서가 아니라 설계 의사결정과 기술통제에 개인정보 원칙을 내재화해야 한다.

## 연계 서브노트

- [privacy-governance-pbd-pia-iso]({{< relref "/docs/subnotes/06_InfoSecurity/privacy-governance-pbd-pia-iso" >}})
- [pet-privacy-enhancing-technology]({{< relref "/docs/subnotes/06_InfoSecurity/pet-privacy-enhancing-technology" >}})
- [pseudonymization-data-safe-zone]({{< relref "/docs/subnotes/06_InfoSecurity/pseudonymization-data-safe-zone" >}})
