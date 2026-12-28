---
title: "소프트웨어공학 앵커노트"
weight: 2
tags: ["앵커노트", "소프트웨어공학", "백지훈련", "1교시"]
draft: false
---

# 소프트웨어공학 — 3줄 앵커노트 (47개)

> **분포**: **A급 15개** · B급 19개 · C급 13개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 3어절(목적·수단·유형) ② 구성도(네모 3개) ③ 키워드 3개**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(완성형 정의 문장과 두음은 링노트에서 반복 암기)*

## A급 — 매일 2분 착화 (최우선) (15개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] AI 생성 코드·오픈웨이트 모델의 오픈소스 라이선스 리스크</strong></summary>

- **1. 정의 3어절**: `목적: 정기 감사` · `수단: 커밋단계 스캔` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[정책 수립]  →  [커밋단계 스캔]  →  [정기 감사]`
- **3. 키워드 (3개)**: `License Contamination` · `Provenance` · `Copyleft`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ai-generated-code-license-risk" >}})

</details>

<details>
<summary><strong>02. [A] AI 소프트웨어 품질 보증 테스트 기법</strong></summary>

- **1. 정의 3어절**: `목적: 품질·안전 검증` · `수단: 메타모픽·커버리지·강건성` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[AI 모델·입력]  →  [메타모픽·커버리지·강건성]  →  [품질·안전 검증]`
- **3. 키워드 (3개)**: `테스트 오라클 문제` · `메타모픽 관계(MR)` · `KMNC/NBC/SNAC/TKNC`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ai-sw-testing" >}})

</details>

<details>
<summary><strong>03. [A] CI/CD (지속적 통합/지속적 배포)</strong></summary>

- **1. 정의 3어절**: `목적: 모니터링` · `수단: 패키징` · `유형: 방법론`
- **2. 구성도 (네모 3개)**: `[소스]  →  [패키징]  →  [모니터링]`
- **3. 키워드 (3개)**: `Jenkins/GitHub Actions/GitLab CI` · `Continuous Delivery vs Deployment` · `카나리·블루그린`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ci-cd" >}})

</details>

<details>
<summary><strong>04. [A] DevSecOps와 소프트웨어 보안 품질</strong></summary>

- **1. 정의 3어절**: `목적: 배포·운영 보안` · `수단: SAST·SCA·DAST 보안게이트` · `유형: 방법론`
- **2. 구성도 (네모 3개)**: `[코드·빌드]  →  [SAST·SCA·DAST 보안게이트]  →  [배포·운영 보안]`
- **3. 키워드 (3개)**: `Shift Left` · `SAST/DAST/SCA/IAST` · `보안 게이트(Security Gate)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/devsecops-security-quality" >}})

</details>

<details>
<summary><strong>05. [A] ISMP와 ISP, EA/ITA 비교</strong></summary>

- **1. 정의 3어절**: `목적: RFP·사업발주` · `수단: ISMP 요건·기능점수` · `유형: 활동`
- **2. 구성도 (네모 3개)**: `[ISP·EA 전사전략]  →  [ISMP 요건·기능점수]  →  [RFP·사업발주]`
- **3. 키워드 (3개)**: `ISMP` · `ISP(정보전략계획)` · `EA/ITA(전사아키텍처)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ismp-isp" >}})

</details>

<details>
<summary><strong>06. [A] ISO/IEC 25010 소프트웨어 품질모델</strong></summary>

- **1. 정의 3어절**: `목적: SQuaRE 시리즈` · `수단: ISO/IEC 25019` · `유형: 모델`
- **2. 구성도 (네모 3개)**: `[ISO/IEC 25010]  →  [ISO/IEC 25019]  →  [SQuaRE 시리즈]`
- **3. 키워드 (3개)**: `SQuaRE` · `ISO/IEC 25010:2023(9대 특성)` · `ISO/IEC 25019:2023(사용품질)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/iso-25010" >}})

</details>

<details>
<summary><strong>07. [A] ITA 기반 H/W 용량산정</strong></summary>

- **1. 정의 3어절**: `목적: 최종 H/W 사양 결정` · `수단: 자원별 용량 계산` · `유형: 프로세스`
- **2. 구성도 (네모 3개)**: `[업무 요구사항 분석]  →  [자원별 용량 계산]  →  [최종 H/W 사양 결정]`
- **3. 키워드 (3개)**: `TPS` · `피크 배율` · `목표 CPU 활용률`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/hw-capacity-planning" >}})

</details>

<details>
<summary><strong>08. [A] SW 유지보수 및 3R</strong></summary>

- **1. 정의 3어절**: `목적: 신규 플랫폼 / 신 시스템` · `수단: 개량된 고품질 SW` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[레거시 소스코드]  →  [개량된 고품질 SW]  →  [신규 플랫폼 / 신 시스템]`
- **3. 키워드 (3개)**: `Lehman 8대 진화 법칙` · `ISO/IEC/IEEE 14764` · `역공학`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-maintenance-3r" >}})

