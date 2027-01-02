---
bookCollapseSection: true
title: "소프트웨어공학"
---

# 소프트웨어공학 서브노트 (47개)

> **분포**: **A급 15개** · B급 19개 · C급 13개 *(A급 우선 정렬)*

| 번호 | 등급 | 토픽명 | 정의 |
| :---: | :---: | :--- | :--- |
| 1 | **A** | [AI 생성 코드·오픈웨이트 모델의 오픈소스 라이선스 리스크]({{< relref "/docs/subnotes/02_SoftwareEngineering/ai-generated-code-license-risk" >}}) | AI 생성 코드와 공개 가중치를 사용하는 프로젝트에서 출처와 버전별 이용 조건을 파악하고, 수정·서비스 제공·재배포 시 적용되는 고지 및 공개 의무를 각각 확인하는 관리 활동이다. |
| 2 | **A** | [AI 소프트웨어 품질 보증 테스트 기법]({{< relref "/docs/subnotes/02_SoftwareEngineering/ai-sw-testing" >}}) | 확률적 특성으로 기존 오라클 적용이 어려운 AI SW를 위해 메타모픽 테스트, 뉴런 커버리지(DeepGauge), 적대적 강건성 검증(안전반경·형식검증)을 적용하는 특화 테스트 기법이다. |
| 3 | **A** | [CI/CD (지속적 통합/지속적 배포)]({{< relref "/docs/subnotes/02_SoftwareEngineering/ci-cd" >}}) | 코드 변경을 짧은 주기로 통합·검증하는 **CI(지속적 통합)**와 운영 환경까지 신속·안전하게 전달·배포하는 **CD(지속적 전달·배포)**로 구성된 DevOps 자동화 파이프라인이다. |
| 4 | **A** | [DevSecOps와 소프트웨어 보안 품질]({{< relref "/docs/subnotes/02_SoftwareEngineering/devsecops-security-quality" >}}) | Shift Left 원칙으로 파이프라인 초기부터 보안 검사를 자동화하는 DevSecOps를 통해 ISO/IEC 25010 보안성(기·무·부·책·인)을 내재화하는 체계다. |
| 5 | **A** | [ISMP와 ISP, EA/ITA 비교]({{< relref "/docs/subnotes/02_SoftwareEngineering/ismp-isp" >}}) | 특정 SW 사업의 RFP 마련을 위해 **기능점수(FP) 도출 가능 수준**까지 요건을 상세화하는 활동으로, 전사 로드맵인 **ISP**의 추상 전략을 SI 발주 직전 정밀 요건으로 잇는 징검다리다. |
| 6 | **A** | [ISO/IEC 25010 소프트웨어 품질모델]({{< relref "/docs/subnotes/02_SoftwareEngineering/iso-25010" >}}) | SQuaRE 핵심 국제표준으로, 25010:2023은 기존 8대 특성을 **안전성(Safety) 추가 등 9대 제품품질**로 재편했고 사용품질은 **25019:2023**으로 분리했다. |
| 7 | **A** | [ITA 기반 H/W 용량산정]({{< relref "/docs/subnotes/02_SoftwareEngineering/hw-capacity-planning" >}}) | 목표 시스템의 업무 처리 요구를 충족하는 CPU·Memory·Storage·Network의 최소 규모를 정량 산출하는 절차이며, 공공사업 예산 편성의 공식 근거로 활용된다. |
| 8 | **A** | [SW 유지보수 및 3R]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-maintenance-3r" >}}) | SW 자산 수명 연장을 위해 Lehman 진화 법칙과 표준 유지보수 4유형(수·적·완·예)을 적용하고, 레거시를 분석·개선·전환하는 3R(역공학·재공학·재개발) 기술 체계다. |
| 9 | **A** | [기능안전성 및 ISO 26262]({{< relref "/docs/subnotes/02_SoftwareEngineering/functional-safety-iso26262" >}}) | 전기·전자(E/E) 시스템의 오작동·고장으로 인한 위험을 방지하는 기능안전성 원칙과, 이를 양산 차량 E/E 시스템에 적용한 자동차 국제표준 ISO 26262다. |
| 10 | **A** | [데브옵스, SRE, 플랫폼 엔지니어링]({{< relref "/docs/subnotes/02_SoftwareEngineering/devops-sre-platform" >}}) | 개발·운영 단절을 해소하는 **DevOps** 사상을 SW 공학으로 구현한 **SRE**와, 내부 개발자 플랫폼(IDP)으로 개발팀 인지부하를 줄이는 **플랫폼 엔지니어링** 체계다. |
| 11 | **A** | [로우코드/노코드와 제품계열 방법론]({{< relref "/docs/subnotes/02_SoftwareEngineering/lowcode-productline" >}}) | 시각적 조립으로 앱을 신속 구축하는 **로우코드·노코드**와 공통 핵심자산(Core Assets)으로 제품군을 체계 생산하는 **SPL(제품계열)**은 재사용 기반 생산성 향상 기법이다. |
| 12 | **A** | [상속보다 조합 (Composition over Inheritance)]({{< relref "/docs/subnotes/02_SoftwareEngineering/composition-over-inheritance" >}}) | 객체지향 설계에서 상속의 경직성과 강결합을 피하기 위해, 클래스 상속(Inheritance)보다 객체 조합(Composition)과 위임(Delegation)을 우선 고려하는 GoF 핵심 설계 원칙이다. |
| 13 | **A** | [실험적 검증 기법 (A/B 테스트, Benchmark·PoC·Pilot)]({{< relref "/docs/subnotes/02_SoftwareEngineering/experimental-validation-testing" >}}) | 두 대안을 무작위 노출해 통계적 우열을 검증하는 **A/B 테스팅**과 기술·성능·적합성을 단계 검증하는 **Benchmark·PoC·Pilot**으로 도입 리스크를 줄이는 실험적 검증 기법이다. |
| 14 | **A** | [애자일 개발방법론]({{< relref "/docs/subnotes/02_SoftwareEngineering/agile-sw-development" >}}) | 불확실성이 높은 환경에서 짧은 주기(Sprint)를 반복하며 동작하는 SW를 신속 인도하고 고객 피드백을 상시 반영하는 인간·고객 중심 개발방법론이다. |
| 15 | **A** | [카오스 엔지니어링 (Chaos Engineering)]({{< relref "/docs/subnotes/02_SoftwareEngineering/chaos-engineering" >}}) | "장애는 필연적"이라는 전제로 운영 중인 분산 시스템에 의도적 장애를 주입(Fault Injection)하여 시스템 복원력(Resilience)을 사전 검증하는 실천 방법론이다. |
| 16 | B | [MLOps와 DevOps 비교]({{< relref "/docs/subnotes/02_SoftwareEngineering/mlops-devops" >}}) | 코드 개발·운영을 통합하는 DevOps에 데이터·모델의 **지속적 학습(CT)**을 결합한 **MLOps**, IT 운영에 AI를 적용하는 **AIOps**, 프롬프트·환각·토큰 비용까지 관리하는 **LLMOps**로 확장되는 AI 운영 방법론이다. |
| 17 | B | [MSA 아키텍처]({{< relref "/docs/subnotes/02_SoftwareEngineering/msa-architecture" >}}) | 애플리케이션을 비즈니스 영역(Bounded Context) 단위로 분할해 독립적으로 배포하고 확장할 수 있는 소규모 서비스 집합으로 설계하는 아키텍처 스타일이다. |
| 18 | B | [SLA, SLO, Error Budget]({{< relref "/docs/subnotes/02_SoftwareEngineering/sla-slo-error-budget" >}}) | 서비스 안정성과 혁신의 균형을 위해 정량 지표 **SLI**를 바탕으로 내부 목표 **SLO**와 고객 계약 **SLA**를 수립하고, 허용 가능한 오류 총량인 **오류예산**을 제어 수단으로 활용하는 품질관리 기법이다. |
| 19 | B | [SW 테스트 기초 및 원칙]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-testing-fundamentals" >}}) | 고품질 소프트웨어 확보를 위해 **테스트 7원칙**을 바탕으로 SDLC에 대응하는 **V-모델(단·통·시·인)** 검증을 수행하고, 리스크(발생가능성×영향도) 기준으로 테스트 자원을 배분하는 활동이다. |
| 20 | B | [SW사업 단계별 발주제도와 상용 SW 직접구매]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-procurement-process" >}}) | 기획·분석과 설계·구현을 분리 계약해 불확실성을 관리하는 **단계별 발주제도**(행안부 지침)와 상용 SW를 SW사와 직접 계약하는 **상용SW 직접구매**는, SI 종속과 불공정 하도급을 개선하는 공공 SW 발주 혁신 제도이다. |
| 21 | B | [TA와 AA (기술 아키텍트 vs 애플리케이션 아키텍트)]({{< relref "/docs/subnotes/02_SoftwareEngineering/ta-aa-architect" >}}) | **TA**는 인프라·플랫폼·네트워크·보안 등 기술 아키텍처를 설계하고, **AA**는 비즈니스 요구사항을 MSA·API 등 소프트웨어 구조로 변환한다. 클라우드 네이티브 전환으로 경계가 모호해져 두 역할의 협업이 핵심이다. |
| 22 | B | [UML 행위 다이어그램 (Activity·State·Use-Case)]({{< relref "/docs/subnotes/02_SoftwareEngineering/uml-behavior-diagrams" >}}) | 시스템의 동적 동작을 표현하는 UML 행위 다이어그램으로, 업무 흐름의 **활동 다이어그램**, 객체 상태 전이의 **상태 다이어그램**, 외부 행위자와의 상호작용을 나타내는 **유스케이스 다이어그램**을 분석·설계에 상호보완적으로 활용한다. |
| 23 | B | [관찰 가능성(Observability)과 Logs·Metrics·Traces]({{< relref "/docs/subnotes/02_SoftwareEngineering/observability-logs-metrics-traces" >}}) | 사전 정의 지표를 감시하는 **모니터링**과 달리, 로그·메트릭·트레이스 등 외부 신호만으로 내부 상태를 추론해 예상치 못한 문제까지 진단하는 시스템 속성이 **관찰 가능성(Observability)**이며, MSA 환경에서 필수적이다. |
| 24 | B | [소프트웨어 개발방법론의 발전과정]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-development-methodology-evolution" >}}) | SDLC 전 과정의 생산성과 품질을 높이는 절차·기법·도구 체계로, 개발 중심축이 **프로세스(구조적), 데이터(정보공학), 객체(객체지향), 컴포넌트(CBD), 사람(애자일)** 순으로 통제 중심에서 불확실성 수용 중심으로 진화한 패러다임 계보이다. |
| 25 | B | [소프트웨어 기술 부채(SW Technical Debt)]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-technical-debt" >}}) | Ward Cunningham이 제시한 개념으로, 단기 편의를 위해 차선의 설계·구현을 선택할 때 미래에 발생하는 추가 작업(이자)을 금융 부채에 비유한다. 의도적·비의도적 원인과 6대 유형으로 분류해 측정·리팩토링으로 관리한다. |
| 26 | B | [소프트웨어 설계 원리 (추상화, 정보은닉, 단계적분해, 모듈화)]({{< relref "/docs/subnotes/02_SoftwareEngineering/information-hiding" >}}) | 소프트웨어 복잡성을 관리하는 4대 설계 원칙으로, **추상화**, Parnas(1972)가 제안해 내부 구현을 은폐하는 **정보은닉**, **단계적 분해**, **모듈화**가 유기적으로 연결되어 유지보수성과 재사용성의 기반이 된다. |
| 27 | B | [소프트웨어 테일러링]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-tailoring" >}}) | 조직의 표준 소프트웨어 개발 방법론과 프로세스를 개별 프로젝트의 규모·위험도·기술 특성·일정에 맞게 추가·삭제·수정해 최적화하는 맞춤형 프로세스 조정 활동이다. |
| 28 | B | [소프트웨어 품질보증(SQA)과 인스펙션]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-quality-assurance-inspection" >}}) | **SQA**는 개발 프로세스와 산출물이 품질 기준을 충족하는지 체계적으로 확인하는 활동이다. 핵심 정적 검토 기법인 **인스펙션**은 산출물을 구조화된 절차로 검토해 테스트 단계 대비 1/10 비용으로 결함을 조기 제거한다. |
| 29 | B | [GS인증과 상용 소프트웨어 품질성능 평가시험(BMT)]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-quality-performance-test" >}}) | GS인증은 지정된 인증기관이 소프트웨어 제품을 시험해 품질 기준 충족 여부를 인증하는 제도다. 상용 소프트웨어 품질성능 평가시험은 발주기관이 구매 목적과 환경에 적합한 제품을 비교하는 절차다. |
| 30 | B | [소프트웨어 프로세스(SP) 품질인증]({{< relref "/docs/subnotes/02_SoftwareEngineering/sp-software-process-quality" >}}) | 소프트웨어 진흥법에 근거해 조직의 개발·관리 프로세스 역량 수준을 공인 기준(CMMI·SPICE)으로 평가하고 등급을 부여하는 국내 프로세스 품질인증 제도이다. |
| 31 | B | [슈퍼앱(Super App)과 미니앱(Mini App) 아키텍처]({{< relref "/docs/subnotes/02_SoftwareEngineering/super-app-mini-app" >}}) | 메신저·결제 등 핵심 기반 앱 위에 다양한 독립 서비스(미니앱)를 동적 탑재해, 사용자가 단일 앱에서 금융·쇼핑·교통 등 일상 서비스를 원스톱으로 이용하게 하는 통합 플랫폼 아키텍처이다. |
| 32 | B | [오픈소스 라이선스 정책 변경과 SBOM 공급망 관리]({{< relref "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom" >}}) | 클라우드 무임승차 문제로 Redis·MongoDB 등이 개방형에서 준폐쇄형(**SSPL·BSL**)으로 전환되면서, SW 구성요소·라이선스·취약점을 기계 판독 형식으로 관리하는 **SBOM**이 공급망 보안의 핵심 수단으로 활용된다. |
| 33 | B | [요구사항 공학]({{< relref "/docs/subnotes/02_SoftwareEngineering/requirements-engineering" >}}) | 소프트웨어 생명주기(SDLC) 전 과정에서 이해관계자의 요구사항을 체계적으로 **도출·분석·명세·검증(도·분·명·검)**하고, 변경사항을 **추적·통제(협·기·추·변)**하는 시스템 엔지니어링 활동이다. |
| 34 | B | [코드 리팩토링 및 코드 악취]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-refactoring-badsmells" >}}) | 외부 기능 동작은 그대로 유지하면서 내부 가독성과 구조를 개선하는 **리팩토링**과, 결합도 증가·응집도 저하 등 리팩토링이 필요한 신호를 탐지해 통제하는 **코드 악취(중·대·발·산)** 관리 기술이다. |
| 35 | C | [MC/DC와 테스트 커버리지]({{< relref "/docs/subnotes/02_SoftwareEngineering/mcdc-coverage" >}}) | 복합 결정식에서 개별 조건이 결정 결과에 독립적으로 영향을 줄 수 있음을 테스트 쌍으로 확인하는 구조적 커버리지 기준이다. 필요한 사례 수는 조건 간 의존성, 실행 가능 조합과 적용 기준에 따라 달라진다. |
| 36 | C | [McCabe 순환 복잡도]({{< relref "/docs/subnotes/02_SoftwareEngineering/mccabe-complexity" >}}) | 프로그램의 제어흐름그래프(CFG) 위상 구조를 분석해 선형 독립 경로 수($V(G)=E-N+2$, 단일 모듈 $P=1$ 기준; 일반식 $E-N+2P$)를 산출함으로써, 모듈의 논리적 복잡도와 최소 테스트 케이스 수를 정량 측정하는 정적 품질 메트릭이다. |
| 37 | C | [SIL과 HIL 테스팅]({{< relref "/docs/subnotes/02_SoftwareEngineering/sil-hil-testing" >}}) | 임베디드·실시간 제어시스템에서 V-모델 통합·시스템 테스트를 수행하는 시뮬레이션 검증 기법이다. **SIL**은 SW와 가상환경 모델을 PC에서 함께 실행하고, **HIL**은 실제 ECU를 실시간 시뮬레이터에 연결해 검증한다. |
| 38 | C | [UML 및 디자인 패턴]({{< relref "/docs/subnotes/02_SoftwareEngineering/uml-design-pattern" >}}) | 고품질 객체지향 설계를 위한 **5대 원칙(SOLID)**, 시스템 구조와 동적 행위를 시각화하는 표준 모델링 언어 **UML**, 반복되는 설계 문제를 해결하는 **GoF 디자인 패턴(생·구·행)**을 아우르는 종합 설계 기술이다. |
| 39 | C | [객체지향 5대 설계 원칙과 다형성, 의존성 주입]({{< relref "/docs/subnotes/02_SoftwareEngineering/solid-principles" >}}) | 유지보수성과 확장성을 높이는 5대 객체지향 설계 원칙(**SOLID**), 구현체를 유연하게 교체하게 하는 **다형성**, 그리고 의존성 역전 원칙(DIP)을 실행 시점에 구현하는 **의존성 주입(DI)** 기법이다. |
| 40 | C | [기능점수(FP) 및 소프트웨어 비용 산정방법]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-cost-estimation" >}}) | **기능점수(FP)**는 사용자 관점의 언어 독립적 SW 규모 산정법(IFPUG, ISO/IEC 20926)이다. **SW 비용산정**은 하향식·상향식·알고리즘(COCOMO·FP) 기법을 불확실성 콘 단계에 맞춰 복합 적용해 비용을 예측한다. |
| 41 | C | [배포 전략 및 무중단 배포]({{< relref "/docs/subnotes/02_SoftwareEngineering/deployment-strategy" >}}) | 운영 중인 서비스의 다운타임과 장애 위험을 최소화하며 신규 버전을 안전하게 릴리즈하기 위해, 트래픽을 점진적으로 전환·검증하는 무중단 배포(Rolling·Blue/Green·Canary) 전략이다. |
| 42 | C | [블랙박스 & 경계값 테스트]({{< relref "/docs/subnotes/02_SoftwareEngineering/black-white-box-testing" >}}) | 요구사항 명세를 기반으로 외부 기능의 정합성을 검증하는 **블랙박스 테스팅**과, 내부 소스코드의 제어 구조 및 데이터 흐름을 직접 검증하는 **화이트박스 테스팅**의 기법과 절차이다. |
| 43 | C | [성능 테스트와 리틀의 법칙(Little's Law)]({{< relref "/docs/subnotes/02_SoftwareEngineering/performance-testing-littlelaw" >}}) | 부하 상황에서 시스템의 속도·확장성·안정성을 비즈니스 요구 기준으로 검증하는 비기능 테스트이다. 대기이론 기반 **리틀의 법칙(L=λ×W)**으로 목표 동시사용자 수와 응답시간에서 필요 처리율(TPS)을 도출해 객관적 성능 근거를 마련한다. |
| 44 | C | [소프트웨어 아키텍처 스타일]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-architecture-styles" >}}) | 시스템의 핵심 컴포넌트·상호작용·제약조건을 규정하는 검증된 구조적 설계 패턴(**아키텍처 스타일**)과, 이해관계자 관점별로 시스템을 다각도로 명세·검증하는 **Kruchten의 4+1 뷰 모델**이다. |
| 45 | C | [애자일 규모/일정 산정 기법]({{< relref "/docs/subnotes/02_SoftwareEngineering/agile-estimation" >}}) | 고정 시간 추정의 한계를 극복하기 위해 스토리의 복잡도와 위험을 **스토리 포인트**로 상대 산정하고, **플래닝 포커** 등 협업 합의로 범위를 조율하는 **애자일 일정 관리 기법**이다. |
| 46 | C | [품질보증(QA)/품질통제(QC)와 QC 7도구]({{< relref "/docs/subnotes/02_SoftwareEngineering/qa-qc-7tools" >}}) | **QA**는 프로세스 중심의 예방 활동이고 **QC**는 산출물 결함을 검사·수정하는 제품 중심 활동이다. **QC 7도구**는 품질 데이터를 분석하는 구 7도구(수치)와 신 7도구(언어) 통계 기법의 집합이다. |
| 47 | C | [형상관리와 기준선]({{< relref "/docs/subnotes/02_SoftwareEngineering/configuration-management-baseline" >}}) | **형상관리**는 소프트웨어 전 생명주기 산출물(형상항목)의 변경을 체계적으로 관리해 무결성과 추적성을 보장하는 프로세스이다. 검토·승인된 특정 시점의 형상항목 집합인 **기준선**은 이후 변경의 기준점이 된다. |
