---
title: "ELK 스택 (Elasticsearch, Logstash, Kibana)"
date: 2026-12-13T22:25:00+09:00
tags: ["자료처리", "ELK", "Elasticsearch", "Logstash", "Kibana", "로그분석", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: []
source_status: "표준·기본서 보강"
priority: "C"
verified_at: "2026-12-13"
weight: 3
---

# [C] ELK 스택 (Elasticsearch, Logstash, Kibana) 서브노트

> **두음 머리에 박기 🧠**
> - **비·로·엘·키** (Elastic Stack 4단계 흐름: **비**츠 경량수집 ➔ **로**그스태시 정제 ➔ **엘**라스틱서치 색인 ➔ **키**바나 시각화)
> - **역·샤·레** (Elasticsearch 핵심 구조: **역**색인 Inverted Index, **샤**드 분산, **레**플리카 고가용성)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **ELK 스택 (Elasticsearch, Logstash, Kibana)** |
| **정의** | 분산 검색엔진 Elasticsearch, 로그 수집·변환 파이프라인 Logstash, 시각화 대시보드 Kibana를 결합해 대규모 시스템 로그와 비정형 데이터를 실시간 수집·검색·분석하는 오픈소스 플랫폼 |
| **키워드** | ELK Stack, Elasticsearch, Logstash, Kibana, Beats, 역색인(Inverted Index), 샤드·레플리카 |
| **개념도** | `[서버/앱 로그]` → `[Beats(경량수집)]` → `[Logstash(필터·변환)]` → `[Elasticsearch(역색인·저장)]` → `[Kibana(대시보드·알림)]` |
| **구성요소** | 1. **Elasticsearch**: Apache Lucene 기반 분산 검색엔진, 역색인(Inverted Index)·REST API·샤딩/복제 지원<br>2. **Logstash**: Input→Filter(Grok 파싱)→Output 파이프라인으로 이기종 로그 수집·정규화<br>3. **Kibana**: 실시간 검색, 차트·대시보드 시각화, 이상 탐지 및 알림(Alerting)<br>4. **Beats (Elastic Stack 확장)**: Filebeat·Metricbeat 등 에이전트 경량 수집(Logstash 부하 분산) |
| **비교** | **RDBMS (LIKE 검색)**<br>- 구조/성능: B-Tree 중심, 대용량 전문(Full-Text) 검색 시 풀스캔 저하<br><br>**Elasticsearch (역색인)**<br>- 구조/성능: 토큰→문서ID 역색인 구조로 수억 건 로그 밀리초 단위 실시간 검색 |
| **차별화** | 1. **[특정 제품 구현] 대규모 버퍼링 아키텍처**: Beats→Kafka→Logstash→ES 구조로 트래픽 폭증 시 로그 유실 방지<br>2. **[일반적 실무 패턴] SIEM·Observability 확장**: 보안 로그 상관분석(Elastic SIEM) 및 APM 통합 관제 활용 |
