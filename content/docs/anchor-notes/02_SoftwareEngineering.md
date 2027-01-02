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

<details id="02_SoftwareEngineering_ai-generated-code-license-risk">
<summary><strong>01. [A] AI 생성 코드·오픈웨이트 모델의 오픈소스 라이선스 리스크</strong></summary>

- **1. 정의 (1줄)**: AI 생성 코드와 공개 가중치를 도입할 때는 각각의 출처와 이용 조건을 확인해 수정·배포 시 준수할 의무를 판단한다.
- **2. 구성도 (네모 3개)**: `[코드·가중치 출처] → [버전별 이용 조건] → [배포 검토·증적 보존]`
- **3. 키워드 (3개)**: `출처 추적` · `이용 허용 범위` · `고지·배포 조건`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "9" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ai-generated-code-license-risk" >}})

</details>

<details id="02_SoftwareEngineering_ai-sw-testing">
<summary><strong>02. [A] AI 소프트웨어 품질 보증 테스트 기법</strong></summary>

- **1. 정의 (1줄)**: AI 테스트는 정답 판정이 어려운 모델의 품질을 메타모픽 관계·커버리지·강건성 등으로 검증한다.
- **2. 구성도 (네모 3개)**: `[AI 모델·입력]  →  [메타모픽·커버리지·강건성]  →  [품질·안전 검증]`
- **3. 키워드 (3개)**: `테스트 오라클 문제` · `메타모픽 관계(MR)` · `KMNC/NBC/SNAC/TKNC`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "9" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ai-sw-testing" >}})

</details>

<details id="02_SoftwareEngineering_ci-cd">
<summary><strong>03. [A] CI/CD (지속적 통합/지속적 배포)</strong></summary>

- **1. 정의 (1줄)**: CI는 코드 변경을 자주 통합·검증하고, CD는 검증된 변경의 배포 준비 또는 운영 배포를 자동화한다.
- **2. 구성도 (네모 3개)**: `[코드 커밋·빌드(CI)]  →  [자동 테스트·패키징]  →  [자동 배포·모니터링(CD)]`
- **3. 키워드 (3개)**: `Jenkins/GitHub Actions/ArgoCD` · `Continuous Delivery vs Deployment` · `카나리·블루그린`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ci-cd" >}})

</details>

<details id="02_SoftwareEngineering_devops-sre-platform__1">
<summary><strong>04. [A] DevOps (데브옵스)</strong></summary>

- **1. 정의 (1줄)**: DevOps는 개발·운영 팀이 협업과 자동화를 통해 소프트웨어를 빠르고 안정적으로 제공하는 접근이다.
- **2. 구성도 (네모 3개)**: `[Dev·Ops 단절 해소]  →  [CALMS 문화·CI/CD·IaC]  →  [신속·안정 지속 배포]`
- **3. 키워드 (3개)**: `CALMS(문·자·린·측·공)` · `CI/CD` · `IaC`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/devops-sre-platform" >}})

</details>

<details id="02_SoftwareEngineering_devsecops-security-quality">
<summary><strong>05. [A] DevSecOps와 소프트웨어 보안 품질</strong></summary>

- **1. 정의 (1줄)**: DevSecOps는 보안 검사와 대응을 개발·배포·운영 과정에 통합하는 개발·운영 방식이다.
- **2. 구성도 (네모 3개)**: `[코드·빌드]  →  [SAST·SCA·DAST 보안게이트]  →  [배포·운영 보안]`
- **3. 키워드 (3개)**: `Shift Left` · `SAST/DAST/SCA/IAST` · `Security Gate`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "8" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/devsecops-security-quality" >}})

</details>

<details id="02_SoftwareEngineering_ismp-isp">
<summary><strong>06. [A] ISMP와 ISP, EA/ITA 비교</strong></summary>

- **1. 정의 (1줄)**: ISMP는 ISP·EA의 전사 방향을 반영해 개별 정보화 사업의 요구사항과 규모를 발주 수준으로 구체화한다.
- **2. 구성도 (네모 3개)**: `[ISP·EA 전사전략]  →  [ISMP 요건·기능점수]  →  [RFP·사업발주]`
- **3. 키워드 (3개)**: `ISMP` · `ISP(정보전략계획)` · `EA/ITA(전사아키텍처)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ismp-isp" >}})

</details>

<details id="02_SoftwareEngineering_iso-25010">
<summary><strong>07. [A] ISO/IEC 25010 소프트웨어 품질모델</strong></summary>

- **1. 정의 (1줄)**: ISO/IEC 25010:2023은 소프트웨어와 ICT 제품의 품질을 명세·측정·평가하는 9특성 모델이다.
- **2. 구성도 (네모 3개)**: `[SQuaRE 품질모델] → { [25010: 제품품질 9특성] ｜ [25019: 사용품질 3특성] }`
- **3. 키워드 (3개)**: `제품품질(25010)` · `안전성(Safety)` · `사용품질(25019)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/iso-25010" >}})

