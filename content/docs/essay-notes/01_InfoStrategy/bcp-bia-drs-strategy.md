---
title: "BCP·BIA·DRS 통합 전략"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "BCP", "BIA", "DRS", "회복탄력성"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/01_InfoStrategy/bcp-drs-business-continuity", "/docs/subnotes/04_ComputerSystems/dr-strategy-availability"]
---

# BCP·BIA·DRS 통합 전략

> **출제 포인트**: 업무 영향과 복구 목표를 먼저 정하고, 그 결과로 기술적 DR 방식을 역산하는 논리가 핵심이다.

## 1. 답안 개요

**정의**: BCP는 중단 상황에서도 핵심 업무를 허용 수준으로 지속·복구하기 위한 관리체계이며, BIA는 우선순위와 복구목표를 도출하고 DRS는 이를 기술적으로 구현한다.

## 2. 권장 목차

| I. 필요성 | 복합재난·공급망·사이버 위협, 업무중단 비용 |
| :--- | :--- |
| II. 분석 | 업무 식별, 영향평가, MTPD·MBCO·RTO·RPO |
| III. 설계 | Mirror/Hot/Warm/Cold, 복제·백업·네트워크 |
| IV. 운영 | 위기조직, 전환·복귀, 훈련·감사·개선 |
| V. 제언 | 클라우드·랜섬웨어 대응 회복탄력성 |

## 3. 핵심 도식

```text
[업무목록] → [BIA/RA] → [업무 Tier·MTPD·MBCO]
                         ↓
                 [RTO·RPO 확정]
                         ↓
 [복구전략: 인력·시설·데이터·IT·공급자]
                         ↓
 [DRS: Mirror/Hot/Warm/Cold + Backup + Network]
                         ↓
              [훈련 → 측정 → 개선]
```

## 4. 핵심 설계 내용

| 구분 | 질문 | 설계 포인트 |
| :--- | :--- | :--- |
| BIA | 무엇을 언제까지 살릴 것인가 | 핵심업무, 의존성, MTPD, MBCO |
| RTO/RPO | 시간·데이터 손실을 얼마나 허용할 것인가 | 업무 요구와 기술 목표 분리 |
| DRS | 어떤 비용으로 목표를 구현할 것인가 | 동기/비동기, 자동전환, 지리분산 |
| 백업 | 랜섬웨어에도 복구 가능한가 | 3-2-1-1-0, 불변·오프라인, 복구검증 |
| 운영 | 실제 전환 가능한가 | Runbook, 연락망, 정기 훈련, 복귀절차 |

## 5. 주요 실패요인과 개선

- 전 시스템 동일 등급 → 업무 Tier별 차등 투자
- 문서만 존재하는 BCP → 불시훈련·복구시간 실측
- 백업 성공만 확인 → 복원 성공률·무결성 검증
- 주센터와 동일 위험권역 → 지리·전력·통신 상관위험 분리
- 클라우드 책임 오해 → 공급자 SLA와 고객 복구책임 명확화

## 6. 결론

BCP의 성패는 고가의 DR센터가 아니라 BIA 기반 목표의 타당성과 훈련으로 검증된 실행력에 달려 있다. 비용·복구수준·위험을 균형화한 계층형 회복탄력성이 필요하다.

## 연계 서브노트

- [BCP·BIA·DRS]({{< relref "/docs/subnotes/01_InfoStrategy/bcp-drs-business-continuity" >}})
- [DR 전략과 가용성]({{< relref "/docs/subnotes/04_ComputerSystems/dr-strategy-availability" >}})
