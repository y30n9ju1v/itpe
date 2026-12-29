---
title: "소프트웨어공학 앵커노트"
weight: 2
tags: ["앵커노트", "소프트웨어공학", "백지훈련", "1교시"]
draft: false
---

# 소프트웨어공학 — 3줄 앵커노트 (55개)

> **분포**: **A급 18개** · B급 20개 · C급 17개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 (1줄) ② 구성도 (네모 3개) ③ 키워드 (3개)**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(두음과 상세 답안은 링노트·서브노트 참고)*

## A급 — 매일 2분 착화 (최우선) (18개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] AI 생성 코드·오픈웨이트 모델의 오픈소스 라이선스 리스크</strong></summary>

- **1. 정의 (1줄)**: 생성형 AI 학습 코드 기반 생성이나 오픈웨이트 모델 활용 시, 원본 오픈소스 라이선스 의무(고지·소스 공개)의 승계 불명확으로 발생하는 컴플라이언스 리스크다.
- **2. 구성도 (네모 3개)**: `[정책 수립]  →  [커밋 스캔]  →  [감사]`
- **3. 키워드 (3개)**: `License Contamination` · `Provenance` · `Copyleft`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ai-generated-code-license-risk" >}})

</details>

<details>
<summary><strong>02. [A] AI 소프트웨어 품질 보증 테스트 기법</strong></summary>

- **1. 정의 (1줄)**: 확률적 특성으로 기존 오라클 적용이 어려운 AI SW를 위해 메타모픽 테스트, 뉴런 커버리지(DeepGauge), 적대적 강건성 검증(안전반경·형식검증)을 적용하는 특화 테스트 기법이다.
- **2. 구성도 (네모 3개)**: `[AI 모델·입력]  →  [메타모픽·커버리지·강건성]  →  [품질·안전 검증]`
- **3. 키워드 (3개)**: `테스트 오라클 문제` · `메타모픽 관계(MR)` · `KMNC/NBC/SNAC/TKNC`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ai-sw-testing" >}})

</details>

<details>
<summary><strong>03. [A] CI/CD (지속적 통합/지속적 배포)</strong></summary>

- **1. 정의 (1줄)**: 코드 변경을 짧은 주기로 통합·검증하는 CI(지속적 통합)와 운영 환경까지 신속·안전하게 전달·배포하는 CD(지속적 전달·배포)로 구성된 DevOps 자동화 파이프라인이다.
- **2. 구성도 (네모 3개)**: `[코드 커밋·빌드(CI)]  →  [자동 테스트·패키징]  →  [자동 배포·모니터링(CD)]`
- **3. 키워드 (3개)**: `Jenkins/GitHub Actions/ArgoCD` · `Continuous Delivery vs Deployment` · `카나리·블루그린`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ci-cd" >}})

</details>

<details>
<summary><strong>04. [A] DevOps (데브옵스)</strong></summary>

- **1. 정의 (1줄)**: 개발(Dev)과 운영(Ops) 조직의 단절을 해소하고 CI/CD 자동화·협업 문화(CALMS)를 통해 소프트웨어를 빠르고 안정적으로 지속 배포하는 개발·운영 통합 사상이다.
- **2. 구성도 (네모 3개)**: `[Dev·Ops 단절 해소]  →  [CALMS 문화·CI/CD·IaC]  →  [신속·안정 지속 배포]`
- **3. 키워드 (3개)**: `CALMS(문·자·린·측·공)` · `CI/CD` · `IaC`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/devops-sre-platform" >}})

</details>

<details>
<summary><strong>05. [A] DevSecOps와 소프트웨어 보안 품질</strong></summary>

- **1. 정의 (1줄)**: Shift Left 원칙으로 파이프라인 초기부터 보안 검사를 자동화하는 DevSecOps를 통해 ISO/IEC 25010 보안성(기·무·부·책·인)을 내재화하는 체계다.
- **2. 구성도 (네모 3개)**: `[코드·빌드]  →  [SAST·SCA·DAST 보안게이트]  →  [배포·운영 보안]`
- **3. 키워드 (3개)**: `Shift Left` · `SAST/DAST/SCA/IAST` · `Security Gate`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/devsecops-security-quality" >}})

</details>

<details>
<summary><strong>06. [A] ISMP와 ISP, EA/ITA 비교</strong></summary>

- **1. 정의 (1줄)**: 특정 SW 사업의 RFP 마련을 위해 기능점수(FP) 도출 가능 수준까지 요건을 상세화하는 활동으로, 전사 로드맵인 ISP의 추상 전략을 SI 발주 직전 정밀 요건으로 잇는 징검다리다.
- **2. 구성도 (네모 3개)**: `[ISP·EA 전사전략]  →  [ISMP 요건·기능점수]  →  [RFP·사업발주]`
- **3. 키워드 (3개)**: `ISMP` · `ISP(정보전략계획)` · `EA/ITA(전사아키텍처)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ismp-isp" >}})

</details>

<details>
<summary><strong>07. [A] ISO/IEC 25010 소프트웨어 품질모델</strong></summary>

- **1. 정의 (1줄)**: SQuaRE 핵심 국제표준으로, 25010:2023은 기존 8대 특성을 안전성(Safety) 추가 등 9대 제품품질로 재편했고 사용품질은 25019:2023으로 분리했다.
- **2. 구성도 (네모 3개)**: `[25010]  →  [25019]  →  [2023 제품품질 9특성]`
- **3. 키워드 (3개)**: `SQuaRE(2501n~2504n)` · `25010:2023(9대 특성)` · `25019:2023(3대 특성)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/iso-25010" >}})