</details>

<details id="02_SoftwareEngineering_hw-capacity-planning">
<summary><strong>08. [A] ITA 기반 H/W 용량산정</strong></summary>

- **1. 정의 (1줄)**: HW 용량산정은 예상 업무량과 목표 성능을 바탕으로 CPU·메모리·저장장치·네트워크 규모를 정하는 절차다.
- **2. 구성도 (네모 3개)**: `[업무요구]  →  [CPU·MEM·Disk 산출]  →  [여유율·이중화]`
- **3. 키워드 (3개)**: `TPS` · `피크 배율` · `목표 CPU 활용률(60~70%)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/hw-capacity-planning" >}})

</details>

<details id="02_SoftwareEngineering_sw-maintenance-3r__1">
<summary><strong>09. [A] Lehman의 소프트웨어 진화 법칙 & ISO/IEC 14764</strong></summary>

- **1. 정의 (1줄)**: Lehman의 8대 진화 법칙은 실제 SW의 계속변경·복잡도증가 등 진화 특성을 설명한다.
- **2. 구성도 (네모 3개)**: `[Lehman 8대 진화법칙]  →  [ISO 14764(수·적·완·예)]  →  [체계적 유지보수 관리]`
- **3. 키워드 (3개)**: `Lehman 8대 법칙` · `ISO/IEC/IEEE 14764` · `수정/적응/완전/예방 유지보수`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-maintenance-3r" >}})

</details>

<details id="02_SoftwareEngineering_devops-sre-platform__2">
<summary><strong>10. [A] SRE (사이트 신뢰성 공학, Site Reliability Engineering)</strong></summary>

- **1. 정의 (1줄)**: SRE는 SLO와 오류예산으로 서비스 신뢰성을 관리하고 반복 운영 작업을 자동화하는 공학적 접근이다.
- **2. 구성도 (네모 3개)**: `[SLI·SLO·오류예산]  →  [4대 황금신호·Toil 자동화]  →  [정량적 신뢰성 확보]`
- **3. 키워드 (3개)**: `SLI/SLO` · `Error Budget` · `Toil 자동화`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/devops-sre-platform" >}})

</details>

<details id="02_SoftwareEngineering_functional-safety-iso26262">
<summary><strong>11. [A] 기능안전성 및 ISO 26262</strong></summary>

- **1. 정의 (1줄)**: 전기·전자(E/E) 시스템의 오작동·고장으로 인한 위험을 방지하는 기능안전성 원칙과, 이를 양산 차량 E/E 시스템에 적용한 자동차 국제표준 ISO 26262다.
- **2. 구성도 (네모 3개)**: `[아이템 정의]  →  [ASIL]  →  [FMEA·FTA·FMEDA 검증]`
- **3. 키워드 (3개)**: `ASIL(QM·A~D)` · `HARA(S·E·C)` · `FMEA(상향)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "9" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/functional-safety-iso26262" >}})

</details>

<details id="02_SoftwareEngineering_lowcode-productline__1">
<summary><strong>12. [A] 로우코드 / 노코드 플랫폼 (Low-Code / No-Code)</strong></summary>

- **1. 정의 (1줄)**: 시각적 드래그 앤 드롭(WYSIWYG) UI와 사전 구축 컴포넌트로 코딩을 최소화해 시민개발자도 빠르게 앱을 제작하는 개발 플랫폼이다.
- **2. 구성도 (네모 3개)**: `[WYSIWYG·사전컴포넌트]  →  [시민개발자 신속 구축]  →  [생산성 vs 벤더종속]`
- **3. 키워드 (3개)**: `시민개발자` · `WYSIWYG` · `빠른 프로토타이핑`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/lowcode-productline" >}})

</details>

<details id="02_SoftwareEngineering_composition-over-inheritance">
<summary><strong>13. [A] 상속보다 조합 (Composition over Inheritance)</strong></summary>

- **1. 정의 (1줄)**: 상속보다 조합은 객체의 기능을 상속 계층보다 협력 객체의 조합과 위임으로 재사용하는 설계 원칙이다.
- **2. 구성도 (네모 3개)**: `[상속: is-a·강결합]  ↔  [조합: has-a·위임]  →  [유연한 재사용]`
- **3. 키워드 (3개)**: `is-a vs has-a` · `Delegation(위임)` · `Strategy Pattern`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/composition-over-inheritance" >}})

</details>

<details id="02_SoftwareEngineering_lowcode-productline__2">
<summary><strong>14. [A] 소프트웨어 제품계열 방법론 (SPL, Software Product Line)</strong></summary>

- **1. 정의 (1줄)**: SPL은 공통 핵심자산과 제품별 가변 기능을 조합해 제품군을 체계적으로 생산하는 재사용 방법론이다.
- **2. 구성도 (네모 3개)**: `[도메인공학(Core Assets)]  →  [피처모델·가변성 관리]  →  [응용공학(변형제품군)]`
- **3. 키워드 (3개)**: `Core Assets` · `Feature Model` · `도메인 공학/응용 공학`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/lowcode-productline" >}})

