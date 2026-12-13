---
title: "CI/CD (지속적 통합/지속적 배포)"
date: 2026-09-07T22:56:39+09:00
tags: ["pecs", "시스템소프트웨어및응용소프트웨어", "개발방법론", "CI/CD", "DevOps", "자동화", "파이프라인"]
draft: false
exam_pecs: ["140회"]
---

## 개요

CI/CD는 소프트웨어 변경사항을 자주 통합·검증하고(CI: Continuous Integration) 신속하고 안전하게 운영 환경까지 배포·전달하는(CD: Continuous Delivery/Deployment) DevOps 핵심 실천 방법론이다. 코드 병합부터 배포까지 전 과정을 자동화하여 릴리스 주기를 단축한다.

## 핵심 내용

### CI (Continuous Integration, 지속적 통합)

- 개발자가 코드를 짧은 주기(수시간 단위)로 공유 저장소에 병합
- 병합 시마다 자동 빌드·단위테스트 실행 → 통합 오류 조기 발견
- 핵심 도구: Jenkins, GitHub Actions, GitLab CI

### CD (Continuous Delivery vs Continuous Deployment)

| 구분 | Continuous Delivery(지속적 전달) | Continuous Deployment(지속적 배포) |
|------|-----------------------------------|-------------------------------------|
| 정의 | 언제든 배포 가능한 상태로 자동 준비, 실제 운영 반영은 수동 승인 | 테스트 통과 시 운영 환경까지 완전 자동 배포 |
| 사람 개입 | 최종 배포 버튼은 사람이 클릭 | 개입 없음 (완전 자동) |
| 리스크 | 상대적으로 낮음 | 높음(강력한 테스트 자동화 전제) |

### CI/CD 파이프라인 단계

1. **소스(Source)**: 코드 커밋·PR 트리거
2. **빌드(Build)**: 컴파일, 의존성 설치, 아티팩트 생성
3. **테스트(Test)**: 단위·통합·정적분석(SAST) 자동 실행
4. **패키징(Package)**: 컨테이너 이미지·배포 아티팩트 생성
5. **배포(Deploy)**: 스테이징 → 운영 환경 배포(카나리, 블루-그린 등)
6. **모니터링(Monitor)**: 배포 후 상태 관찰, 문제 시 자동 롤백

### 기대 효과

| 효과 | 설명 |
|------|------|
| 릴리스 주기 단축 | 수개월 → 일/시간 단위 배포 가능 |
| 품질 향상 | 조기 결함 발견으로 수정 비용 절감 |
| 리스크 분산 | 소규모 변경을 자주 배포하여 장애 영향 최소화 |
| 피드백 루프 단축 | 개발-테스트-배포 반복 가속화 |

## 실무 적용 예시

GitHub Actions로 PR 생성 시 자동 빌드·테스트를 수행하고, main 브랜치 병합 시 컨테이너 이미지를 빌드해 쿠버네티스 클러스터에 카나리 배포하는 파이프라인을 구성한다.

## 출제 포인트

- CI와 CD(Delivery/Deployment)의 차이 명확히 구분
- 파이프라인 단계별 활동과 자동화 대상
- DevOps 문화와 CI/CD의 관계

## 연관 개념

- [DevOps 장단점]({{< relref "/docs/past-exams/02_SoftwareEngineering/01_Dev_Methodology/devops-pros-cons" >}}) — CI/CD를 실현하는 문화·조직 방법론
- [배포 전략]({{< relref "/docs/past-exams/02_SoftwareEngineering/03_Implementation_Testing/deployment-strategy" >}}) — 블루-그린·카나리 등 CD 단계의 구체적 배포 기법
- [DevSecOps]({{< relref "/docs/past-exams/02_SoftwareEngineering/01_Dev_Methodology/devsecops" >}}) — CI/CD 파이프라인에 보안 검증을 통합

## 참고 기출

- 140회 1교시 4번 (PECS)