</details>

<details>
<summary><strong>09. [A] 기능안전성 및 ISO 26262</strong></summary>

- **1. 정의 3어절**: `목적: 안전 인증 검증` · `수단: 시스템 / HW / SW 안전 설계` · `유형: 표준`
- **2. 구성도 (네모 3개)**: `[아이템 정의]  →  [시스템 / HW / SW 안전 설계]  →  [안전 인증 검증]`
- **3. 키워드 (3개)**: `ASIL (S·E·C)` · `HARA(위해성평가)` · `FMEA (상향식)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/functional-safety-iso26262" >}})

</details>

<details>
<summary><strong>10. [A] 데브옵스, SRE, 플랫폼 엔지니어링</strong></summary>

- **1. 정의 3어절**: `목적: IDP 셀프서비스` · `수단: SRE 신뢰성·SLO` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[DevOps 전달흐름]  →  [SRE 신뢰성·SLO]  →  [IDP 셀프서비스]`
- **3. 키워드 (3개)**: `CALMS(문·자·린·측·공)` · `SLI/SLO/Error Budget` · `4대 황금 신호(지·트·에·포)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/devops-sre-platform" >}})

</details>

<details>
<summary><strong>11. [A] 로우코드/노코드와 제품계열 방법론</strong></summary>

- **1. 정의 3어절**: `목적: 로우코드/노코드 vs SPL` · `수단: 시민개발자` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[로우코드/노코드]  ↔  [SPL]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `시민개발자` · `WYSIWYG` · `벤더 종속(Vendor Lock-in)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/lowcode-productline" >}})

</details>

<details>
<summary><strong>12. [A] 상속보다 조합 (Composition over Inheritance)</strong></summary>

- **1. 정의 3어절**: `목적: 유연한 재사용` · `수단: is-a vs has-a` · `유형: 원칙`
- **2. 구성도 (네모 3개)**: `[상속: is-a·강결합]  ↔  [조합: has-a·위임]  →  [유연한 재사용]`
- **3. 키워드 (3개)**: `is-a vs has-a` · `Delegation(위임)` · `Strategy Pattern`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/composition-over-inheritance" >}})

</details>

<details>
<summary><strong>13. [A] 실험적 검증 기법 (A/B 테스트, Benchmark·PoC·Pilot)</strong></summary>

- **1. 정의 3어절**: `목적: 전사 확대 결정` · `수단: 기술 실현 가능성 확인` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[Benchmark Test]  →  [기술 실현 가능성 확인]  →  [전사 확대 결정]`
- **3. 키워드 (3개)**: `p-value` · `검정력(Power)` · `피킹(Peeking) 문제`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/experimental-validation-testing" >}})

</details>

<details>
<summary><strong>14. [A] 애자일 개발방법론</strong></summary>

- **1. 정의 3어절**: `목적: 증분·리뷰·피드백` · `수단: 스프린트·데일리스크럼` · `유형: 방법론`
- **2. 구성도 (네모 3개)**: `[제품 백로그]  →  [스프린트·데일리스크럼]  →  [증분·리뷰·피드백]`
- **3. 키워드 (3개)**: `애자일 4대 선언` · `스크럼(계·스·일·데·회)` · `XP(용·단·의·피·존)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/agile-sw-development" >}})

</details>

<details>
<summary><strong>15. [A] 카오스 엔지니어링 (Chaos Engineering)</strong></summary>