</details>

<details>
<summary><strong>08. [A] ITA 기반 H/W 용량산정</strong></summary>

- **1. 정의 (1줄)**: 목표 시스템의 업무 처리 요구를 충족하는 CPU·Memory·Storage·Network의 최소 규모를 정량 산출하는 절차이며, 공공사업 예산 편성의 공식 근거로 활용된다.
- **2. 구성도 (네모 3개)**: `[업무요구]  →  [CPU·MEM·Disk 산출]  →  [여유율·이중화]`
- **3. 키워드 (3개)**: `TPS` · `피크 배율` · `목표 CPU 활용률(60~70%)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/hw-capacity-planning" >}})

</details>

<details>
<summary><strong>09. [A] Lehman의 소프트웨어 진화 법칙 & ISO/IEC 14764</strong></summary>

- **1. 정의 (1줄)**: Lehman의 8대 진화 법칙은 실제 SW의 계속변경·복잡도증가 등 진화 특성을 설명한다.
- **2. 구성도 (네모 3개)**: `[Lehman 8대 진화법칙]  →  [ISO 14764(수·적·완·예)]  →  [체계적 유지보수 관리]`
- **3. 키워드 (3개)**: `Lehman 8대 법칙` · `ISO/IEC/IEEE 14764` · `수정/적응/완전/예방 유지보수`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-maintenance-3r" >}})

</details>

<details>
<summary><strong>10. [A] SRE (사이트 신뢰성 공학, Site Reliability Engineering)</strong></summary>

- **1. 정의 (1줄)**: 구글이 정립한 DevOps의 소프트웨어 공학적 실천법으로, SLI/SLO·오류 예산(Error Budget)과 4대 황금 신호(지·트·에·포) 기반으로 반복 운영 작업(Toil)을 자동화해 시스템 신뢰성을 정량 관리한다.
- **2. 구성도 (네모 3개)**: `[SLI·SLO·오류예산]  →  [4대 황금신호·Toil 자동화]  →  [정량적 신뢰성 확보]`
- **3. 키워드 (3개)**: `SLI/SLO` · `Error Budget` · `Toil 자동화`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/devops-sre-platform" >}})

</details>

<details>
<summary><strong>11. [A] 기능안전성 및 ISO 26262</strong></summary>

- **1. 정의 (1줄)**: 전기·전자(E/E) 시스템의 오작동·고장으로 인한 위험을 방지하는 기능안전성 원칙과, 이를 양산 차량 E/E 시스템에 적용한 자동차 국제표준 ISO 26262다.
- **2. 구성도 (네모 3개)**: `[아이템 정의]  →  [ASIL]  →  [FMEA·FTA·FMEDA 검증]`
- **3. 키워드 (3개)**: `ASIL(QM·A~D)` · `HARA(S·E·C)` · `FMEA(상향)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/functional-safety-iso26262" >}})

</details>

<details>
<summary><strong>12. [A] 로우코드 / 노코드 플랫폼 (Low-Code / No-Code)</strong></summary>

- **1. 정의 (1줄)**: 시각적 드래그 앤 드롭(WYSIWYG) UI와 사전 구축 컴포넌트로 코딩을 최소화해 시민개발자도 빠르게 앱을 제작하는 개발 플랫폼이다.
- **2. 구성도 (네모 3개)**: `[WYSIWYG·사전컴포넌트]  →  [시민개발자 신속 구축]  →  [생산성 vs 벤더종속]`
- **3. 키워드 (3개)**: `시민개발자` · `WYSIWYG` · `빠른 프로토타이핑`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/lowcode-productline" >}})

</details>

<details>
<summary><strong>13. [A] 상속보다 조합 (Composition over Inheritance)</strong></summary>

- **1. 정의 (1줄)**: 객체지향 설계에서 상속의 경직성과 강결합을 피하기 위해, 클래스 상속(Inheritance)보다 객체 조합(Composition)과 위임(Delegation)을 우선 고려하는 GoF 핵심 설계 원칙이다.
- **2. 구성도 (네모 3개)**: `[상속: is-a·강결합]  ↔  [조합: has-a·위임]  →  [유연한 재사용]`
- **3. 키워드 (3개)**: `is-a vs has-a` · `Delegation(위임)` · `Strategy Pattern`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/composition-over-inheritance" >}})

</details>

<details>
<summary><strong>14. [A] 소프트웨어 제품계열 방법론 (SPL, Software Product Line)</strong></summary>

