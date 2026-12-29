---
title: "서버리스 컴퓨팅 (Serverless / FaaS)"
date: 2026-07-11T14:57:27+09:00
tags: ["컴퓨터시스템", "가상화", "서버리스", "FaaS", "클라우드", "서브노트"]
draft: false
past_exam_refs: ["PEIM 136회·PEIM 140회·PECS 140회 (serverless-computing)", "PECS 137회 (cloud-service-types)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 서버리스 컴퓨팅 (Serverless / FaaS) 서브노트

> **두음 머리에 박기 🧠**
> - **I·P·C·F / 인·이·자·사** (클라우드 모델: **I**aaS·**P**aaS·**C**aaS·**F**aaS / 서버리스 4특성: **인**프라추상화·**이**벤트·**자**동확장·**사**용량과금)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **서버리스 컴퓨팅 (Serverless Computing) / FaaS (Function as a Service)** |
| **정의** | 서버 인프라를 직접 관리하지 않고 함수(Function) 단위로 코드를 실행하는 클라우드 모델로, 제공자가 프로비저닝·스케일링을 자동 처리하고 실행량만큼 과금(Pay-per-use)한다. |
| **키워드** | FaaS, IaaS/PaaS/CaaS, 콜드 스타트, 이벤트 트리거, Pay-per-use, Stateless |
| **개념도** | `[이벤트 트리거(HTTP·메시지·스케줄)] → [FaaS 플랫폼: 컨테이너 자동생성(0→N, 첫 호출 콜드스타트)]`<br>`→ [함수 실행(실행시간·메모리 과금)] → [외부 저장소(Stateless → DB/S3 연동)]` |
| **구성요소** | 1. **인프라 추상화·자동 확장**: 서버 프로비저닝·패치 불필요, 요청량 따라 0→N 인스턴스 자동 스케일링(Scale-to-Zero)<br>2. **이벤트 기반·사용량 과금**: HTTP·메시지·스케줄 트리거로 실행, 실행시간·메모리만 과금(유휴 비용 없음)<br>3. **서비스 모델 계층**: IaaS(OS 관리, EC2) → PaaS(앱 코드, Beanstalk) → CaaS(컨테이너, EKS) → **FaaS(함수 코드, Lambda)**<br>4. **주요 제약**: 첫 호출 시 콜드 스타트(수백ms~수초), 실행시간 제한, Stateless(외부 상태저장 필수), 벤더 종속 |
| **비교** | **컨테이너 기반 (CaaS / K8s)**<br>- 관리·과금: 장시간 상주 컨테이너 / 가동시간 기준(유휴도 과금)<br>- 상태: 볼륨 마운트로 로컬 상태 유지 가능<br><br>**서버리스 (FaaS)**<br>- 관리·과금: 요청별 함수 컨테이너 / 실행시간·메모리만 과금<br>- 상태: Stateless 원칙, 외부 DB·객체스토리지 필수 |
| **차별화** | 1. **[실무 패턴] 콜드 스타트 완화**: 예측 가능 트래픽 구간은 Provisioned Concurrency로 워밍업, 급증 구간만 온디맨드 하이브리드 구성<br>2. **[답안 제언] 벤더 종속 회피**: Knative·Serverless Framework 등 추상화 계층 도입으로 멀티클라우드(Lambda/Cloud Functions) 이식성 확보 |
