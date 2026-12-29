---
title: "관찰 가능성(Observability)과 Logs·Metrics·Traces"
date: 2026-09-07T23:11:28+09:00
tags: ["소프트웨어공학", "운영관리", "Observability", "로그", "메트릭", "분산추적", "MSA", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (observability-logs-metrics-traces)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "B"
verified_at: "2026-12-13"
weight: 2
---

# [B] 관찰 가능성과 Logs·Metrics·Traces 서브노트

> **두음 머리에 박기 🧠**
> - **로·메·트** (Observability 3대 신호: **로**그, **메**트릭, **트**레이스)
> - **이·원·상** (RCA(근본원인분석) 3단계 흐름: 메트릭으로 **이**상감지 → 트레이스로 **원**인서비스 특정 → 로그로 **상**세원인 규명)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **관찰 가능성(Observability)과 Logs·Metrics·Traces** |
| **정의** | 사전 정의 지표를 감시하는 **모니터링**과 달리, 로그·메트릭·트레이스 등 외부 신호만으로 내부 상태를 추론해 예상치 못한 문제까지 진단하는 시스템 속성이 **관찰 가능성(Observability)**이며, MSA 환경에서 필수적이다. |
| **키워드** | Known-Unknowns vs Unknown-Unknowns, Logs/Metrics/Traces, RCA, 高카디널리티, MSA |
| **개념도** | `[ 메트릭 : 이상감지 ]` → `[ 트레이스 : 원인 서비스·구간(Span) 특정 ]` → `[ 로그 : 상세 에러메시지·스택트레이스 확인 ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`(근본원인분석 RCA 완결)` |
| **구성요소** | 1. **모니터링**: 알려진문제(Known-Unknowns) 탐지, 사전정의 대시보드·임계치 알림, Observability의 부분집합<br>2. **관찰가능성**: 알려지지않은문제(Unknown-Unknowns) 진단, 임의질의(Ad-hoc Query)로 탐색, 모니터링을 포함하는 상위개념<br>3. **로그(Logs)**: 특정시점 이산적 이벤트 상세기록(에러메시지·요청내용), 가장상세하나 검색·연관분석 비용높음<br>4. **메트릭(Metrics)**: 시계열 수치데이터(CPU사용률·요청수·에러율), 집계·추세파악 용이·저장비용낮음, 세부맥락부족<br>5. **분산추적(Traces)**: 요청이 여러 마이크로서비스를 거치는 전체 호출경로·구간별 소요시간(Span), 서비스간 인과관계·병목구간 파악 특화<br>6. **3요소 결합분석 이유**: 메트릭으로 이상감지→트레이스로 원인서비스특정→로그로 상세원인규명, 단일신호로는 "무엇이-어디서-왜" 종합파악 불가 |
| **비교** | **모니터링(Monitoring)**<br>- 질문: "무엇이 잘못되었는가" 사전정의된 답 확인<br>- 데이터: 정형화된 소수지표 위주<br><br>**관찰가능성(Observability)**<br>- 질문: "왜 잘못되었는가" 원인을 능동적으로 탐색<br>- 데이터: 로그·메트릭·트레이스 高카디널리티로 수집·연계 |
| **차별화** | **Observability 실무 정착 전략**<br>1. **[일반적 실무 패턴] RCA 표준플로우 정착**: 메트릭알림→트레이스 드릴다운→로그확인 3단계 SOP화 → MTTR(평균복구시간) 단축<br>2. **[특정 제품 구현] OpenTelemetry 표준수집**: 로그·메트릭·트레이스를 단일 계측표준(OTel)으로 통합수집 → 특정 벤더 종속 탈피<br>3. **[일반적 실무 패턴] 高카디널리티 비용관리**: 전체데이터 무제한수집 대신 샘플링·보존정책 적용 → 저장비용과 진단력 균형 확보 |