- **1. 정의 3어절**: `목적: 결과관찰·학습` · `수단: 실제 장애주입` · `유형: 방법론`
- **2. 구성도 (네모 3개)**: `[정상상태 정의]  →  [실제 장애주입]  →  [결과관찰·학습]`
- **3. 키워드 (3개)**: `Fault Injection` · `Steady State` · `Blast Radius`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/chaos-engineering" >}})

</details>

## B급 — 주 2~3회 확장 (19개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>16. [B] MLOps와 DevOps 비교</strong></summary>

- **1. 정의 3어절**: `목적: 모델 운영·확장` · `수단: CI/CD/CT` · `유형: 방법론`
- **2. 구성도 (네모 3개)**: `[DevOps: CI·CD]  ↔  [MLOps: CI·CD·CT]  →  [모델 운영·확장]`
- **3. 키워드 (3개)**: `CI/CD/CT` · `데이터·개념 드리프트` · `Feature Store`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/mlops-devops" >}})

</details>

<details>
<summary><strong>17. [B] MSA 아키텍처</strong></summary>

- **1. 정의 3어절**: `목적: 개별 배포·확장` · `수단: 독립 서비스·개별 DB` · `유형: 아키텍처`
- **2. 구성도 (네모 3개)**: `[API Gateway]  →  [독립 서비스·개별 DB]  →  [개별 배포·확장]`
- **3. 키워드 (3개)**: `DDD(Bounded Context)` · `Database-per-Service` · `API Gateway`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/msa-architecture" >}})

</details>

<details>
<summary><strong>18. [B] SLA, SLO, Error Budget</strong></summary>

- **1. 정의 3어절**: `목적: SLA` · `수단: 오류 예산` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[SLI]  →  [오류 예산]  →  [SLA]`
- **3. 키워드 (3개)**: `SLI (지표)` · `SLO (목표)` · `SLA (합의)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sla-slo-error-budget" >}})

</details>

<details>
<summary><strong>19. [B] SW 테스트 기초 및 원칙</strong></summary>

- **1. 정의 3어절**: `목적: 단위 테스트` · `수단: 상세 설계` · `유형: 활동`
- **2. 구성도 (네모 3개)**: `[요구사항 정의]  →  [상세 설계]  →  [단위 테스트]`
- **3. 키워드 (3개)**: `테스트 7원칙` · `V-모델 (단·통·시·인)` · `통합테스트 (상향식/하향식)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-testing-fundamentals" >}})

</details>

<details>
<summary><strong>20. [B] SW사업 단계별 발주제도와 상용 SW 직접구매</strong></summary>

- **1. 정의 3어절**: `목적: 단계별 발주 vs 분리발주` · `수단: 단계별 발주` · `유형: 제도`
- **2. 구성도 (네모 3개)**: `[단계별 발주]  ↔  [분리발주]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `단계별 발주(행안부 지침)` · `분리발주` · `나라장터(G2B)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-procurement-process" >}})

</details>

<details>
<summary><strong>21. [B] TA와 AA (기술 아키텍트 vs 애플리케이션 아키텍트)</strong></summary>

- **1. 정의 3어절**: `목적: TA vs AA` · `수단: 인프라 아키텍처` · `유형: 구조`
- **2. 구성도 (네모 3개)**: `[TA]  ↔  [AA]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `인프라 아키텍처` · `애플리케이션 아키텍처` · `K8s/IaC`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ta-aa-architect" >}})

</details>

<details>
<summary><strong>22. [B] UML 행위 다이어그램 (Activity·State·Use-Case)</strong></summary>

- **1. 정의 3어절**: `목적: Use Case: 상호작용` · `수단: 스윔레인` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[Activity: 업무흐름]  ↔  [State: 상태전이]  ↔  [Use Case: 상호작용]`
- **3. 키워드 (3개)**: `스윔레인` · `포크/조인` · `히스토리 상태`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/uml-behavior-diagrams" >}})

</details>

<details>
<summary><strong>23. [B] 관찰 가능성(Observability)과 Logs·Metrics·Traces</strong></summary>

- **1. 정의 3어절**: `목적: 모니터링 vs 관찰가능성` · `수단: Known-Unknowns vs` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[모니터링]  ↔  [관찰가능성]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `Known-Unknowns vs Unknown-Unknowns` · `Logs/Metrics/Traces` · `RCA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/observability-logs-metrics-traces" >}})