</details>

<details id="02_SoftwareEngineering_experimental-validation-testing">
<summary><strong>15. [A] 실험적 검증 기법 (A/B 테스트, Benchmark·PoC·Pilot)</strong></summary>

- **1. 정의 (1줄)**: 실험적 검증은 A/B 테스트로 대안 효과를 비교하고 벤치마크·PoC·파일럿으로 도입 위험을 줄이는 활동이다.
- **2. 구성도 (네모 3개)**: `[Benchmark]  →  [Pilot + A/B]  →  [전사 확대]`
- **3. 키워드 (3개)**: `p-value` · `검정력(Power)` · `피킹(Peeking) 문제`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/experimental-validation-testing" >}})

</details>

<details id="02_SoftwareEngineering_agile-sw-development">
<summary><strong>16. [A] 애자일 개발방법론</strong></summary>

- **1. 정의 (1줄)**: 불확실성이 높은 환경에서 짧은 주기(Sprint)를 반복하며 동작하는 SW를 신속 인도하고 고객 피드백을 상시 반영하는 인간·고객 중심 개발방법론이다.
- **2. 구성도 (네모 3개)**: `[제품 백로그]  →  [스프린트·데일리스크럼]  →  [증분·리뷰·피드백]`
- **3. 키워드 (3개)**: `애자일 4대 선언` · `스크럼(계·스·일·데·회)` · `XP(용·단·의·피·존)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/agile-sw-development" >}})

</details>

<details id="02_SoftwareEngineering_chaos-engineering">
<summary><strong>17. [A] 카오스 엔지니어링 (Chaos Engineering)</strong></summary>

- **1. 정의 (1줄)**: 카오스 엔지니어링은 통제된 장애 실험에서 정상 상태 변화를 관찰해 분산 시스템의 복원력을 검증한다.
- **2. 구성도 (네모 3개)**: `[정상상태 정의]  →  [장애 주입]  →  [관찰·학습 및 개선]`
- **3. 키워드 (3개)**: `Fault Injection` · `Steady State` · `Blast Radius`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/chaos-engineering" >}})

</details>

<details id="02_SoftwareEngineering_devops-sre-platform__3">
<summary><strong>18. [A] 플랫폼 엔지니어링 (Platform Engineering)</strong></summary>

- **1. 정의 (1줄)**: 플랫폼 엔지니어링은 내부 개발자 플랫폼과 표준 작업 경로를 셀프서비스로 제공하는 개발 지원 방식이다.
- **2. 구성도 (네모 3개)**: `[개발팀 인지부하 증가]  →  [IDP·Golden Path 구축]  →  [셀프서비스·DevEx 향상]`
- **3. 키워드 (3개)**: `IDP(내부 개발자 플랫폼)` · `Golden Path` · `셀프서비스`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/devops-sre-platform" >}})

</details>

## B급 — 주 2~3회 확장 (20개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details id="02_SoftwareEngineering_sw-quality-performance-test">
<summary><strong>19. [B] GS인증과 상용 소프트웨어 품질성능 평가시험(BMT)</strong></summary>

- **1. 정의 (1줄)**: GS인증은 소프트웨어 제품의 품질을 심사해 인증하고, 상용 SW 품질성능 평가시험은 도입 목적에 맞춰 후보 제품을 비교한다.
- **2. 구성도 (네모 3개)**: `[GS: 제품 품질 인증] ↔ [BMT: 후보 제품 비교] → [평가 결과의 용도 구분]`
- **3. 키워드 (3개)**: `제품 인증` · `평가 시나리오` · `비교 시험`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-quality-performance-test" >}})

</details>

<details id="02_SoftwareEngineering_mlops-devops">
<summary><strong>20. [B] MLOps와 DevOps 비교</strong></summary>

- **1. 정의 (1줄)**: DevOps는 코드 통합과 배포를, MLOps는 데이터·모델 검증과 재학습까지 포함한 운영을 자동화한다.
- **2. 구성도 (네모 3개)**: `[DevOps: CI·CD]  ↔  [MLOps: CI·CD·CT]  →  [모델 운영·확장]`
- **3. 키워드 (3개)**: `CI/CD/CT` · `데이터·개념 드리프트` · `Feature Store`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "9" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/mlops-devops" >}})

</details>

<details id="02_SoftwareEngineering_msa-architecture">
<summary><strong>21. [B] MSA 아키텍처</strong></summary>

- **1. 정의 (1줄)**: 애플리케이션을 비즈니스 영역(Bounded Context) 단위로 분할해 독립적으로 배포하고 확장할 수 있는 소규모 서비스 집합으로 설계하는 아키텍처 스타일이다.
- **2. 구성도 (네모 3개)**: `[API Gateway]  →  [독립 서비스·개별 DB]  →  [개별 배포·확장]`
- **3. 키워드 (3개)**: `DDD(Bounded Context)` · `Database-per-Service` · `API Gateway`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/msa-architecture" >}})

</details>

<details id="02_SoftwareEngineering_sla-slo-error-budget">
<summary><strong>22. [B] SLA, SLO, Error Budget</strong></summary>

- **1. 정의 (1줄)**: SLI는 측정값, SLO는 목표, SLA는 서비스 제공 합의다. 오류 예산은 SLO가 허용하는 실패량이다.
- **2. 구성도 (네모 3개)**: `[SLA와 내부 SLO 설정] → [SLI 측정] → [오류 예산 소진율·배포 판단]`
- **3. 키워드 (3개)**: `SLI·SLO` · `SLA` · `오류 예산`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sla-slo-error-budget" >}})

</details>

<details id="02_SoftwareEngineering_sw-procurement-process">
<summary><strong>23. [B] SW사업 단계별 발주제도와 상용 SW 직접구매</strong></summary>

- **1. 정의 (1줄)**: 단계별 발주는 사업 단계를, 상용 SW 직접구매는 상용 제품의 구매 계약을 분리하는 발주 방식이다.
- **2. 구성도 (네모 3개)**: `[단계별: 기획·분석과 설계·구현] ↔ [직접구매: 상용 SW 계약] / [비교축: 분리 단위·계약 대상]`
- **3. 키워드 (3개)**: `단계별 발주(행안부 지침)` · `분리발주` · `나라장터(G2B)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-procurement-process" >}})

