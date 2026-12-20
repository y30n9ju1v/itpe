---
title: "형상·릴리스·배포 통합관리"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "형상관리", "GitOps", "무중단배포", "CICD"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/configuration-management-baseline", "/docs/subnotes/02_SoftwareEngineering/ci-cd", "/docs/subnotes/02_SoftwareEngineering/deployment-strategy"]
---

# 형상·릴리스·배포 통합관리

> **출제 포인트**: 형상관리 4대 활동·기준선, 브랜칭 전략(GitFlow vs TBD), GitOps 기반 무중단 배포 및 DB 스키마 호환(Expand-Contract)까지 일관된 릴리스·배포 파이프라인을 설계하라.

## 1. 답안 개요

**정의**: 형상·릴리스·배포 통합관리는 소스코드·설정·인프라·문서(CI)를 식별·기준선화하고, 자동화된 CI/CD·GitOps 파이프라인과 무중단 배포 전략을 통해 변경을 안전하고 재현 가능하게 운영 환경에 전달·복구하는 체계이다.

**핵심 논지**: 코드 배포 자동화만으로는 무중단·감사 추적성을 보장할 수 없으므로 `형상 4대 활동·기준선 → 브랜칭 전략(GitFlow vs TBD) → 아티팩트 불변화·GitOps 동기화 → 무중단 배포(Blue-Green/Canary/Shadow) + DB Expand-Contract`로 앱과 데이터를 동시 제어해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 빈번한 릴리스 환경, 변경 통제와 배포 안정성 양립 필요성 | 0.4p |
| II. 형상관리·기준선·브랜칭 | 4대 활동(식별·통제·상태보고·감사), 기준선, GitFlow vs TBD | 0.8p |
| III. GitOps·무중단 배포·DB 호환 | Rolling/Blue-Green/Canary/Shadow, GitOps Pull 모델, Expand-Contract | 0.9p |
| IV. 쟁점·개선방안 | 설정 드리프트, DB 롤백 불가, Feature Flag 부채, 배포 게이트 KPI | 0.7p |
| V. 결론 | 선언형·재현 가능·즉시 복구 가능한 현대적 릴리스 체계 제언 | 0.2p |

## 3. 핵심 도식

```text
[SCM / Git Repository]  (코드·IaC·매니페스트 = 단일 진실의 원천 SSOT)
   │  CI (PR 리뷰 · 빌드 · 단위/정적테스트 · 아티팩트 서명·불변 태깅)
   ▼
[Artifact Registry] ──▶ [GitOps Manifest Repo] (환경별 dev/stg/prod 기준선)
                               │  Pull 기반 자동 동기화 & 드리프트 보정
                               ▼  (Argo CD / Flux)
┌──────────────────────────────────────────────────────────────────────┐
│ [Kubernetes / 운영 환경]   무중단 트래픽 전환 (Service Mesh/Ingress) │
│   • Blue-Green: v1(0%) ⇄ v2(100%) 즉시 전환 / 롤백                  │
│   • Canary:     v1(95%) + v2(5%→25%→50%→100%) SLO 기반 점진 확장    │
│   • Shadow:     실트래픽 미러링 → v2 무영향 검증(응답 폐기)         │
└─────────────────────────────────┬────────────────────────────────────┘
                                  ▼  (DB 무중단 호환: Expand → Migrate → Contract)
           [RDBMS: 신규 컬럼 추가 → 이중쓰기/백필 → 구 컬럼 삭제]
```

## 4. 상세 전개

### 4.1 형상관리 4대 활동 및 브랜칭 전략 비교

- **형상관리 4대 활동**: ① **형상 식별**(CI 정의·버전·명명규칙) → ② **형상 통제**(CCB·변경요청/승인·PR) → ③ **형상 상태보고**(변경 이력·기준선 목록 추적) → ④ **형상 감사**(물리적·기능적 일치성 검증). *(주요 기준선: 기능·배분·설계·시험·제품 기준선)*.

| 구분 | GitFlow | Trunk-Based Development (TBD) |
| :--- | :--- | :--- |
| **브랜치 구조** | main·develop·feature·release·hotfix 다수 장기 브랜치 | **단일 main(Trunk)** + 초단기 feature(1~2일) |
| **통합·배포 주기** | 계획된 릴리스(주/월 단위) | **고빈도 CI/CD**(일 수회), Feature Flag 필수 |
| **장점 / 단점** | 멀티 버전·규제 승인 유리 / 병합 충돌·리드타임 증가 | 병합 지옥 제거·DORA 우수 / 높은 자동테스트 성숙도 요구 |
| **적합 환경** | 패키지 SW·금융/공공 정기 릴리스 | 클라우드 네이티브·MSA·SaaS 지속 배포 |

