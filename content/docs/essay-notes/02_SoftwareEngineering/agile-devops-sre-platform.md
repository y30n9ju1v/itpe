---
title: "Agile·DevOps·SRE·플랫폼 엔지니어링"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "DevOps", "SRE", "플랫폼엔지니어링", "DORA"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/agile-sw-development", "/docs/subnotes/02_SoftwareEngineering/devops-sre-platform", "/docs/subnotes/02_SoftwareEngineering/observability-logs-metrics-traces"]
---

# Agile·DevOps·SRE·플랫폼 엔지니어링

> **출제 포인트**: Agile·DevOps·SRE·플랫폼 엔지니어링의 상호 관계와 진화를 비교하고, DORA 4대 지표·Team Topologies·Error Budget·관측성 기반의 현대적 SW 전달 체계를 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: Agile(반복 가치전달), DevOps(협업·자동화 CALMS), SRE(SW 공학 신뢰성 운영), 플랫폼 엔지니어링(IDP 셀프서비스·인지부하 경감)의 상호 보완 체계다.
- **핵심 논지**: 팀별 개별 도구 구축은 인지부하를 폭증시키므로 `Agile + DevOps(CALMS) + SRE(Error Budget) + PE(IDP Golden Path)`를 계층 통합하고 OTel·DORA 4지표로 속도·안정성을 동시 최적화해야 함.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 속도·안정성 충돌, Agile→DevOps→SRE→PE 진화 | 0.4p |
| II. 4대 체계·Team Topologies | Agile/DevOps/SRE/PE 비교, CALMS, 4팀·3상호작용 | 0.8p |
| III. SRE·관측성·DORA | SLI/SLO·Error Budget, Postmortem, OTel·DORA 4지표 | 0.9p |
| IV. 쟁점·개선방안 | Wagile·Toil·골든케이지·DORA 게임화 대응 | 0.7p |
| V. 결론 | 제품형 플랫폼(IDP) 전환 제언 | 0.2p |

## 2. 핵심 도식

```text
[Stream-aligned (Agile)] ── X-as-a-Service ──▶ [Platform: IDP Golden Path]
  백로그→CI/CD→배포 ◀──── Enabling(코칭) ──── [SRE: SLI/SLO·Error Budget]
            └─▶ [OpenTelemetry: Logs·Metrics·Traces] ─▶ [DORA: DF·LT·CFR·MTTR]
```

## 3. 핵심 전개

### 3.1 4대 체계 비교 및 Team Topologies

| 구분 | Agile | DevOps | SRE | 플랫폼 엔지니어링 |
| :--- | :--- | :--- | :--- | :--- |
| **핵심 문제** | 변화 요구·느린 출시 | Dev-Ops 사일로 | 안정성 충돌·Toil | 클라우드 인지부하 |
| **원리·모델** | Scrum/Kanban | **CALMS** | **SLI/SLO·Error Budget** | **IDP·Golden Path** |
| **팀 유형** | Stream-aligned | Collaboration | Enabling/Complicated | Platform(XaaS) |

### 3.2 DORA 4지표 및 Error Budget Policy

- **DORA 4지표**: 속도(**배포빈도 DF** 일 수회, **리드타임 LT** <1일) + 안정성(**변경실패율 CFR** <15%/엘리트 <5%, **복구시간 MTTR** <1시간).
- **Error Budget**: `100% - SLO` (99.9% → 월 43.8분). 소진 시 신규 배포 동결·안정화 강제 투입 + **Blameless Postmortem**으로 근본원인 학습.

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **Wagile·운영 과부하** | 고정 결재 유지 / 자동화 없는 운영 전가 | 제품 고정팀·유연 예산 + **IDP Golden Path**·SRE Toil ≤50% 통제 |
| **IDP 관료화('골든 케이지')** | 플랫폼 팀 단절·일방 강제 | **Platform-as-a-Product** 운영, 개발자 경험(DX)·채택률 KPI |
| **DORA 게임화·추적 공백** | 커밋 쪼개기 / 관측 도구 파편화 | **4지표 동시 측정** + **OpenTelemetry(`Trace ID`)**·번레이트 경보 |

## 5. 차별화 및 결론

- **차별화**: ① DORA·CALMS·Team Topologies(4유형·3상호작용)·OTel 단일 통합 ② Error Budget을 **배포 동결 자동 거버넌스**로 구체화 ③ PE를 인지부하 해소·SRE 가드레일 코드화 기반으로 정의.
- **결론**: IDP 골든 패스·SRE Error Budget·OTel·DORA가 폐루프를 닫을 때 속도와 안정성을 겸비한 고성과 조직이 완성된다.

## 연계 서브노트

- [애자일 개발방법론]({{< relref "/docs/subnotes/02_SoftwareEngineering/agile-sw-development" >}})
- [데브옵스, SRE, 플랫폼 엔지니어링]({{< relref "/docs/subnotes/02_SoftwareEngineering/devops-sre-platform" >}})
- [관찰 가능성(Observability)과 Logs·Metrics·Traces]({{< relref "/docs/subnotes/02_SoftwareEngineering/observability-logs-metrics-traces" >}})
