---
title: "DDoS 대응·서비스 회복탄력성"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "DDoS 대응·서비스 회복탄력성"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/ddos-attack-defense", "/docs/subnotes/05_Networks/cdn", "/docs/subnotes/05_Networks/traffic-policing-shaping"]
---

# DDoS 대응·서비스 회복탄력성

> **출제 포인트**: 대규모 DDoS 공격에 대한 예방·탐지·완화·복구체계를 설계하라

## 1. 답안 개요

**정의**: DDoS 대응은 네트워크·프로토콜·애플리케이션 자원고갈을 다계층에서 탐지하고 우회·차단·흡수해 서비스 연속성을 유지하는 활동이다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 예방, 탐지 | 0.8p |
| III. 적용·운영 | 완화, 복구 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [예방] → [탐지] → [완화] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 예방 | 분산구조·용량·Rate Limit |
| 2. 탐지 | Baseline·Flow·행위분석 |
| 3. 완화 | CDN·Anycast·Scrubbing·WAF |
| 4. 복구 | Runbook·우회·사후개선 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 오탐 차단 | 단계 정책·예외·관측 |
| 원점 노출 | Origin ACL·주소 은닉 |
| 비용 폭증 | Budget Alarm·공급자 SLA |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

DDoS는 차단장비 한 대가 아니라 분산 흡수와 신속한 운영전환 능력으로 대응해야 한다.

## 연계 서브노트

- [ddos-attack-defense]({{< relref "/docs/subnotes/06_InfoSecurity/ddos-attack-defense" >}})
- [cdn]({{< relref "/docs/subnotes/05_Networks/cdn" >}})
- [traffic-policing-shaping]({{< relref "/docs/subnotes/05_Networks/traffic-policing-shaping" >}})