</details>

<details id="02_SoftwareEngineering_ta-aa-architect">
<summary><strong>24. [B] TA와 AA (기술 아키텍트 vs 애플리케이션 아키텍트)</strong></summary>

- **1. 정의 (1줄)**: TA는 인프라·플랫폼·네트워크·보안 등 기술 아키텍처를 설계하고, AA는 비즈니스 요구사항을 MSA·API 등 소프트웨어 구조로 변환한다.
- **2. 구성도 (네모 3개)**: `[TA]  ↔  [AA]  →  [비교축: 관심기술·사용자관점]`
- **3. 키워드 (3개)**: `인프라 아키텍처` · `애플리케이션 아키텍처` · `K8s/IaC`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ta-aa-architect" >}})

</details>

<details id="02_SoftwareEngineering_uml-behavior-diagrams">
<summary><strong>25. [B] UML 행위 다이어그램 (Activity·State·Use-Case)</strong></summary>

- **1. 정의 (1줄)**: UML 행위 다이어그램은 업무 흐름을 활동으로, 사건에 따른 변화를 상태 전이로, 사용자 목표를 유스케이스로 표현한다.
- **2. 구성도 (네모 3개)**: `[Activity: 업무흐름]  ↔  [State: 상태전이]  ↔  [Use Case: 상호작용]`
- **3. 키워드 (3개)**: `스윔레인` · `포크/조인` · `히스토리 상태`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/uml-behavior-diagrams" >}})

</details>

<details id="02_SoftwareEngineering_observability-logs-metrics-traces">
<summary><strong>26. [B] 관측 가능성(Observability)과 로그·메트릭·트레이스</strong></summary>

- **1. 정의 (1줄)**: 관측 가능성은 로그·메트릭·트레이스 등 외부 신호로 시스템 내부 상태와 장애 원인을 추론할 수 있는 성질이다.
- **2. 구성도 (네모 3개)**: `[모니터링]  ↔  [관찰가능성]  →  [비교축: 질문·데이터]`
- **3. 키워드 (3개)**: `Known-Unknowns vs Unknown-Unknowns` · `Logs/Metrics/Traces` · `RCA`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/observability-logs-metrics-traces" >}})

</details>

<details id="02_SoftwareEngineering_sw-testing-fundamentals__3">
<summary><strong>27. [B] 리스크 기반 테스팅 (RBT, Risk-Based Testing)</strong></summary>

- **1. 정의 (1줄)**: 위험 기반 테스팅은 결함의 발생 가능성과 업무 영향도를 평가해 우선순위와 테스트 강도를 정한다.
- **2. 구성도 (네모 3개)**: `[발생가능성 × 영향도]  →  [리스크 매트릭스 산정]  →  [고위험 영역 우선집중]`
- **3. 키워드 (3개)**: `리스크=발생가능성×영향도` · `리스크 매트릭스` · `우선순위 배분`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-testing-fundamentals" >}})

</details>

<details id="02_SoftwareEngineering_sw-development-methodology-evolution">
<summary><strong>28. [B] 소프트웨어 개발방법론의 발전과정</strong></summary>