### 4.2 무중단 배포 전략 4종 비교

| 전략 | 전환 방식 | 장점 | 단점·유의사항 |
| :--- | :--- | :--- | :--- |
| **Rolling Update** | 인스턴스 순차 교체 | 추가 인프라 최소 | 구·신버전 혼재(호환 필수), 롤백 속도 상대적 느림 |
| **Blue-Green** | 동일 규모 환경 전환 | **즉시 전환·초고속 롤백** | 인프라 자원 **2배** 필요, DB 스키마 공유 호환 필수 |
| **Canary** | 소량(1~5%)→점진 확장 | **실사용자 위험 최소화**·자동 분석 | 트래픽 라우팅·관측성(SLO) 정밀 구성 필요 |
| **Shadow (Mirror)** | 운영 트래픽 복제·응답 폐기 | **운영 무영향** 성능·정합 검증 | 쓰기(결제·DB) 부작용 격리·비용 증가 |

- **GitOps 4원칙**: 선언적(Declarative) 구성, 버전 관리·불변(Git SSOT), 자동 Pull 반영, 지속적 조정(Drift 자동 복구).
- **DB Expand-Contract 패턴**: ① **Expand**(구·신 호환 컬럼 추가) → ② **Dual-Write & Backfill**(앱 배포·기존 데이터 이관) → ③ **Contract**(구 코드 제거 확인 후 구 컬럼 삭제).

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **환경 간 설정 불일치('내 PC에선 됨')** | 수동 서버 변경·SSH 핫픽스(Drift) | **Immutable 아티팩트(동일 이미지 승격)**, GitOps Pull 자동 복구, 운영 수동변경 차단 |
| **DB 스키마 변경으로 롤백 실패** | 컬럼 삭제·이름 변경을 앱과 동시 배포 | **Expand-Contract** 단계 분리, Flyway/Liquibase 버전 관리·사전 백업 검증 |
| **Feature Flag 방치에 따른 코드 복잡화** | 출시 완료 후에도 조건 분기 미정리 | 플래그별 **만료일(TTL)·소유자** 지정, 정적분석·PR 체크리스트로 정기 제거 |
| **배포 승인 병목과 감사 추적 요구 충돌** | 공공/금융의 수동 결재와 빠른 배포 충돌 | Git 커밋·PR·테스트·서명 이력을 **자동 감사 증적**화, 변경 유형별 위험비례 승인 |
| **Canary 판단의 주관성·과신** | 단순 HTTP 200 여부만 확인 후 확대 | 에러율·P99 지연·비즈니스 지표(결제 성공률) 기반 **자동 분석(Progressive Delivery)** |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: 전통적 **형상관리 4대 활동(식별·통제·상태보고·감사) 및 기준선** 을 현대적 **GitOps·Immutable Infrastructure** 로 연결하여 기술사 전통 문제와 최신 DevOps 문제를 동시에 만족한다.
- **일반적 실무 패턴**: 배포 전략 표(Rolling·Blue-Green·Canary·Shadow)에서 끝나지 않고, 실무 롤백 실패 1순위 원인인 **DB 스키마 변경(Expand-Contract)** 과 **환경 간 동일 아티팩트 승격(Build Once, Deploy Many)** 원칙을 제시한다.
- **답안 제언**: 장기 브랜치 기반 병합 충돌을 줄이기 위해 점진적으로 **TBD + Feature Flag + 자동 Canary(Argo Rollouts 등)** 체계로 이행하고, 변경 실패율(CFR)·롤백 소요시간(MTTR)으로 배포 성숙도를 측정할 것을 제언한다.

## 7. 결론

형상·릴리스·배포 통합관리는 단순한 Git 사용법이나 스크립트가 아니라 운영 변경의 예측 가능성과 복구력을 보증하는 핵심 엔지니어링 규율이다. 기준선 통제·선언형 GitOps·무중단 배포·DB Expand-Contract를 하나의 자동화 파이프라인으로 묶을 때 빠른 출시와 무장애 운영을 동시에 달성할 수 있다.

## 연계 서브노트

- [형상관리와 기준선]({{< relref "/docs/subnotes/02_SoftwareEngineering/configuration-management-baseline" >}})
- [CI/CD (지속적 통합/지속적 배포)]({{< relref "/docs/subnotes/02_SoftwareEngineering/ci-cd" >}})
- [배포 전략 및 무중단 배포]({{< relref "/docs/subnotes/02_SoftwareEngineering/deployment-strategy" >}})