- **1. 정의 (1줄)**: 특정 도메인의 공통 기능과 가변 기능을 피처 모델(Feature Model)로 분석해 핵심자산(Core Assets)을 구축하고(도메인 공학), 이를 조합해 변형 제품군을 체계적으로 생산(응용 공학)하는 재사용 방법론이다.
- **2. 구성도 (네모 3개)**: `[도메인공학(Core Assets)]  →  [피처모델·가변성 관리]  →  [응용공학(변형제품군)]`
- **3. 키워드 (3개)**: `Core Assets` · `Feature Model` · `도메인 공학/응용 공학`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/lowcode-productline" >}})

</details>

<details>
<summary><strong>15. [A] 실험적 검증 기법 (A/B 테스트, Benchmark·PoC·Pilot)</strong></summary>

- **1. 정의 (1줄)**: 두 대안을 무작위 노출해 통계적 우열을 검증하는 A/B 테스팅과 기술·성능·적합성을 단계 검증하는 Benchmark·PoC·Pilot으로 도입 리스크를 줄이는 실험적 검증 기법이다.
- **2. 구성도 (네모 3개)**: `[Benchmark]  →  [Pilot + A/B]  →  [전사 확대]`
- **3. 키워드 (3개)**: `p-value` · `검정력(Power)` · `피킹(Peeking) 문제`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/experimental-validation-testing" >}})

</details>

<details>
<summary><strong>16. [A] 애자일 개발방법론</strong></summary>

- **1. 정의 (1줄)**: 불확실성이 높은 환경에서 짧은 주기(Sprint)를 반복하며 동작하는 SW를 신속 인도하고 고객 피드백을 상시 반영하는 인간·고객 중심 개발방법론이다.
- **2. 구성도 (네모 3개)**: `[제품 백로그]  →  [스프린트·데일리스크럼]  →  [증분·리뷰·피드백]`
- **3. 키워드 (3개)**: `애자일 4대 선언` · `스크럼(계·스·일·데·회)` · `XP(용·단·의·피·존)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/agile-sw-development" >}})

</details>

<details>
<summary><strong>17. [A] 카오스 엔지니어링 (Chaos Engineering)</strong></summary>

- **1. 정의 (1줄)**: "장애는 필연적"이라는 전제로 운영 중인 분산 시스템에 의도적 장애를 주입(Fault Injection)하여 시스템 복원력(Resilience)을 사전 검증하는 실천 방법론이다.
- **2. 구성도 (네모 3개)**: `[정상상태 정의]  →  [장애 주입]  →  [관찰·학습 및 개선]`
- **3. 키워드 (3개)**: `Fault Injection` · `Steady State` · `Blast Radius`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/chaos-engineering" >}})

</details>

<details>
<summary><strong>18. [A] 플랫폼 엔지니어링 (Platform Engineering)</strong></summary>

- **1. 정의 (1줄)**: 클라우드·MSA 복잡도로 커진 개발팀의 인지 부하(Cognitive Load)를 줄이기 위해, 표준화된 내부 개발자 플랫폼(IDP)과 골든 패스(Golden Path)를 셀프서비스 형태로 구축·제공하는 공학 분야이다.
- **2. 구성도 (네모 3개)**: `[개발팀 인지부하 증가]  →  [IDP·Golden Path 구축]  →  [셀프서비스·DevEx 향상]`
- **3. 키워드 (3개)**: `IDP(내부 개발자 플랫폼)` · `Golden Path` · `셀프서비스`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/devops-sre-platform" >}})

</details>

## B급 — 주 2~3회 확장 (20개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>19. [B] MLOps와 DevOps 비교</strong></summary>

- **1. 정의 (1줄)**: 코드 개발·운영을 통합하는 DevOps에 데이터·모델의 지속적 학습(CT)을 결합한 MLOps, IT 운영에 AI를 적용하는 AIOps, 프롬프트·환각·토큰 비용까지 관리하는 LLMOps로 확장되는 AI 운영 방법론이다.
- **2. 구성도 (네모 3개)**: `[DevOps: CI·CD]  ↔  [MLOps: CI·CD·CT]  →  [모델 운영·확장]`
- **3. 키워드 (3개)**: `CI/CD/CT` · `데이터·개념 드리프트` · `Feature Store`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/mlops-devops" >}})

</details>

<details>
<summary><strong>20. [B] MSA 아키텍처</strong></summary>

- **1. 정의 (1줄)**: 애플리케이션을 비즈니스 영역(Bounded Context) 단위로 분할해 독립적으로 배포하고 확장할 수 있는 소규모 서비스 집합으로 설계하는 아키텍처 스타일이다.
- **2. 구성도 (네모 3개)**: `[API Gateway]  →  [독립 서비스·개별 DB]  →  [개별 배포·확장]`
- **3. 키워드 (3개)**: `DDD(Bounded Context)` · `Database-per-Service` · `API Gateway`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/msa-architecture" >}})

</details>

<details>
<summary><strong>21. [B] SLA, SLO, Error Budget</strong></summary>

- **1. 정의 (1줄)**: 서비스 안정성과 혁신의 균형을 위해 정량 지표 SLI를 바탕으로 내부 목표 SLO와 고객 계약 SLA를 수립하고, 허용 가능한 오류 총량인 오류예산을 제어 수단으로 활용하는 품질관리 기법이다.
- **2. 구성도 (네모 3개)**: `[SLI]  →  [오류 예산]  →  [SLA]`
- **3. 키워드 (3개)**: `SLI (지표)` · `SLO (목표)` · `SLA (합의)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sla-slo-error-budget" >}})