- **1. 정의 (1줄)**: 개발방법론은 생명주기의 절차와 도구를 정하는 체계로, 구조적 분해·데이터 모델·객체·컴포넌트·반복 개발 등 중심축이 다르다.
- **2. 구성도 (네모 3개)**: `[1970s 구조적]  →  [1990s 객체지향]  →  [2000s~ 애자일]`
- **3. 키워드 (3개)**: `구조적 방법론(DFD/DD)` · `정보공학(ERD)` · `객체지향(UML/SOLID)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-development-methodology-evolution" >}})

</details>

<details id="02_SoftwareEngineering_sw-technical-debt">
<summary><strong>29. [B] 소프트웨어 기술 부채(SW Technical Debt)</strong></summary>

- **1. 정의 (1줄)**: Ward Cunningham이 제시한 개념으로, 단기 편의를 위해 차선의 설계·구현을 선택할 때 미래에 발생하는 추가 작업(이자)을 금융 부채에 비유한다.
- **2. 구성도 (네모 3개)**: `[단기 편의적 설계/구현 선택]  →  [우선순위화]  →  [레지스트리 추적]`
- **3. 키워드 (3개)**: `Ward Cunningham` · `Boy Scout Rule` · `SonarQube`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-technical-debt" >}})

</details>

<details id="02_SoftwareEngineering_information-hiding">
<summary><strong>30. [B] 소프트웨어 설계 원리 (추상화, 정보은닉, 단계적분해, 모듈화)</strong></summary>

- **1. 정의 (1줄)**: 추상화로 핵심을 드러내고 단계적 분해로 책임을 나눈 뒤, 모듈별 변경 가능성이 큰 결정을 인터페이스 뒤에 숨긴다.
- **2. 구성도 (네모 3개)**: `[복잡한 문제]  →  [추상화·은닉·단계적분해]  →  [모듈화·유지보수성]`
- **3. 키워드 (3개)**: `추상화(기능/자료/제어)` · `Parnas 정보은닉` · `단계적분해(Top-Down)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/information-hiding" >}})

</details>

<details id="02_SoftwareEngineering_sw-maintenance-3r__2">
<summary><strong>31. [B] 소프트웨어 유지보수 3R 기술 (역공학·재공학·재개발)</strong></summary>

- **1. 정의 (1줄)**: 역공학은 구현에서 설계를 복원하고, 재공학은 기존 시스템을 개선하며, 재개발은 요구사항을 바탕으로 다시 구축한다.
- **2. 구성도 (네모 3개)**: `[역공학(설계 복원)]  →  [재공학(구조 개선)]  →  [재개발(신규 아키텍처)]`
- **3. 키워드 (3개)**: `역공학(Reverse)` · `재공학(Reengineering)` · `재개발(Reconstruction)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-maintenance-3r" >}})

</details>

<details id="02_SoftwareEngineering_sw-tailoring">
<summary><strong>32. [B] 소프트웨어 테일러링</strong></summary>

- **1. 정의 (1줄)**: 조직의 표준 소프트웨어 개발 방법론과 프로세스를 개별 프로젝트의 규모·위험도·기술 특성·일정에 맞게 추가·삭제·수정해 최적화하는 맞춤형 프로세스 조정 활동이다.
- **2. 구성도 (네모 3개)**: `[조직 표준 개발방법론]  →  [테일러링 매트릭스 작성]  →  [프로젝트 특화 방법론 적용 및 피드백]`
- **3. 키워드 (3개)**: `방법론 커스터마이징` · `테일러링 절차(특·정·정·승·문)` · `고려 요인(내·외)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-tailoring" >}})

</details>

<details id="02_SoftwareEngineering_sw-quality-assurance-inspection">
<summary><strong>33. [B] 소프트웨어 품질보증(SQA)과 인스펙션</strong></summary>

- **1. 정의 (1줄)**: SQA는 개발 프로세스와 산출물이 품질 기준을 충족하는지 체계적으로 확인하는 활동이다.
- **2. 구성도 (네모 3개)**: `[인스펙션]  ↔  [워크스루/동료검토]  →  [비교축: 절차·목적]`
- **3. 키워드 (3개)**: `ISO/IEC 25010` · `Fagan Inspection` · `정적 검토`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-quality-assurance-inspection" >}})

</details>

<details id="02_SoftwareEngineering_sp-software-process-quality">
<summary><strong>34. [B] 소프트웨어 프로세스(SP) 품질인증</strong></summary>

