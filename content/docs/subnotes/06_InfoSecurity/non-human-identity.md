---
title: "비인간 신원(NHI, Non-Human Identities) 보안 취약점"
date: 2026-09-07T23:12:11+09:00
tags: ["보안", "NHI", "비인간신원", "서비스계정", "API키", "IAM", "서브노트"]
draft: false
past_exam_refs: ["PEIM 140회 (non-human-identity)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "C"
verified_at: "2026-12-13"
weight: 3
---

# [C] 비인간 신원(NHI, Non-Human Identities) 보안 취약점 서브노트

> **두음 머리에 박기 🧠**
> - **가·과·하·순·오·공** (NHI 6대 취약점: **가**시성부족(Shadow NHI), **과**도한권한, **하**드코딩(자격증명), **순**환미흡, **오**케스트레이션부재(생명주기관리부재), **공**급망전파)
> - **인·최·동·시·생·이** (NHI 6대 대응: **인**벤토리구축, **최**소권한원칙, **동**적자격증명, **시**크릿관리솔루션, **생**명주기관리, **이**상행위탐지)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **비인간 신원(NHI, Non-Human Identities) 보안 취약점** |
| **정의** | 사람이 아닌 애플리케이션·서비스계정·API키·봇·AI 에이전트가 시스템 접근에 사용하는 디지털 신원이다. 클라우드·MSA·AI 에이전트 확산으로 수량이 급증하며 관리 사각지대와 공격 표면이 확대되고 있다. |
| **키워드** | Shadow NHI, Over-privilege, Secret Hardcoding, Short-lived Token, Vault, Deprovisioning |
| **개념도** | **[ NHI 생명주기와 취약점 발생 지점 ]**<br>`[ 발급 ] ──➔ [ 사용(권한부여) ] ──➔ [ 순환/갱신 ] ──➔ [ 폐기(퇴사·서비스종료) ]`<br>&nbsp;&nbsp;&nbsp;`▲가시성부족`&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▲과도한권한·하드코딩`&nbsp;&nbsp;&nbsp;`▲순환미흡`&nbsp;&nbsp;&nbsp;&nbsp;`▲오케스트레이션부재(잔존신원)`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼ 침해시 공급망전파(레터럴무브먼트)로 확산` |
| **구성요소** | 1. **NHI 6대 유형**: 서비스계정(앱·서버간 인증), API키/시크릿(프로그램적 접근토큰), 워크로드신원(컨테이너·서버리스), AI에이전트신원(자율행동 자격증명), IoT디바이스신원(인증서기반), CI/CD파이프라인토큰(빌드·배포자동화)<br>2. **6대 취약점**: 가시성부족(개발자 임의생성 미등록키), 과도한권한(최소권한 미적용), 자격증명하드코딩(소스·설정파일 평문저장), 순환미흡(장기미변경 정적자격증명), 오케스트레이션부재(발급-폐기 생명주기관리 미비), 공급망전파(침해NHI 통한 연계시스템 확산)<br>3. **6대 대응**: NHI인벤토리(전사 자동탐지·목록화), 최소권한(RBAC), 동적자격증명(단기토큰+자동순환), 시크릿관리솔루션(Vault·Secrets Manager 중앙화), 생명주기관리(발급-모니터링-자동폐기), 이상행위탐지(비정상접근 실시간모니터링) |
| **비교** | **사람 신원(Human Identity)**<br>- 관리체계: MFA·SSO 등 성숙한 IAM 프로세스 적용<br>- 수량/가시성: 상대적으로 소수, 중앙관리 용이<br><br>**비인간 신원(NHI)**<br>- 관리체계: 정적 자격증명·수동발급 관행 잔존, 관리 사각지대 큼<br>- 수량/가시성: 사람신원 압도적 초과, Shadow NHI로 가시성 낮음 |
| **차별화** | **클라우드 네이티브 환경 NHI 거버넌스 실무 전략**<br>1. **[일반적 실무 패턴] 전사 NHI 디스커버리 우선 실행**: 미등록 API키·서비스계정 자동스캔 → 가시성 확보가 모든 대응의 선행조건<br>2. **[답안 제언] 동적자격증명 전환 로드맵**: 정적 API키→단기토큰(Short-lived)+자동순환 단계적 전환 → 탈취시 악용시간창 최소화<br>3. **[일반적 실무 패턴] AI에이전트 신원 특화통제**: MCP 등 AI도구 접근권한을 별도 NHI 클래스로 분류 → 샌드박싱·행동로깅과 결합해 공급망전파 차단 |
