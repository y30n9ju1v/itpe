---
title: "API·AIoT 보안"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "API·AIoT 보안"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/api-aiot-security", "/docs/subnotes/06_InfoSecurity/owasp-top10-security", "/docs/subnotes/06_InfoSecurity/non-human-identity"]
---

# API·AIoT 보안

> **출제 포인트**: 외부 API와 대규모 IoT 장치의 인증·권한·데이터 보호체계를 설계하라

## 1. 답안 개요

**정의**: API·AIoT 보안은 기계 신원과 최소권한, 입력·행위 검증, 장치 수명주기 통제로 서비스와 물리 장치를 보호한다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 신원, API | 0.8p |
| III. 적용·운영 | 장치, 운영 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [신원] → [API] → [장치] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 신원 | Device Identity·mTLS·Key |
| 2. API | Gateway·OAuth·Schema·Quota |
| 3. 장치 | Secure Boot·OTA·격리 |
| 4. 운영 | Inventory·Telemetry·폐기 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| Broken Authorization | 객체·기능 권한검사 |
| 키 대량유출 | HSM·회전·장치별 키 |
| 좀비 장치 | 수명주기·격리·폐기 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

사람 중심 IAM을 기계·장치 신원과 물리적 수명주기까지 확장해야 한다.

## 연계 서브노트

- [api-aiot-security]({{< relref "/docs/subnotes/06_InfoSecurity/api-aiot-security" >}})
- [owasp-top10-security]({{< relref "/docs/subnotes/06_InfoSecurity/owasp-top10-security" >}})
- [non-human-identity]({{< relref "/docs/subnotes/06_InfoSecurity/non-human-identity" >}})
