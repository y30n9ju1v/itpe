---
title: "CI/CD (지속적 통합/지속적 배포)"
date: 2026-09-07T23:11:28+09:00
tags: ["소프트웨어공학", "개발방법론", "CI/CD", "DevOps", "파이프라인", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (ci-cd)", "PECS 138회 (mlops-vs-devops)", "PEIM 135회 (devsecops)", "PEIM 136회 (devops-pros-cons)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] CI/CD 서브노트

> **두음 머리에 박기 🧠**
> - **소·빌·테·패·배·모** (파이프라인 6단계: **소**스 → **빌**드 → **테**스트 → **패**키징 → **배**포 → **모**니터링)
> - **수·완** (CD 2유형: Continuous Delivery는 **수**동 승인, Continuous Deployment는 **완**전 자동)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **CI/CD (Continuous Integration / Continuous Delivery·Deployment)** |
| **정의** | 코드 변경을 짧은 주기로 통합·검증하는 **CI(지속적 통합)**와 운영 환경까지 신속·안전하게 전달·배포하는 **CD(지속적 전달·배포)**로 구성된 DevOps 자동화 파이프라인이다. |
| **키워드** | Jenkins/GitHub Actions/ArgoCD, Continuous Delivery vs Deployment, 카나리·블루그린, 아티팩트 |
| **개념도** | `[ 소스(PR) ] → [ 빌드(아티팩트) ] → [ 테스트(단위·SAST) ] → [ 패키징(컨테이너) ] → [ 배포(카나리/블루그린) ] → [ 모니터링·롤백 ]` |
| **구성요소** | 1. **CI(지속적 통합)**: 수시간 단위 공유저장소 병합마다 자동 빌드·단위테스트 수행으로 통합 오류 조기 발견<br>2. **Continuous Delivery**: 언제든 배포 가능 상태로 자동 준비, 운영 반영은 수동 승인(리스크 낮음)<br>3. **Continuous Deployment**: 테스트 통과 시 운영까지 완전 자동 배포(강력한 테스트 자동화 전제)<br>4. **기대효과**: 릴리스 주기 단축(월→일/시간), 조기 결함 발견, 소규모 잦은 배포로 리스크 분산·피드백 단축 |
| **비교** | **Continuous Delivery (지속적 전달)**<br>- 최종 운영 배포 시 사람 승인(수동 클릭) 개입<br>- 리스크 낮음, 규제·금융 환경 적합<br><br>**Continuous Deployment (지속적 배포)**<br>- 사람 개입 없는 완전 자동 운영 반영<br>- 리스크 높음, 고도화된 자동 테스트·롤백 필수 |
| **차별화** | 1. **[답안 제언] 단계적 전환 + 무중단 배포**: Delivery로 시작해 테스트 커버리지 확보 후 Deployment 전환, 카나리·블루그린 결합으로 장애 최소화<br>2. **[실무 패턴] DevSecOps 게이트 통합**: 테스트 단계에 SAST·SCA 보안 게이트 삽입으로 취약점 조기 차단 |
