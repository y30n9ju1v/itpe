---
title: "카오스 엔지니어링 (Chaos Engineering)"
date: 2026-09-07T23:11:28+09:00
tags: ["소프트웨어공학", "운영관리", "카오스엔지니어링", "SRE", "장애복원력", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (chaos-engineering)", "PECS 134회 (platform-engineering)", "PEIM 135회·PEIM 140회 (prompt-engineering)", "PEIM 140회 (harness-engineering)"]
core_topic_refs: ["se/topic5-2"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 카오스 엔지니어링 서브노트

> **두음 머리에 박기 🧠**
> - **정·가·주·관** (카오스 4단계: **정**상상태 정의 → **가**설 수립 → 장애 **주**입 → **관**찰·학습)
> - **인·네·리·의** (장애주입 4유형: **인**프라 장애, **네**트워크 장애, **리**소스 고갈, **의**존성 장애)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **카오스 엔지니어링(Chaos Engineering)** |
| **정의** | "장애는 필연적"이라는 전제로 운영 중인 분산 시스템에 의도적 장애를 주입(Fault Injection)하여 시스템 복원력(Resilience)을 사전 검증하는 실천 방법론이다. |
| **키워드** | Fault Injection, Steady State, Blast Radius, Chaos Monkey/Litmus, SRE Error Budget |
| **개념도** | `[ 정상상태 정의(SLI) ] → [ 가설 수립 ] → [ 장애 주입(인·네·리·의) ] → [ 관찰·학습 및 개선 ] ↺` |
| **구성요소** | 1. **수행 4단계(정·가·주·관)**: 정상상태(응답시간·에러율) 정의 → 유지 가설 수립 → 운영/스테이징 장애 주입 → 차이 분석·개선<br>2. **실험 4유형(인·네·리·의)**: 인프라(인스턴스 종료·AZ 차단), 네트워크(지연·손실), 리소스(CPU/MEM 고갈), 의존성(API 지연)<br>3. **주요 도구**: Chaos Monkey(Netflix), Gremlin(상용), Litmus Chaos(K8s 네이티브), AWS FIS(관리형)<br>4. **실행 원칙**: 최소 Blast Radius부터 점진 확대, 실제 운영환경 실험 권장, 이상 시 자동 롤백(Abort) 장치 필수 |
| **비교** | **카오스 엔지니어링**<br>- 방식: 상시·무작위·운영환경 중심<br>- 목적: 미지의 취약점 능동 발굴·복원력 강화<br><br>**전통적 DR(재해복구) 훈련**<br>- 방식: 계획된 시나리오, 정기(연 1~2회)<br>- 목적: 사전 공지된 복구 절차·RTO 검증 |
| **차별화** | 1. **[답안 제언] Blast Radius 단계 확대·SRE 연계**: 단일 인스턴스→AZ→리전 순 확대, Error Budget 소진 시 실험 강도 자동 제한<br>2. **[실무 패턴] GameDay 문화·Observability 결합**: 정기 장애대응 훈련(GameDay)과 메트릭·트레이싱 도구 결합으로 팀 대응력 내재화 |
