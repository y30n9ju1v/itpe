---
title: "DevSecOps와 소프트웨어 보안 품질"
date: 2026-07-11T11:37:46+09:00
tags: ["소프트웨어공학", "SW품질", "DevSecOps", "SAST", "DAST", "SCA", "보안자동화", "보안설계기준", "보안약점", "서브노트"]
draft: false
past_exam_refs: ["PEIM 135회 (devsecops)", "PEIM 136회·PECS 140회 (sw-security-quality)", "PECS 134회·PECS 137회 (sp-software-process-quality)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] DevSecOps와 소프트웨어 보안 품질 서브노트

> **두음 머리에 박기 🧠**
> - **기·무·부·책·인** (ISO/IEC 25010 보안성: **기**밀·**무**결·**부**인방지·**책**임추적·**인**증)
> - **인·접·암·로** (행안부 보안설계 4유형: **인**증·권한, **접**근통제, **암**호화, **로**깅·예외)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **DevSecOps 기반 CI/CD 보안과 SW 보안 품질** |
| **정의** | Shift Left 원칙으로 파이프라인 초기부터 보안 검사를 자동화하는 DevSecOps를 통해 ISO/IEC 25010 보안성(기·무·부·책·인)을 내재화하는 체계다. |
| **키워드** | Shift Left, SAST/DAST/SCA/IAST, Security Gate, STRIDE, 보안설계(4유형)·약점(7유형) |
| **개념도** | `[ 설계: STRIDE ] → [ CI: SAST+SCA ] → [ CD: DAST+IaC ] → [ 운영: RASP/SIEM ] (Critical 차단)` |
| **구성요소** | 1. **4대 도구**: SAST(정적·SonarQube), DAST(동적·ZAP), SCA(오픈소스·Snyk), IAST(런타임 계측)<br>2. **보안 게이트**: Critical 즉시 차단, High 승인 필요, Medium 이하 리포트(Policy as Code)<br>3. **보안설계 기준(4유형)**: 인증·권한관리, 접근통제, 암호화, 보안이벤트 로깅·예외처리<br>4. **보안약점 제거(7유형)**: 입력검증(SQLi/XSS), 보안기능, 시간·상태(TOCTOU), 에러처리, 코드오류, 캡슐화, API 오용 |
| **비교** | **SAST (정적·Shift Left 핵심)**<br>- 소스·바이너리 대상, 빌드 단계 수행<br>- 조기 발견·저비용이나 오탐 다수<br><br>**DAST (동적 분석)**<br>- 실행 중 앱 대상, 스테이징·운영 수행<br>- 실제 취약점 검증 용이나 발견 지연 |
| **차별화** | 1. **[실무 패턴] Policy as Code 게이트**: Critical CI/CD 자동 차단 + SBOM·SCA 연계로 감사 증적 자동화<br>2. **[표준 권고] 설계-구현 연계**: 행안부 4유형 설계 누락이 7유형 약점으로 직결되지 않도록 STRIDE 위협모델링 선행 |