</details>

<details>
<summary><strong>24. [B] 소프트웨어 개발방법론의 발전과정</strong></summary>

- **1. 정의 3어절**: `목적: 2000s~ 애자일` · `수단: 1990s 객체지향` · `유형: 패러다임`
- **2. 구성도 (네모 3개)**: `[1970s 구조적]  →  [1990s 객체지향]  →  [2000s~ 애자일]`
- **3. 키워드 (3개)**: `구조적 방법론(DFD/DD)` · `정보공학(ERD)` · `객체지향(UML/SOLID)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-development-methodology-evolution" >}})

</details>

<details>
<summary><strong>25. [B] 소프트웨어 기술 부채(SW Technical Debt)</strong></summary>

- **1. 정의 3어절**: `목적: 레지스트리 추적` · `수단: 우선순위화` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[단기 편의적 설계/구현 선택]  →  [우선순위화]  →  [레지스트리 추적]`
- **3. 키워드 (3개)**: `Ward Cunningham` · `Boy Scout Rule` · `SonarQube`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-technical-debt" >}})

</details>

<details>
<summary><strong>26. [B] 소프트웨어 설계 원리 (추상화, 정보은닉, 단계적분해, 모듈화)</strong></summary>

- **1. 정의 3어절**: `목적: 모듈화·유지보수성` · `수단: 추상화·은닉·단계적분해` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[복잡한 문제]  →  [추상화·은닉·단계적분해]  →  [모듈화·유지보수성]`
- **3. 키워드 (3개)**: `추상화(기능/자료/제어)` · `Parnas 정보은닉` · `단계적분해(Top-Down)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/information-hiding" >}})

</details>

<details>
<summary><strong>27. [B] 소프트웨어 테일러링</strong></summary>

- **1. 정의 3어절**: `목적: 프로젝트 특화 방법론 적용 및 피드백` · `수단: 테일러링 매트릭스 작성` · `유형: 활동`
- **2. 구성도 (네모 3개)**: `[조직 표준 개발방법론]  →  [테일러링 매트릭스 작성]  →  [프로젝트 특화 방법론 적용 및 피드백]`
- **3. 키워드 (3개)**: `방법론 커스터마이징` · `테일러링 절차(특·정·정·승·문)` · `고려 요인(내·외)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-tailoring" >}})

</details>

<details>
<summary><strong>28. [B] 소프트웨어 품질보증(SQA)과 인스펙션</strong></summary>

- **1. 정의 3어절**: `목적: 인스펙션 vs 워크스루/동료검토` · `수단: ISO/IEC 25010` · `유형: 활동`
- **2. 구성도 (네모 3개)**: `[인스펙션]  ↔  [워크스루/동료검토]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `ISO/IEC 25010` · `Fagan Inspection` · `정적 검토`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-quality-assurance-inspection" >}})

</details>

<details>
<summary><strong>29. [B] 소프트웨어 품질성능 평가시험 (GS인증)</strong></summary>

- **1. 정의 3어절**: `목적: 공공 조달 가산점` · `수단: 결함 수정` · `유형: 제도`
- **2. 구성도 (네모 3개)**: `[신청]  →  [결함 수정 → 재시험]  →  [공공 조달 가산점]`
- **3. 키워드 (3개)**: `ISO/IEC 25010` · `SQuaRE` · `GS인증(TTA)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-quality-performance-test" >}})

</details>

<details>
<summary><strong>30. [B] 소프트웨어 프로세스(SP) 품질인증</strong></summary>

- **1. 정의 3어절**: `목적: SP 품질인증 획득` · `수단: 형상/품질/위험 관리` · `유형: 제도`
- **2. 구성도 (네모 3개)**: `[조직 표준 프로세스]  →  [형상/품질/위험 관리]  →  [SP 품질인증 획득]`
- **3. 키워드 (3개)**: `SW진흥법` · `프로세스 영역 (프·프·개·형·품·위)` · `심사 등급 (관·정·정·최)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sp-software-process-quality" >}})

</details>

<details>
<summary><strong>31. [B] 슈퍼앱(Super App)과 미니앱(Mini App) 아키텍처</strong></summary>