</details>

<details>
<summary><strong>22. [B] SW사업 단계별 발주제도와 상용 SW 직접구매</strong></summary>

- **1. 정의 (1줄)**: 기획·분석과 설계·구현을 분리 계약해 불확실성을 관리하는 단계별 발주제도(행안부 지침)와 상용 SW를 SW사와 직접 계약하는 상용SW 직접구매는, SI 종속과 불공정 하도급을 개선하는 공공 SW 발주 혁신 제도이다.
- **2. 구성도 (네모 3개)**: `[단계별 발주]  ↔  [분리발주]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `단계별 발주(행안부 지침)` · `분리발주` · `나라장터(G2B)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-procurement-process" >}})

</details>

<details>
<summary><strong>23. [B] TA와 AA (기술 아키텍트 vs 애플리케이션 아키텍트)</strong></summary>

- **1. 정의 (1줄)**: TA는 인프라·플랫폼·네트워크·보안 등 기술 아키텍처를 설계하고, AA는 비즈니스 요구사항을 MSA·API 등 소프트웨어 구조로 변환한다.
- **2. 구성도 (네모 3개)**: `[TA]  ↔  [AA]  →  [비교축: 관심기술·사용자관점]`
- **3. 키워드 (3개)**: `인프라 아키텍처` · `애플리케이션 아키텍처` · `K8s/IaC`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ta-aa-architect" >}})

</details>

<details>
<summary><strong>24. [B] UML 행위 다이어그램 (Activity·State·Use-Case)</strong></summary>

- **1. 정의 (1줄)**: 시스템의 동적 동작을 표현하는 UML 행위 다이어그램으로, 업무 흐름의 활동 다이어그램, 객체 상태 전이의 상태 다이어그램, 외부 행위자와의 상호작용을 나타내는 유스케이스 다이어그램을 분석·설계에 상호보완적으로 활용한다.
- **2. 구성도 (네모 3개)**: `[Activity: 업무흐름]  ↔  [State: 상태전이]  ↔  [Use Case: 상호작용]`
- **3. 키워드 (3개)**: `스윔레인` · `포크/조인` · `히스토리 상태`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/uml-behavior-diagrams" >}})

</details>

<details>
<summary><strong>25. [B] 관찰 가능성(Observability)과 Logs·Metrics·Traces</strong></summary>

- **1. 정의 (1줄)**: 사전 정의 지표를 감시하는 모니터링과 달리, 로그·메트릭·트레이스 등 외부 신호만으로 내부 상태를 추론해 예상치 못한 문제까지 진단하는 시스템 속성이 관찰 가능성(Observability)이며, MSA 환경에서 필수적이다.
- **2. 구성도 (네모 3개)**: `[모니터링]  ↔  [관찰가능성]  →  [비교축: 질문·데이터]`
- **3. 키워드 (3개)**: `Known-Unknowns vs Unknown-Unknowns` · `Logs/Metrics/Traces` · `RCA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/observability-logs-metrics-traces" >}})

</details>

<details>
<summary><strong>26. [B] 리스크 기반 테스팅 (RBT, Risk-Based Testing)</strong></summary>

- **1. 정의 (1줄)**: 제한된 테스트 일정·예산 내에서 결함의 발생 가능성(Likelihood)과 비즈니스 영향도(Impact)를 곱해 리스크를 정량화하고, 고위험 영역에 테스트 자원을 우선 집중하는 전략적 테스팅 기법이다.
- **2. 구성도 (네모 3개)**: `[발생가능성 × 영향도]  →  [리스크 매트릭스 산정]  →  [고위험 영역 우선집중]`
- **3. 키워드 (3개)**: `리스크=발생가능성×영향도` · `리스크 매트릭스` · `우선순위 배분`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-testing-fundamentals" >}})

</details>

<details>
<summary><strong>27. [B] 소프트웨어 개발방법론의 발전과정</strong></summary>

- **1. 정의 (1줄)**: SDLC 전 과정의 생산성과 품질을 높이는 절차·기법·도구 체계로, 개발 중심축이 프로세스(구조적), 데이터(정보공학), 객체(객체지향), 컴포넌트(CBD), 사람(애자일) 순으로 통제 중심에서 불확실성 수용 중심으로 진화한 패러다임 계보이다.
- **2. 구성도 (네모 3개)**: `[1970s 구조적]  →  [1990s 객체지향]  →  [2000s~ 애자일]`
- **3. 키워드 (3개)**: `구조적 방법론(DFD/DD)` · `정보공학(ERD)` · `객체지향(UML/SOLID)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-development-methodology-evolution" >}})