- **1. 정의 (1줄)**: 소프트웨어 진흥법에 근거해 조직의 개발·관리 프로세스 역량 수준을 공인 기준(CMMI·SPICE)으로 평가하고 등급을 부여하는 국내 프로세스 품질인증 제도이다.
- **2. 구성도 (네모 3개)**: `[조직 표준 프로세스]  →  [형상/품질/위험 관리]  →  [SP 품질인증 획득]`
- **3. 키워드 (3개)**: `SW진흥법` · `프로세스 영역 (프·프·개·형·품·위)` · `심사 등급 (관·정·정·최)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sp-software-process-quality" >}})

</details>

<details id="02_SoftwareEngineering_super-app-mini-app">
<summary><strong>35. [B] 슈퍼앱(Super App)과 미니앱(Mini App) 아키텍처</strong></summary>

- **1. 정의 (1줄)**: 슈퍼앱은 인증·결제 등 공통 기능을 여러 미니앱에 제공해 한 앱에서 다양한 서비스를 이용하게 하는 플랫폼이다.
- **2. 구성도 (네모 3개)**: `[Super App 플랫폼]  →  [Mini App·공통 API]  →  [통합 생태계·확장]`
- **3. 키워드 (3개)**: `슈퍼앱` · `미니앱(Mini App)` · `멀티앱`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/super-app-mini-app" >}})

</details>

<details id="02_SoftwareEngineering_opensource-license-sbom">
<summary><strong>36. [B] 오픈소스 라이선스 정책 변경과 SBOM 공급망 관리</strong></summary>

- **1. 정의 (1줄)**: 구성요소의 라이선스가 변경되면 버전별 이용 조건과 배포 방식을 대조해 업그레이드·버전 유지·대체 여부를 결정한다.
- **2. 구성도 (네모 3개)**: `[라이선스 변경·취약점]  →  [SBOM 생성·추적]  →  [공급망 위험 통제]`
- **3. 키워드 (3개)**: `SSPL/BSL` · `클라우드 무임승차` · `포크(Fork)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "8" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom" >}})

</details>

<details id="02_SoftwareEngineering_requirements-engineering">
<summary><strong>37. [B] 요구사항 공학</strong></summary>

- **1. 정의 (1줄)**: 요구사항 공학은 이해관계자의 필요를 도출·분석·명세·검증하고 변경과 추적 관계를 관리하는 활동이다.
- **2. 구성도 (네모 3개)**: `[도출]  →  [검증]  →  [요구사항 관리]`
- **3. 키워드 (3개)**: `도·분·명·검` · `RTM (요구사항 추적표)` · `기능/비기능 요구사항`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/requirements-engineering" >}})

</details>

<details id="02_SoftwareEngineering_sw-refactoring-badsmells">
<summary><strong>38. [B] 코드 리팩토링 및 코드 악취</strong></summary>

- **1. 정의 (1줄)**: 리팩터링은 외부에서 관찰되는 동작을 유지하면서 중복·긴 메서드 등 코드 악취가 가리키는 내부 구조를 개선한다.
- **2. 구성도 (네모 3개)**: `[코드 악취 탐지]  →  [동작 보존 리팩토링]  →  [가독성·유지보수성]`
- **3. 키워드 (3개)**: `리팩토링` · `코드 스멜` · `Divergent Change`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-refactoring-badsmells" >}})

</details>

## C급 — 시험 직전 확인 (17개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details id="02_SoftwareEngineering_sw-architecture-styles__2">
<summary><strong>39. [C] 4+1 아키텍처 뷰 모델 (Kruchten)</strong></summary>

- **1. 정의 (1줄)**: 4+1 뷰는 논리·개발·프로세스·물리 관점의 아키텍처를 주요 시나리오로 연결해 설계의 일관성을 확인한다.
- **2. 구성도 (네모 3개)**: `[논리·구현·프로세스·배포]  →  [유스케이스(+1) 중심통합]  →  [이해관계자 다각도 명세]`
- **3. 키워드 (3개)**: `논리 뷰` · `구현 뷰` · `프로세스 뷰`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-architecture-styles" >}})

</details>

<details id="02_SoftwareEngineering_uml-design-pattern__2">
<summary><strong>40. [C] GoF 디자인 패턴 (생성·구조·행위 23종)</strong></summary>