- **1. 정의 3어절**: `목적: 통합 생태계·확장` · `수단: Mini App·공통 API` · `유형: 아키텍처`
- **2. 구성도 (네모 3개)**: `[Super App 플랫폼]  →  [Mini App·공통 API]  →  [통합 생태계·확장]`
- **3. 키워드 (3개)**: `슈퍼앱` · `미니앱(Mini App)` · `멀티앱`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/super-app-mini-app" >}})

</details>

<details>
<summary><strong>32. [B] 오픈소스 라이선스 정책 변경과 SBOM 공급망 관리</strong></summary>

- **1. 정의 3어절**: `목적: 공급망 위험 통제` · `수단: SBOM 생성·추적` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[라이선스 변경·취약점]  →  [SBOM 생성·추적]  →  [공급망 위험 통제]`
- **3. 키워드 (3개)**: `SSPL/BSL` · `클라우드 무임승차` · `포크(Fork)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom" >}})

</details>

<details>
<summary><strong>33. [B] 요구사항 공학</strong></summary>

- **1. 정의 3어절**: `목적: 요구사항 관리` · `수단: 검증` · `유형: 활동`
- **2. 구성도 (네모 3개)**: `[도출]  →  [검증]  →  [요구사항 관리]`
- **3. 키워드 (3개)**: `도·분·명·검` · `RTM (요구사항 추적표)` · `기능/비기능 요구사항`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/requirements-engineering" >}})

</details>

<details>
<summary><strong>34. [B] 코드 리팩토링 및 코드 악취</strong></summary>

- **1. 정의 3어절**: `목적: 가독성·유지보수성` · `수단: 동작 보존 리팩토링` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[코드 악취 탐지]  →  [동작 보존 리팩토링]  →  [가독성·유지보수성]`
- **3. 키워드 (3개)**: `리팩토링` · `코드 스멜` · `Divergent Change`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-refactoring-badsmells" >}})

</details>

## C급 — 시험 직전 확인 (13개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>35. [C] MCDC & 커버리지</strong></summary>

- **1. 정의 3어절**: `목적: n+1 테스트케이스` · `수단: MCDC 독립영향 검증` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[복합 조건·결정식]  →  [MCDC 독립영향 검증]  →  [n+1 테스트케이스]`
- **3. 키워드 (3개)**: `구문/결정/조건 커버리지` · `MCDC ($n+1$ 케이스)` · `독립적 영향력`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/mcdc-coverage" >}})

</details>

<details>
<summary><strong>36. [C] McCabe 순환 복잡도</strong></summary>

- **1. 정의 3어절**: `목적: 독립경로·최소 테스트` · `수단: V=E-N+2P` · `유형: 메트릭`
- **2. 구성도 (네모 3개)**: `[제어흐름그래프]  →  [V(G)=E-N+2P]  →  [독립경로·최소 테스트]`
- **3. 키워드 (3개)**: `제어 흐름 그래프(CFG)` · `간선(E)` · `노드(V)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/mccabe-complexity" >}})

</details>

<details>
<summary><strong>37. [C] SIL과 HIL 테스팅</strong></summary>

- **1. 정의 3어절**: `목적: SIL vs HIL` · `수단: V-모델` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[SIL]  ↔  [HIL]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `V-모델` · `ECU` · `실시간(Hard Real-Time)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sil-hil-testing" >}})

</details>

<details>
<summary><strong>38. [C] UML 및 디자인 패턴</strong></summary>

- **1. 정의 3어절**: `목적: 유연한 설계·재사용` · `수단: 생성·구조·행위 패턴` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[UML 모델링]  →  [생성·구조·행위 패턴]  →  [유연한 설계·재사용]`
- **3. 키워드 (3개)**: `SOLID` · `정적/동적 UML` · `생·구·행 디자인 패턴`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/uml-design-pattern" >}})

</details>

<details>
<summary><strong>39. [C] 객체지향 5대 설계 원칙과 다형성, 의존성 주입</strong></summary>

- **1. 정의 3어절**: `목적: DIP·DI` · `수단: LSP·ISP` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[SRP·OCP]  →  [LSP·ISP]  →  [DIP·DI]`
- **3. 키워드 (3개)**: `SRP` · `OCP` · `LSP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/solid-principles" >}})

</details>

<details>
<summary><strong>40. [C] 기능점수(FP) 및 소프트웨어 비용 산정방법</strong></summary>

- **1. 정의 3어절**: `목적: SW개발비 = 보정원가+직접경비+이윤` · `수단: AFP = UFP×보정계수` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[측정 범위 설정]  →  [AFP = UFP×보정계수]  →  [SW개발비 = 보정원가+직접경비+이윤]`
- **3. 키워드 (3개)**: `FP(EI·EO·EQ·ILF·EIF)` · `UFP/AFP` · `「SW사업 대가산정 가이드」`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-cost-estimation" >}})