</details>

<details>
<summary><strong>28. [B] 소프트웨어 기술 부채(SW Technical Debt)</strong></summary>

- **1. 정의 (1줄)**: Ward Cunningham이 제시한 개념으로, 단기 편의를 위해 차선의 설계·구현을 선택할 때 미래에 발생하는 추가 작업(이자)을 금융 부채에 비유한다.
- **2. 구성도 (네모 3개)**: `[단기 편의적 설계/구현 선택]  →  [우선순위화]  →  [레지스트리 추적]`
- **3. 키워드 (3개)**: `Ward Cunningham` · `Boy Scout Rule` · `SonarQube`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-technical-debt" >}})

</details>

<details>
<summary><strong>29. [B] 소프트웨어 설계 원리 (추상화, 정보은닉, 단계적분해, 모듈화)</strong></summary>

- **1. 정의 (1줄)**: 소프트웨어 복잡성을 관리하는 4대 설계 원칙으로, 추상화, Parnas(1972)가 제안해 내부 구현을 은폐하는 정보은닉, 단계적 분해, 모듈화가 유기적으로 연결되어 유지보수성과 재사용성의 기반이 된다.
- **2. 구성도 (네모 3개)**: `[복잡한 문제]  →  [추상화·은닉·단계적분해]  →  [모듈화·유지보수성]`
- **3. 키워드 (3개)**: `추상화(기능/자료/제어)` · `Parnas 정보은닉` · `단계적분해(Top-Down)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/information-hiding" >}})

</details>

<details>
<summary><strong>30. [B] 소프트웨어 유지보수 3R 기술 (역공학·재공학·재개발)</strong></summary>

- **1. 정의 (1줄)**: 노후 레거시 SW의 유지보수 위기를 극복하기 위해 코드를 분석해 설계 정보를 복원하는 역공학, 기존 기능을 유지하며 구조를 개선하는 재공학, 신규 아키텍처·기술로 전면 재구축하는 재개발(Reconstruction) 기술이다.
- **2. 구성도 (네모 3개)**: `[역공학(설계 복원)]  →  [재공학(구조 개선)]  →  [재개발(신규 아키텍처)]`
- **3. 키워드 (3개)**: `역공학(Reverse)` · `재공학(Reengineering)` · `재개발(Reconstruction)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-maintenance-3r" >}})

</details>

<details>
<summary><strong>31. [B] 소프트웨어 테일러링</strong></summary>

- **1. 정의 (1줄)**: 조직의 표준 소프트웨어 개발 방법론과 프로세스를 개별 프로젝트의 규모·위험도·기술 특성·일정에 맞게 추가·삭제·수정해 최적화하는 맞춤형 프로세스 조정 활동이다.
- **2. 구성도 (네모 3개)**: `[조직 표준 개발방법론]  →  [테일러링 매트릭스 작성]  →  [프로젝트 특화 방법론 적용 및 피드백]`
- **3. 키워드 (3개)**: `방법론 커스터마이징` · `테일러링 절차(특·정·정·승·문)` · `고려 요인(내·외)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-tailoring" >}})

</details>

<details>
<summary><strong>32. [B] 소프트웨어 품질보증(SQA)과 인스펙션</strong></summary>

- **1. 정의 (1줄)**: SQA는 개발 프로세스와 산출물이 품질 기준을 충족하는지 체계적으로 확인하는 활동이다.
- **2. 구성도 (네모 3개)**: `[인스펙션]  ↔  [워크스루/동료검토]  →  [비교축: 절차·목적]`
- **3. 키워드 (3개)**: `ISO/IEC 25010` · `Fagan Inspection` · `정적 검토`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-quality-assurance-inspection" >}})

</details>

<details>
<summary><strong>33. [B] 소프트웨어 품질성능 평가시험 (GS인증)</strong></summary>

- **1. 정의 (1줄)**: 소프트웨어의 기능·비기능 품질 요구 충족 여부를 ISO/IEC 25010(SQuaRE) 국제표준 모델로 시험·인증하는 제도이다.
- **2. 구성도 (네모 3개)**: `[신청]  →  [결함 수정 → 재시험]  →  [공공 조달 가산점]`
- **3. 키워드 (3개)**: `ISO/IEC 25010` · `SQuaRE` · `GS인증(TTA)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-quality-performance-test" >}})

</details>

<details>
<summary><strong>34. [B] 소프트웨어 프로세스(SP) 품질인증</strong></summary>