- **1. 정의 (1줄)**: GoF 패턴은 반복되는 객체지향 설계 문제의 해결 방식을 객체 생성·구조 결합·행위 협력으로 분류한 것이다.
- **2. 구성도 (네모 3개)**: `[생성(객체 생성 위임)]  →  [구조(클래스·객체 조합)]  →  [행위(책임분배·재사용)]`
- **3. 키워드 (3개)**: `생성(Singleton/Factory)` · `구조` · `행위(Observer/Strategy)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/uml-design-pattern" >}})

</details>

<details id="02_SoftwareEngineering_mcdc-coverage">
<summary><strong>41. [C] MC/DC와 테스트 커버리지</strong></summary>

- **1. 정의 (1줄)**: MC/DC는 각 조건이 결정 결과를 독립적으로 바꿀 수 있음을 테스트 쌍으로 입증하는 커버리지 기준이다.
- **2. 구성도 (네모 3개)**: `[복합 결정식] → [조건별 독립 영향 쌍] → [실행 기록과 결정 결과 확인]`
- **3. 키워드 (3개)**: `조건·결정 커버리지` · `독립 영향` · `실행 가능한 테스트 쌍`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/mcdc-coverage" >}})

</details>

<details id="02_SoftwareEngineering_mccabe-complexity">
<summary><strong>42. [C] McCabe 순환 복잡도</strong></summary>

- **1. 정의 (1줄)**: 순환 복잡도는 제어 흐름 그래프의 선형 독립 경로 수로, 연결된 단일 모듈에서는 간선 수 − 노드 수 + 2이다.
- **2. 구성도 (네모 3개)**: `[제어 흐름 그래프] → [단일 모듈 E − N + 2] → [기본 경로 선정]`
- **3. 키워드 (3개)**: `간선(E)` · `노드(N)` · `선형 독립 경로`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/mccabe-complexity" >}})

</details>

<details id="02_SoftwareEngineering_sil-hil-testing">
<summary><strong>43. [C] SIL과 HIL 테스팅</strong></summary>

- **1. 정의 (1줄)**: 임베디드·실시간 제어시스템에서 V-모델 통합·시스템 테스트를 수행하는 시뮬레이션 검증 기법이다.
- **2. 구성도 (네모 3개)**: `[SIL]  ↔  [HIL]  →  [비교축: 위치·목적]`
- **3. 키워드 (3개)**: `V-모델` · `ECU` · `실시간(Hard Real-Time)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "9" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sil-hil-testing" >}})

</details>

<details id="02_SoftwareEngineering_uml-design-pattern__1">
<summary><strong>44. [C] UML 구조·행위 다이어그램</strong></summary>

- **1. 정의 (1줄)**: UML 구조 다이어그램은 클래스·컴포넌트 등 정적 관계를, 행위 다이어그램은 메시지·상태 등 동적 변화를 표현한다.
- **2. 구성도 (네모 3개)**: `[구조(클·컴·배·패)]  ↔  [행위(유·시·활·상)]  →  [비교축: 정적·동적·설계소통]`
- **3. 키워드 (3개)**: `구조(클·객·컴·배·패·프)` · `행위(유·시·활·상)` · `클래스/시퀀스`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/uml-design-pattern" >}})

</details>

<details id="02_SoftwareEngineering_sw-testing-fundamentals__2">
<summary><strong>45. [C] V-모델 및 통합 테스팅 (Stub·Driver)</strong></summary>

- **1. 정의 (1줄)**: SDLC 개발 단계(요구·설계·구현)에 대응해 단위 → 통합 → 시스템 → 인수 테스트를 대칭 배치한 검증 모델이다.
- **2. 구성도 (네모 3개)**: `[개발(요·설·구) 대칭]  →  [단·통·시·인 V-모델]  →  [하향(Stub)·상향(Driver)]`
- **3. 키워드 (3개)**: `V-모델(단·통·시·인)` · `하향식(Stub)` · `상향식(Driver)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-testing-fundamentals" >}})

</details>

<details id="02_SoftwareEngineering_solid-principles">
<summary><strong>46. [C] 객체지향 5대 설계 원칙과 다형성, 의존성 주입</strong></summary>

- **1. 정의 (1줄)**: SOLID는 책임과 의존 관계를 분리하는 설계 원칙이다. 다형성을 이용해 같은 인터페이스로 서로 다른 구현을 호출한다.
- **2. 구성도 (네모 3개)**: `[SRP·OCP]  →  [LSP·ISP]  →  [DIP·DI]`
- **3. 키워드 (3개)**: `SRP` · `OCP` · `LSP`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/solid-principles" >}})

</details>

<details id="02_SoftwareEngineering_sw-cost-estimation">
<summary><strong>47. [C] 기능점수(FP) 및 소프트웨어 비용 산정방법</strong></summary>

- **1. 정의 (1줄)**: 기능점수(FP)는 사용자 관점의 언어 독립적 SW 규모 산정법(IFPUG, ISO/IEC 20926)이다.
- **2. 구성도 (네모 3개)**: `[측정 범위 설정]  →  [AFP = UFP×보정계수]  →  [SW개발비 = 보정원가+직접경비+이윤]`
- **3. 키워드 (3개)**: `FP(EI·EO·EQ·ILF·EIF)` · `UFP/AFP` · `「SW사업 대가산정 가이드」`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-cost-estimation" >}})

</details>

<details id="02_SoftwareEngineering_deployment-strategy">
<summary><strong>48. [C] 배포 전략 및 무중단 배포</strong></summary>

- **1. 정의 (1줄)**: 무중단 배포는 롤링·블루그린·카나리 등으로 새 버전에 트래픽을 옮기면서 서비스 연속성을 유지하는 전략이다.
- **2. 구성도 (네모 3개)**: `[신규 버전]  →  [Rolling·Blue/Green·Canary]  →  [점진 전환·롤백]`
- **3. 키워드 (3개)**: `롤링 배포` · `블루-그린` · `카나리`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/deployment-strategy" >}})

</details>

<details id="02_SoftwareEngineering_black-white-box-testing">
<summary><strong>49. [C] 블랙박스 & 경계값 테스트</strong></summary>

- **1. 정의 (1줄)**: 블랙박스 테스트는 명세에서 입출력 조건을 도출하고, 경계값 분석은 입력 구간의 경계와 인접 값을 집중 검증한다.
- **2. 구성도 (네모 3개)**: `[블랙박스 테스팅]  ↔  [화이트박스 테스팅]  →  [비교축: 관점/대상·기법]`
- **3. 키워드 (3개)**: `명세 기반 테스팅` · `구조 기반 테스팅` · `동등분할`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/black-white-box-testing" >}})

</details>

<details id="02_SoftwareEngineering_performance-testing-littlelaw">
<summary><strong>50. [C] 성능 테스트와 리틀의 법칙(Little's Law)</strong></summary>

- **1. 정의 (1줄)**: 부하 상황에서 시스템의 속도·확장성·안정성을 비즈니스 요구 기준으로 검증하는 비기능 테스트이다.
- **2. 구성도 (네모 3개)**: `[목표 동시사용자·응답시간]  →  [L=λW·부하테스트]  →  [필요 TPS·병목 검증]`
- **3. 키워드 (3개)**: `Little's Law(L=λW)` · `TPS` · `부하/스트레스/내구성/스파이크 테스트`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/performance-testing-littlelaw" >}})