</details>

<details>
<summary><strong>41. [C] 배포 전략 및 무중단 배포</strong></summary>

- **1. 정의 3어절**: `목적: 점진 전환·롤백` · `수단: Rolling·Blue/Green` · `유형: 전략`
- **2. 구성도 (네모 3개)**: `[신규 버전]  →  [Rolling·Blue/Green·Canary]  →  [점진 전환·롤백]`
- **3. 키워드 (3개)**: `롤링 배포` · `블루-그린` · `카나리`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/deployment-strategy" >}})

</details>

<details>
<summary><strong>42. [C] 블랙박스 & 경계값 테스트</strong></summary>

- **1. 정의 3어절**: `목적: 블랙박스 테스팅 vs 화이트박스 테스팅` · `수단: 명세 기반 테스팅` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[블랙박스 테스팅]  ↔  [화이트박스 테스팅]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `명세 기반 테스팅` · `구조 기반 테스팅` · `동등분할`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/black-white-box-testing" >}})

</details>

<details>
<summary><strong>43. [C] 성능 테스트와 리틀의 법칙(Little's Law)</strong></summary>

- **1. 정의 3어절**: `목적: 필요 TPS·병목 검증` · `수단: L=λW·부하테스트` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[목표 동시사용자·응답시간]  →  [L=λW·부하테스트]  →  [필요 TPS·병목 검증]`
- **3. 키워드 (3개)**: `Little's Law(L=λW)` · `TPS` · `부하/스트레스/내구성/스파이크 테스트`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/performance-testing-littlelaw" >}})

</details>

<details>
<summary><strong>44. [C] 소프트웨어 아키텍처 스타일</strong></summary>

- **1. 정의 3어절**: `목적: 스타일 선택·트레이드오프` · `수단: 계층·파이프·MVC·MSA` · `유형: 모델`
- **2. 구성도 (네모 3개)**: `[품질속성·요구]  →  [계층·파이프·MVC·MSA]  →  [스타일 선택·트레이드오프]`
- **3. 키워드 (3개)**: `Layered` · `Event-Driven` · `Pipe-Filter`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-architecture-styles" >}})

</details>

<details>
<summary><strong>45. [C] 애자일 규모/일정 산정 기법</strong></summary>

- **1. 정의 3어절**: `목적: Velocity·일정 예측` · `수단: Planning Poker` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[사용자 스토리]  →  [Planning Poker·Story Point]  →  [Velocity·일정 예측]`
- **3. 키워드 (3개)**: `User Story (INVEST)` · `Story Point` · `Planning Poker`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/agile-estimation" >}})

</details>

<details>
<summary><strong>46. [C] 품질보증(QA)/품질통제(QC)와 QC 7도구</strong></summary>

- **1. 정의 3어절**: `목적: QA vs QC` · `수단: QA` · `유형: 활동`
- **2. 구성도 (네모 3개)**: `[QA]  ↔  [QC]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `QA(프로세스)` · `QC(제품)` · `Barry Boehm 결함비용법칙`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/qa-qc-7tools" >}})

</details>

<details>
<summary><strong>47. [C] 형상관리와 기준선</strong></summary>

- **1. 정의 3어절**: `목적: 기준선·무결성·추적성` · `수단: CCB·버전통제` · `유형: 프로세스`
- **2. 구성도 (네모 3개)**: `[형상항목·변경요청]  →  [CCB·버전통제]  →  [기준선·무결성·추적성]`
- **3. 키워드 (3개)**: `형상항목(CI)` · `CCB` · `변경요청(CR)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/configuration-management-baseline" >}})

</details>