- **1. 정의 (1줄)**: 소프트웨어 진흥법에 근거해 조직의 개발·관리 프로세스 역량 수준을 공인 기준(CMMI·SPICE)으로 평가하고 등급을 부여하는 국내 프로세스 품질인증 제도이다.
- **2. 구성도 (네모 3개)**: `[조직 표준 프로세스]  →  [형상/품질/위험 관리]  →  [SP 품질인증 획득]`
- **3. 키워드 (3개)**: `SW진흥법` · `프로세스 영역 (프·프·개·형·품·위)` · `심사 등급 (관·정·정·최)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sp-software-process-quality" >}})

</details>

<details>
<summary><strong>35. [B] 슈퍼앱(Super App)과 미니앱(Mini App) 아키텍처</strong></summary>

- **1. 정의 (1줄)**: 메신저·결제 등 핵심 기반 앱 위에 다양한 독립 서비스(미니앱)를 동적 탑재해, 사용자가 단일 앱에서 금융·쇼핑·교통 등 일상 서비스를 원스톱으로 이용하게 하는 통합 플랫폼 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[Super App 플랫폼]  →  [Mini App·공통 API]  →  [통합 생태계·확장]`
- **3. 키워드 (3개)**: `슈퍼앱` · `미니앱(Mini App)` · `멀티앱`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/super-app-mini-app" >}})

</details>

<details>
<summary><strong>36. [B] 오픈소스 라이선스 정책 변경과 SBOM 공급망 관리</strong></summary>

- **1. 정의 (1줄)**: 클라우드 무임승차 문제로 Redis·MongoDB 등이 개방형에서 준폐쇄형(SSPL·BSL)으로 전환되면서, SW 구성요소·라이선스·취약점을 기계 판독 형식으로 관리하는 SBOM이 공급망 보안의 핵심 수단으로 활용된다.
- **2. 구성도 (네모 3개)**: `[라이선스 변경·취약점]  →  [SBOM 생성·추적]  →  [공급망 위험 통제]`
- **3. 키워드 (3개)**: `SSPL/BSL` · `클라우드 무임승차` · `포크(Fork)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom" >}})

</details>

<details>
<summary><strong>37. [B] 요구사항 공학</strong></summary>

- **1. 정의 (1줄)**: 소프트웨어 생명주기(SDLC) 전 과정에서 이해관계자의 요구사항을 체계적으로 도출·분석·명세·검증(도·분·명·검)하고, 변경사항을 추적·통제(협·기·추·변)하는 시스템 엔지니어링 활동이다.
- **2. 구성도 (네모 3개)**: `[도출]  →  [검증]  →  [요구사항 관리]`
- **3. 키워드 (3개)**: `도·분·명·검` · `RTM (요구사항 추적표)` · `기능/비기능 요구사항`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/requirements-engineering" >}})

</details>

<details>
<summary><strong>38. [B] 코드 리팩토링 및 코드 악취</strong></summary>

- **1. 정의 (1줄)**: 외부 기능 동작은 그대로 유지하면서 내부 가독성과 구조를 개선하는 리팩토링과, 결합도 증가·응집도 저하 등 리팩토링이 필요한 신호를 탐지해 통제하는 코드 악취(중·대·발·산) 관리 기술이다.
- **2. 구성도 (네모 3개)**: `[코드 악취 탐지]  →  [동작 보존 리팩토링]  →  [가독성·유지보수성]`
- **3. 키워드 (3개)**: `리팩토링` · `코드 스멜` · `Divergent Change`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-refactoring-badsmells" >}})

</details>

## C급 — 시험 직전 확인 (17개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>39. [C] 4+1 아키텍처 뷰 모델 (Kruchten)</strong></summary>

- **1. 정의 (1줄)**: 다양한 이해관계자 관점에서 아키텍처를 다각도로 명세하기 위해 논리(기능)·구현(개발)·프로세스(동시성)·배포(물리) 4개 뷰를 중심 시나리오인 유스케이스(+1) 뷰로 통합 검증하는 모델이다.
- **2. 구성도 (네모 3개)**: `[논리·구현·프로세스·배포]  →  [유스케이스(+1) 중심통합]  →  [이해관계자 다각도 명세]`
- **3. 키워드 (3개)**: `논리 뷰` · `구현 뷰` · `프로세스 뷰`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-architecture-styles" >}})

</details>

<details>
<summary><strong>40. [C] GoF 디자인 패턴 (생성·구조·행위 23종)</strong></summary>

- **1. 정의 (1줄)**: 객체지향 설계에서 반복 발생하는 문제의 검증된 해법을 생성(객체 생성 위임)·구조(클래스/객체 조합)·행위(책임 분배·통신)의 3대 범주 23개 패턴으로 체계화한 재사용 설계 카탈로그이다.
- **2. 구성도 (네모 3개)**: `[생성(객체 생성 위임)]  →  [구조(클래스·객체 조합)]  →  [행위(책임분배·재사용)]`
- **3. 키워드 (3개)**: `생성(Singleton/Factory)` · `구조` · `행위(Observer/Strategy)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/uml-design-pattern" >}})

</details>

<details>
<summary><strong>41. [C] MCDC & 커버리지</strong></summary>

- **1. 정의 (1줄)**: 복합 조건식 내 각 개별 조건이 다른 조건의 영향 없이 전체 결정 결과에 독립적으로 영향을 미치는 경로를 검증하는 고신뢰성 화이트박스 커버리지 기법이다.
- **2. 구성도 (네모 3개)**: `[복합 조건·결정식]  →  [MCDC 독립영향 검증]  →  [n+1 테스트케이스]`
- **3. 키워드 (3개)**: `구문/결정/조건 커버리지` · `MCDC ($n+1$ 케이스)` · `독립적 영향력`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/mcdc-coverage" >}})

