---
title: "데브옵스, SRE, 플랫폼 엔지니어링"
date: 2026-07-11T11:14:19+09:00
tags: ["소프트웨어공학", "DevOps", "SRE", "플랫폼엔지니어링", "ErrorBudget", "서브노트"]
draft: false
past_exam_refs: ["PECS 134회 (platform-engineering)", "PECS 140회 (chaos-engineering)"]
core_topic_refs: ["se/topic5-1", "se/topic5-2"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 데브옵스, SRE, 플랫폼 엔지니어링 서브노트

> **두음 머리에 박기 🧠**
> - **문·자·린·측·공** (DevOps CALMS: **문**화·**자**동화·**린**·**측**정·**공**유)
> - **지·트·에·포 / CI·CD·CT** (SRE 황금신호: **지**연·**트**래픽·**에**러·**포**화 / MLOps: 통합·배포·**지속학습**)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **DevOps 사상과 SRE 실천법, 플랫폼 엔지니어링** |
| **정의** | 개발·운영 단절을 해소하는 **DevOps** 사상을 SW 공학으로 구현한 **SRE**와, 내부 개발자 플랫폼(IDP)으로 개발팀 인지부하를 줄이는 **플랫폼 엔지니어링** 체계다. |
| **키워드** | CALMS(문·자·린·측·공), SLI/SLO/Error Budget, 4대 황금신호(지·트·에·포), IDP(Golden Path), MLOps |
| **개념도** | `[ 개발자 ] ─셀프서비스→ [ IDP(플랫폼) ] → [ Dev ──CI/CD──▶ Ops ] ←── [ SRE(SLI/SLO) ]` |
| **구성요소** | 1. **SLI/SLO & Error Budget**: 실측(SLI)·목표(SLO)·계약(SLA), 오류예산(`100%-SLO`)으로 배포속도·안정성 균형<br>2. **SRE 4대 황금신호**: 지연시간(Latency), 트래픽(QPS), 에러율(Errors), 포화도(CPU/MEM 임계치)<br>3. **플랫폼 엔지니어링(IDP)**: 인프라·CI/CD 템플릿화 셀프서비스(Golden Path) 제공, 인지부하 절감<br>4. **MLOps & 도구체인**: 데이터→학습→서빙(CI/CD/CT) / Git·Actions·ArgoCD·K8s·Prometheus/Grafana |
| **비교** | **DevOps (사상) vs SRE (실천법)**<br>- DevOps: 사일로 해소·협업 문화(CALMS)<br>- SRE: 운영을 코드로 해결(Toil ≤50%·오류예산 기반)<br><br>**플랫폼 엔지니어링 (도구·제품)**<br>- DevOps/SRE 복잡도를 IDP 셀프서비스로 추상화<br>- 보안·컴플라이언스 내재 Golden Path 제공 |
| **차별화** | 1. **[실무 패턴] Error Budget Freeze**: 오류예산 소진 시 팀 정책에 따라 신규 배포 잠금·안정화 강제 전환<br>2. **[답안 제언] MLOps 드리프트 SLI**: 데이터·컨셉 드리프트를 SLI에 통합해 임계 초과 시 자동 CT 트리거 |
