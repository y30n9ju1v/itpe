---
title: "MLOps와 DevOps 비교"
date: 2026-07-11T11:37:46+09:00
tags: ["소프트웨어공학", "개발방법론", "MLOps", "DevOps", "CT", "드리프트", "서브노트"]
draft: false
past_exam_refs: ["PECS 138회 (mlops-vs-devops)", "PECS 134회 (platform-engineering)", "PECS 140회 (ci-cd)", "PEIM 136회 (devops-pros-cons)"]
core_topic_refs: ["algo/topic16-2", "algo/topic16-1"]
source_status: "기출+핵토 통합"
priority: "B"
verified_at: "2026-12-13"
weight: 2
---

# [B] MLOps와 DevOps 비교 서브노트

> **두음 머리에 박기 🧠**
> - **CI·CD·CT** (MLOps 3대 파이프라인: **CI** 지속적 통합, **CD** 지속적 배포, **CT** 지속적 학습 — DevOps 대비 CT 추가)
> - **M·A·L** (3대 Ops 분화: **M**LOps(ML모델 운영), **A**IOps(IT운영 AI적용), **L**LMOps(LLM 특화 확장))
> - **0·1·2** (Google MLOps 성숙도 3단계: **0**수동, **1**CT 자동화, **2**CI/CD+CT 완전 자동화)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **MLOps(Machine Learning Operations)와 DevOps 비교** |
| **정의** | 코드 개발·운영을 통합하는 DevOps에 데이터·모델의 **지속적 학습(CT)**을 결합한 **MLOps**, IT 운영에 AI를 적용하는 **AIOps**, 프롬프트·환각·토큰 비용까지 관리하는 **LLMOps**로 확장되는 AI 운영 방법론이다. |
| **키워드** | CI/CD/CT, 데이터·개념 드리프트, Feature Store, Model Registry, AIOps(RCA), LLMOps(프롬프트·환각) |
| **개념도** | `[ 데이터 수집/검증 ] → [ Feature Store ] → [ 모델 학습(CT) ] → [ 모델 평가/검증 ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[ Model Registry ] → [ 모델 배포(CI/CD) ] → [ 모니터링(드리프트 감지) ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`│`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼ (재트리거)`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`[ 모델 학습(CT) ]로 회귀` |
| **구성요소** | 1. **버전관리·재배포 트리거**: 코드+데이터(DVC)+모델 3종 버전관리, 데이터·개념 드리프트 감지 시 CT 자동 재트리거<br>2. **핵심 저장소**: Feature Store(학습·서빙 피처 공유), Model Registry(모델 버전·메타데이터 관리)<br>3. **AIOps**: IT 운영 로그·메트릭·트레이스를 AI로 분석해 이상탐지·근본원인분석(RCA)·장애 자동복구<br>4. **LLMOps**: LLM 특화 MLOps 확장 — 프롬프트 버전관리, RAG 파이프라인, 환각률·토큰 비용·가드레일 관리 |
| **비교** | **DevOps**<br>- **대상**: 애플리케이션 코드<br>- **테스트**: 유닛·통합 테스트<br>- **모니터링**: 서버 상태, 에러율<br>- **핵심 파이프라인**: CI/CD<br><br>**MLOps**<br>- **대상**: ML 코드 + 데이터 + 모델<br>- **테스트**: 유닛 테스트 + 데이터 유효성 + 모델 평가<br>- **모니터링**: 모델 성능 드리프트, 데이터 드리프트<br>- **핵심 파이프라인**: CI/CD + **CT**(지속적 학습) |
| **차별화** | **MLOps 성숙도 향상 및 DevOps 조직 통합 전략**<br>1. **[답안 제언] 성숙도 단계적 도입**: Lv0(수동실험/배포) → Lv1(CT파이프라인 자동화, 실험-프로덕션 패리티) → Lv2(코드변경 시 CI/CD/CT 전체자동) 로드맵<br>2. **[일반적 실무 패턴] 드리프트 기반 SLI 통합**: SRE 4대 황금신호(지연·트래픽·에러·포화)+데이터/개념 드리프트 지표 → 자동 CT 트리거 연계<br>3. **[답안 제언] A/B 테스트 모델 배포**: 신규·기존 모델 동시서빙 → A/B 성능비교 → 트래픽 단계적 전환(카나리) |
