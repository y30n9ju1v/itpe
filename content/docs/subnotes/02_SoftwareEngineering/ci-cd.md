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
---

# CI/CD 서브노트

> **두음 머리에 박기 🧠**
> - **소·빌·테·패·배·모** (CI/CD 파이프라인 6단계: **소**스, **빌**드, **테**스트, **패**키징, **배**포, **모**니터링)
> - **수·완** (CD 2유형의 사람개입 차이: Continuous Delivery는 **수**동승인 버튼, Continuous Deployment는 **완**전자동)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **CI/CD (Continuous Integration / Continuous Delivery·Deployment)** |
| **정의** | 코드 변경사항을 짧은 주기로 통합·검증하는 **CI(지속적 통합)**와 운영 환경까지 신속·안전하게 전달·배포하는 **CD(지속적 전달·배포)**로 구성된 DevOps 핵심 자동화 방법론이다. |
| **키워드** | Jenkins/GitHub Actions/GitLab CI, Continuous Delivery vs Deployment, 카나리·블루그린, 아티팩트 |
| **개념도** | `[ 소스(커밋/PR) ]` → `[ 빌드(컴파일/아티팩트) ]` → `[ 테스트(단위·통합·SAST) ]` → `[ 패키징(컨테이너이미지) ]` → `[ 배포(카나리/블루그린) ]` → `[ 모니터링(이상시 자동롤백) ]` |
| **구성요소** | 1. **CI**: 짧은주기(수시간) 공유저장소 병합, 병합마다 자동빌드·단위테스트로 통합오류 조기발견<br>2. **Continuous Delivery**: 언제든 배포가능 상태로 자동준비, 운영반영은 수동승인, 리스크낮음<br>3. **Continuous Deployment**: 테스트통과 시 운영환경까지 완전자동배포, 사람개입없음, 리스크높음(강력한 테스트자동화 전제)<br>4. **파이프라인 6단계**: 소스→빌드→테스트→패키징→배포→모니터링<br>5. **기대효과**: 릴리스주기단축(월→일/시간), 품질향상(조기결함발견), 리스크분산(소규모 잦은배포), 피드백루프단축 |
| **비교** | **Continuous Delivery**<br>- 사람개입: 최종배포 버튼 수동클릭<br>- 리스크: 상대적으로 낮음<br><br>**Continuous Deployment**<br>- 사람개입: 없음(완전자동)<br>- 리스크: 높음(강력한 테스트자동화 전제) |
| **차별화** | **CI/CD 성숙도 향상 실무 로드맵**<br>1. **[답안 제언] 단계적 자동화 확대**: Continuous Delivery로 시작 → 테스트커버리지·자동화신뢰도 축적 후 Deployment 전환<br>2. **[일반적 실무 패턴] 배포전략 결합**: CD단계에 카나리/블루그린 결합 → 신버전 점진노출로 장애영향 최소화<br>3. **[답안 제언] DevSecOps 게이트 통합**: 테스트단계에 SAST/SCA 삽입 → 보안취약점 조기차단, 파이프라인 신뢰성 확보 |