</details>

<details id="02_SoftwareEngineering_sw-architecture-styles__1">
<summary><strong>51. [C] 소프트웨어 아키텍처 스타일 & ATAM 평가</strong></summary>

- **1. 정의 (1줄)**: 아키텍처 스타일은 구성요소의 연결 규칙을 정한다. ATAM은 품질 시나리오로 설계의 위험과 상충 관계를 분석한다.
- **2. 구성도 (네모 3개)**: `[아키텍처 스타일 선택]  →  [ATAM·유틸리티 트리]  →  [감도·트레이드오프·위험점]`
- **3. 키워드 (3개)**: `Layered` · `Event-Driven` · `Pipe-Filter`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-architecture-styles" >}})

</details>

<details id="02_SoftwareEngineering_sw-testing-fundamentals__1">
<summary><strong>52. [C] 소프트웨어 테스팅 7원칙 및 테스트 용이성</strong></summary>

- **1. 정의 (1줄)**: 테스팅 7원칙은 검증의 한계와 우선순위를 설명하며, 테스트 용이성은 입력 제어와 결과 관찰이 얼마나 쉬운지를 나타낸다.
- **2. 구성도 (네모 3개)**: `[결함 위험·맥락] → [입력 제어·결과 관찰] → [회귀시험 갱신]`
- **3. 키워드 (3개)**: `결함 집중` · `반복 시험의 한계` · `제어성·관찰성`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-testing-fundamentals" >}})

</details>

<details id="02_SoftwareEngineering_agile-estimation">
<summary><strong>53. [C] 애자일 규모/일정 산정 기법</strong></summary>

- **1. 정의 (1줄)**: 애자일 팀은 스토리 포인트로 일의 상대 크기를 추정하고 과거 반복의 완료량을 이용해 가능한 범위와 일정을 예측한다.
- **2. 구성도 (네모 3개)**: `[사용자 스토리]  →  [Planning Poker·Story Point]  →  [Velocity·일정 예측]`
- **3. 키워드 (3개)**: `User Story (INVEST)` · `Story Point` · `Planning Poker`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/agile-estimation" >}})

</details>

<details id="02_SoftwareEngineering_qa-qc-7tools">
<summary><strong>54. [C] 품질보증(QA)/품질통제(QC)와 QC 7도구</strong></summary>

- **1. 정의 (1줄)**: QA는 프로세스 중심의 예방 활동이고 QC는 산출물 결함을 검사·수정하는 제품 중심 활동이다.
- **2. 구성도 (네모 3개)**: `[QA]  ↔  [QC]  →  [비교축: 대상/시점·비용효과]`
- **3. 키워드 (3개)**: `QA(프로세스)` · `QC(제품)` · `Barry Boehm 결함비용법칙`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/qa-qc-7tools" >}})

</details>

<details id="02_SoftwareEngineering_configuration-management-baseline">
<summary><strong>55. [C] 형상관리와 기준선</strong></summary>

- **1. 정의 (1줄)**: 형상관리는 소프트웨어 전 생명주기 산출물(형상항목)의 변경을 체계적으로 관리해 무결성과 추적성을 보장하는 프로세스이다.
- **2. 구성도 (네모 3개)**: `[형상항목·변경요청]  →  [CCB·버전통제]  →  [기준선·무결성·추적성]`
- **3. 키워드 (3개)**: `형상항목(CI)` · `CCB` · `변경요청(CR)`
- **관련 교재**: {{< book-chapter "02_SoftwareEngineering" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/configuration-management-baseline" >}})

</details>