</details>

<details>
<summary><strong>42. [C] McCabe 순환 복잡도</strong></summary>

- **1. 정의 (1줄)**: 프로그램의 제어흐름그래프(CFG) 위상 구조를 분석해 선형 독립 경로 수($V(G)=E-N+2$, 단일 모듈 $P=1$ 기준; 일반식 $E-N+2P$)를 산출함으로써, 모듈의 논리적 복잡도와 최소 테스트 케이스 수를 정량 측정하는 정적 품질 메트릭이다.
- **2. 구성도 (네모 3개)**: `[제어흐름그래프]  →  [V(G)=E-N+2P]  →  [독립경로·최소 테스트]`
- **3. 키워드 (3개)**: `제어 흐름 그래프(CFG)` · `간선(E)` · `노드(V)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/mccabe-complexity" >}})

</details>

<details>
<summary><strong>43. [C] SIL과 HIL 테스팅</strong></summary>

- **1. 정의 (1줄)**: 임베디드·실시간 제어시스템에서 V-모델 통합·시스템 테스트를 수행하는 시뮬레이션 검증 기법이다.
- **2. 구성도 (네모 3개)**: `[SIL]  ↔  [HIL]  →  [비교축: 위치·목적]`
- **3. 키워드 (3개)**: `V-모델` · `ECU` · `실시간(Hard Real-Time)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sil-hil-testing" >}})

</details>

<details>
<summary><strong>44. [C] UML 구조·행위 다이어그램</strong></summary>

- **1. 정의 (1줄)**: 객체지향 시스템의 정적 구조(클래스·컴포넌트·배치·패키지)와 동적 행위(유스케이스·시퀀스·활동·상태)를 표준 표기법으로 시각화해 설계와 의사소통을 지원하는 OMG 통합 모델링 언어이다.
- **2. 구성도 (네모 3개)**: `[구조(클·컴·배·패)]  ↔  [행위(유·시·활·상)]  →  [비교축: 정적·동적·설계소통]`
- **3. 키워드 (3개)**: `구조(클·객·컴·배·패·프)` · `행위(유·시·활·상)` · `클래스/시퀀스`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/uml-design-pattern" >}})

</details>

<details>
<summary><strong>45. [C] V-모델 및 통합 테스팅 (Stub·Driver)</strong></summary>

- **1. 정의 (1줄)**: SDLC 개발 단계(요구·설계·구현)에 대응해 단위 → 통합 → 시스템 → 인수 테스트를 대칭 배치한 검증 모델이다.
- **2. 구성도 (네모 3개)**: `[개발(요·설·구) 대칭]  →  [단·통·시·인 V-모델]  →  [하향(Stub)·상향(Driver)]`
- **3. 키워드 (3개)**: `V-모델(단·통·시·인)` · `하향식(Stub)` · `상향식(Driver)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-testing-fundamentals" >}})

</details>

<details>
<summary><strong>46. [C] 객체지향 5대 설계 원칙과 다형성, 의존성 주입</strong></summary>

- **1. 정의 (1줄)**: 유지보수성과 확장성을 높이는 5대 객체지향 설계 원칙(SOLID), 구현체를 유연하게 교체하게 하는 다형성, 그리고 의존성 역전 원칙(DIP)을 실행 시점에 구현하는 의존성 주입(DI) 기법이다.
- **2. 구성도 (네모 3개)**: `[SRP·OCP]  →  [LSP·ISP]  →  [DIP·DI]`
- **3. 키워드 (3개)**: `SRP` · `OCP` · `LSP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/solid-principles" >}})

</details>

<details>
<summary><strong>47. [C] 기능점수(FP) 및 소프트웨어 비용 산정방법</strong></summary>

- **1. 정의 (1줄)**: 기능점수(FP)는 사용자 관점의 언어 독립적 SW 규모 산정법(IFPUG, ISO/IEC 20926)이다.
- **2. 구성도 (네모 3개)**: `[측정 범위 설정]  →  [AFP = UFP×보정계수]  →  [SW개발비 = 보정원가+직접경비+이윤]`
- **3. 키워드 (3개)**: `FP(EI·EO·EQ·ILF·EIF)` · `UFP/AFP` · `「SW사업 대가산정 가이드」`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-cost-estimation" >}})

</details>

<details>
<summary><strong>48. [C] 배포 전략 및 무중단 배포</strong></summary>

- **1. 정의 (1줄)**: 운영 중인 서비스의 다운타임과 장애 위험을 최소화하며 신규 버전을 안전하게 릴리즈하기 위해, 트래픽을 점진적으로 전환·검증하는 무중단 배포(Rolling·Blue/Green·Canary) 전략이다.
- **2. 구성도 (네모 3개)**: `[신규 버전]  →  [Rolling·Blue/Green·Canary]  →  [점진 전환·롤백]`
- **3. 키워드 (3개)**: `롤링 배포` · `블루-그린` · `카나리`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/deployment-strategy" >}})

