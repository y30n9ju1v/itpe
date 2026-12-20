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
---

# DevSecOps와 소프트웨어 보안 품질 서브노트

> **두음 머리에 박기 🧠**
> - **SAST·DAST·SCA·IAST** (보안 자동화 4대 도구 계열: **SAST**(정적분석), **DAST**(동적분석), **SCA**(오픈소스 구성분석), **IAST**(대화형 런타임분석) — 영문 약어 그대로 암기)
> - **기·무·부·책·인** (ISO/IEC 25010 보안성 하위 특성: **기**밀성, **무**결성, **부**인방지, **책**임추적성, **인**증성)
> - **인·접·암·로** (행안부 보안설계 기준 4유형: **인**증·권한관리 설계, **접**근통제 설계, **암**호화 설계, **로**깅·예외처리 설계)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **DevSecOps 기반 CI/CD 파이프라인 보안과 소프트웨어 보안 품질** |
| **정의** | **DevSecOps**는 "Shift Left" 원칙에 따라 파이프라인 초기부터 보안 검사를 자동화하는 방법론이다. 이를 통해 ISO/IEC 25010 보안성(기밀성·무결성·부인방지·책임추적성·인증성) 등 **소프트웨어 보안품질**을 확보한다. |
| **키워드** | Shift Left, SAST/DAST/SCA/IAST, 보안 게이트(Security Gate), Threat Modeling(STRIDE), 보안설계기준(4유형)·보안약점(7유형) |
| **개념도** | `[ 코드 작성 ]` → `[ 빌드(CI): SAST+SCA ]` → `[ 컨테이너 빌드: 이미지 스캔 ]` → `[ 스테이징(CD): DAST ]` → `[ 배포: IaC 보안검사 ]` → `[ 운영: RASP/SIEM ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼ (단계별 보안 게이트: Critical 즉시 차단 / High 승인필요 / Medium 이하 리포트)` |
| **구성요소** | 1. **SAST(정적분석)**: 소스코드·바이너리 취약점스캔, 빌드단계, 오탐많음 (SonarQube, Checkmarx)<br>2. **DAST(동적분석)**: 실행중 앱 취약점테스트, 스테이징·운영단계 (OWASP ZAP)<br>3. **SCA(구성분석)**: 오픈소스 의존성 취약점탐지 (Snyk, Dependency-Check)<br>4. **IAST(대화형분석)**: 런타임테스트 중 코드계측 기반분석 (Contrast Security)<br>5. **보안 게이트**: Critical 즉시차단, High 승인필요, Medium 이하 리포트 후 진행<br>6. **ISO/IEC 25010 보안성**: 기밀성·무결성·부인방지·책임추적성·인증성<br>7. **보안설계 기준(분석·설계 단계, 4유형)**: 인증·권한관리 설계, 접근통제 설계, 암호화 설계, 보안이벤트 로깅·예외처리 설계<br>8. **보안약점 제거 기준(구현 단계, 7유형)**: 입력데이터검증및표현(SQLi/XSS), 보안기능(하드코딩 비밀번호), 시간및상태(경쟁조건/TOCTOU), 에러처리(스택트레이스 노출), 코드오류(널포인터), 캡슐화(정보노출), API오용(취약난수) |
| **비교** | **SAST (정적, Shift Left 핵심)**<br>- 분석대상: 소스코드·바이너리<br>- 시점: 빌드단계<br>- 장단점: 조기발견·저비용 / 오탐많음<br><br>**DAST (동적)**<br>- 분석대상: 실행중인 애플리케이션<br>- 시점: 스테이징·운영<br>- 장단점: 실제취약점 검증 / 늦은발견 |
| **차별화** | **DevSecOps 기반 보안품질 내재화 전략**<br>1. **[일반적 실무 패턴] 라이프사이클 전단계 보안매핑**: 요구사항(Threat Modeling/STRIDE)→설계(보안아키텍처 체크리스트)→구현(SAST)→테스트(DAST/침투테스트)→배포(IaC 스캔)→운영(SIEM/WAF) 전단계 자동화도구 매핑 → 조기발견으로 수정비용 10~100배 절감<br>2. **[일반적 실무 패턴] 보안 게이트 CI/CD 강제통합**: Critical 취약점 발견 시 파이프라인 자동차단 정책코드화(Policy as Code) → 시스템이 보안기준 강제<br>3. **[표준·공식 권고] SBOM·SCA 연계**: 오픈소스 SBOM+SCA 결과 결합 → 컴플라이언스 증적 자동생성, 감사대응 시간단축<br>4. **[표준·공식 권고] 설계-구현 보안기준 연계**: 분석·설계단계 보안설계기준(4유형) 명세 미비 → 구현단계 보안약점(7유형)으로 직결되는 것을 방지, 공공 SW사업 행안부 개발보안 가이드 준수 필수 |
