---
title: "SW 테스트 기초 및 원칙"
date: 2026-07-11T11:14:19+09:00
tags: ["소프트웨어공학", "SW테스트", "테스트7원칙", "V모델", "RBT", "IEEE829", "회귀테스트", "서브노트"]
draft: false
past_exam_refs: ["PEIM 134회·PEIM 139회 (sw-testing)"]
core_topic_refs: ["se/topic8-1", "se/topic9-3"]
source_status: "기출+핵토 통합"
priority: "B"
verified_at: "2026-12-13"
weight: 2
---

# [B] SW 테스트 기초 및 원칙 서브노트

> **두음 머리에 박기 🧠**
> - **결·완·초·의·가·살·정** (테스트 7원칙: **결**함존재, **완**벽불가, **초**기테스팅, 결함 **의**집, **가**짜약오류, **살**충제, **정**황의존)
> - **단·통·시·인** (테스트 단계 V-모델: **단**위 ➔ **통**합 ➔ **시**스템 ➔ **인**수 테스트)
> - **드·스** (통합 테스트 필요 모듈: 상향식 통합은 **드**라이버 Driver, 하향식 통합은 **스**텁 Stub)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **소프트웨어 테스팅 기초 원칙, V-모델 및 리스크 기반 테스팅 (RBT)** |
| **정의** | 고품질 소프트웨어 확보를 위해 **테스트 7원칙**을 바탕으로 SDLC에 대응하는 **V-모델(단·통·시·인)** 검증을 수행하고, 리스크(발생가능성×영향도) 기준으로 테스트 자원을 배분하는 활동이다. |
| **키워드** | 테스트 7원칙, V-모델 (단·통·시·인), 통합테스트 (상향식/하향식), Stub & Driver, RBT (리스크 기반 테스팅) |
| **개념도** | `[ 요구사항 정의 ] ───────────────────────────── [ 인수 테스트 (사용자) ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;`│ (분석)`&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▲`<br>&nbsp;&nbsp;&nbsp;&nbsp;`▼ [ 시스템 설계 ] ───────────────────────── [ 시스템 테스트 (비기능) ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;`│ (설계)`&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▲`<br>&nbsp;&nbsp;&nbsp;&nbsp;`▼ [ 상세 설계 ] ───────────────────── [ 통합 테스트 (스텁/드라이버) ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;`│ (구현)`&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▲`<br>&nbsp;&nbsp;&nbsp;&nbsp;`└─➔ [ 프로그램 구현 ] ────────────── [ 단위 테스트 (화이트박스) ]` |
| **구성요소** | 1. **테스트 7원칙(결·완·초·의·가·살·정)**: 결함존재증명, 완벽불가, 초기수행, 결함의집, 가짜약의오류, 살충제패러독스, 정황의존<br>2. **V-모델 테스트 단계**: 단위(모듈단위), 통합(모듈간 인터페이스), 시스템(기능/비기능 전반), 인수(계약만족·인도여부)<br>3. **통합 테스트 도구**: 하향식(상위부터, 깊이/넓이우선, Stub필요) vs 상향식(하위부터, Driver필요)<br>4. **RBT(Risk Based Testing)**: 리스크매트릭스(영향도×발생가능성) 기준 우선순위·강도 결정<br>5. **테스트 용이성(ISO 25010 유지보수성 하위특성)**: 관찰가능성(로깅), 제어가능성(DI/Mock), 분리가능성(SRP), 이해가능성(문서화), 자동화가능성(표준인터페이스)<br>6. **ISO/IEC/IEEE 29119-3(구 IEEE 829) 문서체계**: 테스트계획서→설계명세→케이스명세→절차명세→결과보고서<br>7. **회귀 테스트**: 변경(버그수정·기능추가·리팩토링) 후 기존기능 손상여부 검증; 변경영향분석(의존성그래프·커버리지맵)으로 재실행대상 선별(전체/선택적/우선순위), CI/CD 연계 자동화 |
| **비교** | **하향식 통합 (Top-Down)**<br>- 필요모듈: Stub(하위모듈 미구현 시 모방 가상수신모듈)<br>- 특징: 메인로직 조기발견, 상위인터페이스 조기검증, 깊이/넓이우선 탐색<br><br>**상향식 통합 (Bottom-Up)**<br>- 필요모듈: Driver(상위모듈 없을 시 하위모듈 구동 가상제어모듈)<br>- 특징: 하위모듈 상세테스트 가능, 시스템통합 상태파악 지연<br><br>**회귀 테스트 재실행 전략**<br>- 전체재실행: 신뢰성↑ 비용↑ / 선택적: 변경영향분석 기반 최소대상 / 우선순위: 결함발견율 높은 케이스부터 |
| **차별화** | **살충제 패러독스 극복 및 실무 RBT 자원 효율화 방안**<br>1. **[일반적 실무 패턴] Mutation Testing 도입**: 회귀테스트에 뮤테이션(고의 결함주입 코드버전) 주기적 실행 → 결함탐지율 재평가·리팩토링, 살충제 패러독스 극복<br>2. **[일반적 실무 패턴] RBT 기반 자원배분**: 영향도×발생빈도 정량화 → High-Risk 20% 영역에 시간/비용 80% 집중, Low-Risk는 Smoke Test 대체<br>3. **[특정 제품 구현] Stub/Driver 가상화**: MSA 분산환경 병목 회피 → API 가상화도구(WireMock 등)로 개발 오버헤드 단축<br>4. **[표준·공식 권고] 설계단계 테스트 용이성 내재화**: DI/Mock→제어가능성, 로깅/모니터링→관찰가능성 반영, ISO/IEC/IEEE 29119-3(구 IEEE 829) 문서화·회귀자동화 난이도 저감 |
