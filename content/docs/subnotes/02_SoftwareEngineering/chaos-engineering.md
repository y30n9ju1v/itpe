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
---

# 카오스 엔지니어링 서브노트

> **두음 머리에 박기 🧠**
> - **정·가·주·관** (카오스 엔지니어링 4단계: **정**상상태 정의, **가**설 수립, 장애 **주**입, **관**찰·학습)
> - **인·네·리·의** (장애주입 실험 4유형: **인**프라 장애, **네**트워크 장애, **리**소스 고갈, **의**존성 장애)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **카오스 엔지니어링(Chaos Engineering)** |
| **정의** | "장애는 필연적으로 발생한다"는 전제로 Netflix Chaos Monkey에서 유래했으며, 운영 중인 분산 시스템에 의도적으로 장애를 주입해 복원력(Resilience)을 사전 검증하는 실천 방법론이다. |
| **키워드** | Fault Injection, Steady State, Blast Radius, Chaos Monkey/Gremlin, SRE |
| **개념도** | `[ 정상상태 정의 (응답시간·에러율 지표) ]` → `[ 가설 수립 ("장애발생해도 정상유지") ]` → `[ 실제 장애주입(운영/스테이징) ]` → `[ 결과관찰·학습(가설-실제 차이분석) ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▲ 시스템 개선 반영 (반복 루프)` |
| **구성요소** | 1. **정상상태정의(Steady State)**: 응답시간·에러율 등 측정가능지표 설정<br>2. **가설수립**: "이 장애가 발생해도 정상상태가 유지될 것"이라는 가설설정<br>3. **실제장애주입**: 운영/스테이징 환경에 실제유사 장애유발<br>4. **결과관찰·학습**: 가설-실제결과 차이분석, 시스템개선<br>5. **실험유형**: 인프라장애(인스턴스종료·AZ차단), 네트워크장애(지연·패킷손실), 리소스고갈(CPU/메모리급증), 의존성장애(API응답지연)<br>6. **도구**: Chaos Monkey(Netflix, 무작위종료), Gremlin(상용플랫폼), Litmus Chaos(K8s네이티브), AWS FIS(관리형)<br>7. **모범사례**: 최소 Blast Radius부터 점진확대, 운영환경 실험(스테이징은 트래픽재현 한계), 자동롤백 장치 필수 |
| **비교** | **카오스 엔지니어링**<br>- 방식: 상시·무작위·운영환경<br>- 목적: 상시취약점 능동발견<br><br>**전통적 DR(재해복구) 훈련**<br>- 방식: 계획된 시나리오, 정기(연 1~2회)<br>- 목적: 사전공지된 복구절차 검증 |
| **차별화** | **카오스 엔지니어링 실무 정착 전략**<br>1. **[답안 제언] 단계적 Blast Radius 확대**: 단일인스턴스 → AZ전체 → 리전 순으로 영향범위 점진확대·사전제한<br>2. **[일반적 실무 패턴] SRE 오류예산 연계**: 카오스실험 결과를 SLO/Error Budget 지표와 연동 → 실험강도 자동조절<br>3. **[일반적 실무 패턴] GameDay 문화 정착**: 정기 장애대응훈련(GameDay)으로 팀 대응숙련도 제고, Observability 도구 결합 필수 |