</details>

<details>
<summary><strong>49. [C] 블랙박스 & 경계값 테스트</strong></summary>

- **1. 정의 (1줄)**: 요구사항 명세를 기반으로 외부 기능의 정합성을 검증하는 블랙박스 테스팅과, 내부 소스코드의 제어 구조 및 데이터 흐름을 직접 검증하는 화이트박스 테스팅의 기법과 절차이다.
- **2. 구성도 (네모 3개)**: `[블랙박스 테스팅]  ↔  [화이트박스 테스팅]  →  [비교축: 관점/대상·기법]`
- **3. 키워드 (3개)**: `명세 기반 테스팅` · `구조 기반 테스팅` · `동등분할`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/black-white-box-testing" >}})

</details>

<details>
<summary><strong>50. [C] 성능 테스트와 리틀의 법칙(Little's Law)</strong></summary>

- **1. 정의 (1줄)**: 부하 상황에서 시스템의 속도·확장성·안정성을 비즈니스 요구 기준으로 검증하는 비기능 테스트이다.
- **2. 구성도 (네모 3개)**: `[목표 동시사용자·응답시간]  →  [L=λW·부하테스트]  →  [필요 TPS·병목 검증]`
- **3. 키워드 (3개)**: `Little's Law(L=λW)` · `TPS` · `부하/스트레스/내구성/스파이크 테스트`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/performance-testing-littlelaw" >}})

</details>

<details>
<summary><strong>51. [C] 소프트웨어 아키텍처 스타일 & ATAM 평가</strong></summary>

- **1. 정의 (1줄)**: 시스템의 컴포넌트 구조와 상호작용 패턴을 규정한 아키텍처 스타일(계층·이벤트·파이프필터·MSA)과, 품질속성 간 감도점·트레이드오프점·위험점을 유틸리티 트리로 검증하는 ATAM 평가 기법이다.
- **2. 구성도 (네모 3개)**: `[아키텍처 스타일 선택]  →  [ATAM·유틸리티 트리]  →  [감도·트레이드오프·위험점]`
- **3. 키워드 (3개)**: `Layered` · `Event-Driven` · `Pipe-Filter`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-architecture-styles" >}})

</details>

<details>
<summary><strong>52. [C] 소프트웨어 테스팅 7원칙 및 테스트 용이성</strong></summary>

- **1. 정의 (1줄)**: 테스팅은 결함의 존재를 밝힐 뿐 부재를 증명할 수 없다는 한계와 초기 테스팅·결함 집중·살충제 패러독스·정황 의존성 등 7대 원리를 바탕으로 효율적 검증 전략을 세우는 기본 원칙이다.
- **2. 구성도 (네모 3개)**: `[결함집중·살충제패러독스]  →  [테스팅 7원칙·용이성]  →  [효율적 품질검증 전략]`
- **3. 키워드 (3개)**: `테스트 7원칙` · `결함 집중(파레토)` · `살충제 패러독스`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-testing-fundamentals" >}})

</details>

<details>
<summary><strong>53. [C] 애자일 규모/일정 산정 기법</strong></summary>

- **1. 정의 (1줄)**: 고정 시간 추정의 한계를 극복하기 위해 스토리의 복잡도와 위험을 스토리 포인트로 상대 산정하고, 플래닝 포커 등 협업 합의로 범위를 조율하는 애자일 일정 관리 기법이다.
- **2. 구성도 (네모 3개)**: `[사용자 스토리]  →  [Planning Poker·Story Point]  →  [Velocity·일정 예측]`
- **3. 키워드 (3개)**: `User Story (INVEST)` · `Story Point` · `Planning Poker`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/agile-estimation" >}})

</details>

<details>
<summary><strong>54. [C] 품질보증(QA)/품질통제(QC)와 QC 7도구</strong></summary>

- **1. 정의 (1줄)**: QA는 프로세스 중심의 예방 활동이고 QC는 산출물 결함을 검사·수정하는 제품 중심 활동이다.
- **2. 구성도 (네모 3개)**: `[QA]  ↔  [QC]  →  [비교축: 대상/시점·비용효과]`
- **3. 키워드 (3개)**: `QA(프로세스)` · `QC(제품)` · `Barry Boehm 결함비용법칙`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/qa-qc-7tools" >}})

</details>

<details>
<summary><strong>55. [C] 형상관리와 기준선</strong></summary>

- **1. 정의 (1줄)**: 형상관리는 소프트웨어 전 생명주기 산출물(형상항목)의 변경을 체계적으로 관리해 무결성과 추적성을 보장하는 프로세스이다.
- **2. 구성도 (네모 3개)**: `[형상항목·변경요청]  →  [CCB·버전통제]  →  [기준선·무결성·추적성]`
- **3. 키워드 (3개)**: `형상항목(CI)` · `CCB` · `변경요청(CR)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/configuration-management-baseline" >}})

</details>
