---
title: "소프트웨어공학 앵커노트"
weight: 2
tags: ["앵커노트", "소프트웨어공학", "백지훈련", "1교시"]
draft: false
---

# 소프트웨어공학 — 3줄 앵커노트 (47개)

> **분포**: **A급 15개** · B급 19개 · C급 13개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 1줄 ② 구성도(네모 3개) ③ 키워드 3개**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요.

## A급 — 매일 2분 착화 (최우선) (15개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] AI 생성 코드·오픈웨이트 모델의 오픈소스 라이선스 리스크</strong></summary>

- **1. 정의 (1줄)**: 생성형 AI가 학습한 코드베이스 기반 코드 생성이나 오픈웨이트 모델 활용 시, 원본 오픈소스 라이선스 의무(고지·소스 공개·동일조건 배포)의 승계 여부가 불분명해 발생하는 컴플라이언스 리스크이다.
- **2. 구성도 (네모 3개)**: `[정책 수립]  →  [커밋단계 스캔]  →  [정기 감사]`
- **3. 키워드 (3개)**: `License Contamination` · `Provenance` · `Copyleft`
- **두음 힌트**: 출·오·저 (AI 생성 코드 3대 핵심 위험: 출처 불투명성(Provenance 부재), 오염(License Contamination), 저작권 귀속 불명확)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ai-generated-code-license-risk" >}})

</details>

<details>
<summary><strong>02. [A] AI 소프트웨어 품질 보증 테스트 기법</strong></summary>

- **1. 정의 (1줄)**: 확률적 특성으로 기존 오라클 적용이 어려운 AI 소프트웨어를 위해 메타모픽 테스트, 뉴런 커버리지(DeepGauge), 적대적 강건성 검증(안전반경 최대화·형식검증)을 적용하는 특화 테스트 기법이다.
- **2. 구성도 (네모 3개)**: `[AI 모델·입력]  →  [메타모픽·커버리지·강건성]  →  [품질·안전 검증]`
- **3. 키워드 (3개)**: `테스트 오라클 문제` · `메타모픽 관계(MR)` · `KMNC/NBC/SNAC/TKNC`
- **두음 힌트**: 메·뉴·안 (AI SW 품질보증 3대 축: 메타모픽 테스트, 뉴런 커버리지, 안전 반경 최대화/형식 검증)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ai-sw-testing" >}})

</details>

<details>
<summary><strong>03. [A] CI/CD (지속적 통합/지속적 배포)</strong></summary>

- **1. 정의 (1줄)**: 코드 변경사항을 짧은 주기로 통합·검증하는 CI(지속적 통합)와 운영 환경까지 신속·안전하게 전달·배포하는 CD(지속적 전달·배포)로 구성된 DevOps 핵심 자동화 방법론이다.
- **2. 구성도 (네모 3개)**: `[소스]  →  [패키징]  →  [모니터링]`
- **3. 키워드 (3개)**: `Jenkins/GitHub Actions/GitLab CI` · `Continuous Delivery vs Deployment` · `카나리·블루그린`
- **두음 힌트**: 소·빌·테·패·배·모 (CI/CD 파이프라인 6단계: 소스, 빌드, 테스트, 패키징, 배포, 모니터링)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ci-cd" >}})

</details>

<details>
<summary><strong>04. [A] DevSecOps와 소프트웨어 보안 품질</strong></summary>

- **1. 정의 (1줄)**: DevSecOps는 "Shift Left" 원칙에 따라 파이프라인 초기부터 보안 검사를 자동화하는 방법론이다.
- **2. 구성도 (네모 3개)**: `[코드·빌드]  →  [SAST·SCA·DAST 보안게이트]  →  [배포·운영 보안]`
- **3. 키워드 (3개)**: `Shift Left` · `SAST/DAST/SCA/IAST` · `보안 게이트(Security Gate)`
- **두음 힌트**: SAST·DAST·SCA·IAST (보안 자동화 4대 도구 계열: SAST(정적분석), DAST(동적분석), SCA(오픈소스 구성분석)…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/devsecops-security-quality" >}})

</details>

<details>
<summary><strong>05. [A] ISMP와 ISP, EA/ITA 비교</strong></summary>

- **1. 정의 (1줄)**: 특정 소프트웨어 사업의 RFP 마련을 위해 기능점수(FP) 도출 가능 수준까지 요건을 상세화하고 구축 전략을 수립하는 활동이다.
- **2. 구성도 (네모 3개)**: `[ISP·EA 전사전략]  →  [ISMP 요건·기능점수]  →  [RFP·사업발주]`
- **3. 키워드 (3개)**: `ISMP` · `ISP(정보전략계획)` · `EA/ITA(전사아키텍처)`
- **두음 힌트**: 착·방·요·구·이 (ISMP 수행 5단계: 착수 및 참여자 결정, 방향성 수립, 요건 분석, 구조 및 요건 정의, 이행 방안 수립)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ismp-isp" >}})

</details>

<details>
<summary><strong>06. [A] ISO/IEC 25010 소프트웨어 품질모델</strong></summary>

- **1. 정의 (1줄)**: SQuaRE 시리즈의 핵심 국제표준으로, ISO/IEC 25010:2023은 기존 2011년판 8대 특성을 안전성(Safety) 추가 등 9대 제품품질 특성으로 재편했고, 사용품질 모델은 ISO/IEC 25019:2023으로 분리되었다.
- **2. 구성도 (네모 3개)**: `[ISO/IEC 25010]  →  [ISO/IEC 25019]  →  [SQuaRE 시리즈]`
- **3. 키워드 (3개)**: `SQuaRE` · `ISO/IEC 25010:2023(9대 특성)` · `ISO/IEC 25019:2023(사용품질)`
- **두음 힌트**: 기·성·호·상·신·보·유·유·안 (ISO/IEC 25010:2023 제품품질 9대 특성: 기능적합성, 성능효율성, 호환성, 상호작용능력, 신뢰성, 보안성, 유지보수성…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/iso-25010" >}})

</details>

<details>
<summary><strong>07. [A] ITA 기반 H/W 용량산정</strong></summary>

- **1. 정의 (1줄)**: 목표 시스템의 업무 처리 요구를 충족하는 CPU·Memory·Storage·Network의 최소 규모를 정량 산출하는 프로세스이다.
- **2. 구성도 (네모 3개)**: `[업무 요구사항 분석]  →  [자원별 용량 계산]  →  [최종 H/W 사양 결정]`
- **3. 키워드 (3개)**: `TPS` · `피크 배율` · `목표 CPU 활용률`
- **두음 힌트**: 피·목·동·트·데 (H/W 용량산정 5대 결정점: 피크배율, 목표CPU활용률, 동시사용자수, 트랜잭션당 자원소비량, 데이터증가율)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/hw-capacity-planning" >}})

</details>

<details>
<summary><strong>08. [A] SW 유지보수 및 3R</strong></summary>

- **1. 정의 (1줄)**: 소프트웨어 자산 수명 연장을 위해 Lehman 진화 법칙과 표준 유지보수 유형(수정·적응·완전·예방)을 적용하고, 레거시를 분석·개선하는 3R(역공학·재공학·재개발) 기술이다.
- **2. 구성도 (네모 3개)**: `[레거시 소스코드]  →  [개량된 고품질 SW]  →  [신규 플랫폼 / 신 시스템]`
- **3. 키워드 (3개)**: `Lehman 8대 진화 법칙` · `ISO/IEC/IEEE 14764` · `역공학`
- **두음 힌트**: 수·적·완·예 (ISO/IEC/IEEE 14764 유지보수 4대 유형: 수정형, 적응형, 완전형, 예방형)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-maintenance-3r" >}})

</details>

<details>
<summary><strong>09. [A] 기능안전성 및 ISO 26262</strong></summary>

- **1. 정의 (1줄)**: 전기·전자(E/E) 시스템의 오작동이나 고장으로 인한 위험을 방지해 안전을 확보하는 기능안전성 원칙과, 이를 차량 E/E 시스템에 적용한 자동차 국제표준 ISO 26262이다.
- **2. 구성도 (네모 3개)**: `[아이템 정의]  →  [시스템 / HW / SW 안전 설계]  →  [안전 인증 검증]`
- **3. 키워드 (3개)**: `ASIL (S·E·C)` · `HARA(위해성평가)` · `FMEA (상향식)`
- **두음 힌트**: S·E·C (ASIL 평가 3대 요소: Severity 심각도(S0~S3), Exposure 노출 가능성(E0~E4)…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/functional-safety-iso26262" >}})

</details>

<details>
<summary><strong>10. [A] 데브옵스, SRE, 플랫폼 엔지니어링</strong></summary>

- **1. 정의 (1줄)**: 개발과 운영의 단절을 극복하는 DevOps 사상을 소프트웨어 공학 방식으로 실현한 SRE(사이트 신뢰성 공학)와, 개발팀 인지 부하를 줄이기 위해 내부 개발자 플랫폼(IDP)을 구축하는 플랫폼 엔지니어링이다.
- **2. 구성도 (네모 3개)**: `[DevOps 전달흐름]  →  [SRE 신뢰성·SLO]  →  [IDP 셀프서비스]`
- **3. 키워드 (3개)**: `CALMS(문·자·린·측·공)` · `SLI/SLO/Error Budget` · `4대 황금 신호(지·트·에·포)`
- **두음 힌트**: 문·자·린·측·공 (DevOps 핵심 가치 CALMS: 문화 Culture, 자동화 Automation, 린 Lean, 측정 Measurement, 공유 Sharing)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/devops-sre-platform" >}})

</details>

<details>
<summary><strong>11. [A] 로우코드/노코드와 제품계열 방법론</strong></summary>

- **1. 정의 (1줄)**: 시각적 개발로 앱을 신속히 만드는 로우코드·노코드와 공통 핵심자산(Core Assets)으로 제품군을 체계 생산하는 SPL(제품계열)은, 재사용 기반 위에서 변형 제품을 빠르게 생산하는 소프트웨어 생산성 향상 기법이다.
- **2. 구성도 (네모 3개)**: `[로우코드/노코드]  ↔  [SPL]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `시민개발자` · `WYSIWYG` · `벤더 종속(Vendor Lock-in)`
- **두음 힌트**: 벤·성·보·커·기 (로우코드 5대 한계점: 벤더종속, 성능한계, 보안위험, 커스터마이징한계, 기술부채)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/lowcode-productline" >}})

</details>

<details>
<summary><strong>12. [A] 상속보다 조합 (Composition over Inheritance)</strong></summary>

- **1. 정의 (1줄)**: 객체지향 설계에서 코드 재사용 시 상속의 경직성과 높은 결합도 문제를 피하기 위해, 클래스 상속(Inheritance)보다 객체 조합(Composition)을 우선 고려해야 한다는 GoF의 핵심 설계 원칙이다.
- **2. 구성도 (네모 3개)**: `[상속: is-a·강결합]  ↔  [조합: has-a·위임]  →  [유연한 재사용]`
- **3. 키워드 (3개)**: `is-a vs has-a` · `Delegation(위임)` · `Strategy Pattern`
- **두음 힌트**: 강·캡·유·다·불 (상속 5대 문제점: 강한 결합(White-box재사용), 캡슐화 위반, 유연성 부족(정적바인딩), 다중상속 복잡성(다이아몬드문제)…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/composition-over-inheritance" >}})

</details>

<details>
<summary><strong>13. [A] 실험적 검증 기법 (A/B 테스트, Benchmark·PoC·Pilot)</strong></summary>

- **1. 정의 (1줄)**: 두 버전을 무작위 노출해 통계적 우열을 검증하는 A/B 테스팅과 기술·성능·적합성을 단계적으로 검증하는 Benchmark·PoC·Pilot은, 도입 전 데이터 기반으로 리스크를 줄이는 실험적 검증 기법이다.
- **2. 구성도 (네모 3개)**: `[Benchmark Test]  →  [기술 실현 가능성 확인]  →  [전사 확대 결정]`
- **3. 키워드 (3개)**: `p-value` · `검정력(Power)` · `피킹(Peeking) 문제`
- **두음 힌트**: 가·지·샘·무·실·통·의 (A/B 테스팅 7단계: 가설 수립, 지표 선정, 샘플크기 계산, 무작위 배분, 실험 실행, 통계 분석, 의사결정)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/experimental-validation-testing" >}})

</details>

<details>
<summary><strong>14. [A] 애자일 개발방법론</strong></summary>

- **1. 정의 (1줄)**: 불확실성이 높은 환경에서 짧은 개발 주기(Sprint)를 반복하며 작동하는 소프트웨어를 신속히 인도하고, 고객 피드백을 상시 반영하는 고객·인간 중심 개발방법론이다.
- **2. 구성도 (네모 3개)**: `[제품 백로그]  →  [스프린트·데일리스크럼]  →  [증분·리뷰·피드백]`
- **3. 키워드 (3개)**: `애자일 4대 선언` · `스크럼(계·스·일·데·회)` · `XP(용·단·의·피·존)`
- **두음 힌트**: 개·동·고·변 (애자일 4대 가치: 개인과 상호작용, 동작하는 SW, 고객 협력, 변화 대응)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/agile-sw-development" >}})

</details>

<details>
<summary><strong>15. [A] 카오스 엔지니어링 (Chaos Engineering)</strong></summary>

- **1. 정의 (1줄)**: "장애는 필연적으로 발생한다"는 전제로 Netflix Chaos Monkey에서 유래했으며, 운영 중인 분산 시스템에 의도적으로 장애를 주입해 복원력(Resilience)을 사전 검증하는 실천 방법론이다.
- **2. 구성도 (네모 3개)**: `[정상상태 정의]  →  [실제 장애주입]  →  [결과관찰·학습]`
- **3. 키워드 (3개)**: `Fault Injection` · `Steady State` · `Blast Radius`
- **두음 힌트**: 정·가·주·관 (카오스 엔지니어링 4단계: 정상상태 정의, 가설 수립, 장애 주입, 관찰·학습)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/chaos-engineering" >}})

</details>

## B급 — 주 2~3회 확장 (19개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>16. [B] MLOps와 DevOps 비교</strong></summary>

- **1. 정의 (1줄)**: 코드 개발·운영을 통합하는 DevOps에 데이터·모델의 지속적 학습(CT)을 결합한 MLOps, IT 운영에 AI를 적용하는 AIOps, 프롬프트·환각·토큰 비용까지 관리하는 LLMOps로 확장되는 AI 운영 방법론이다.
- **2. 구성도 (네모 3개)**: `[DevOps: CI·CD]  ↔  [MLOps: CI·CD·CT]  →  [모델 운영·확장]`
- **3. 키워드 (3개)**: `CI/CD/CT` · `데이터·개념 드리프트` · `Feature Store`
- **두음 힌트**: CI·CD·CT (MLOps 3대 파이프라인: CI 지속적 통합, CD 지속적 배포, CT 지속적 학습 — DevOps 대비 CT 추가)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/mlops-devops" >}})

</details>

<details>
<summary><strong>17. [B] MSA 아키텍처</strong></summary>

- **1. 정의 (1줄)**: 애플리케이션을 비즈니스 영역(Bounded Context) 단위로 분할해 독립적으로 배포하고 확장할 수 있는 소규모 서비스 집합으로 설계하는 아키텍처 스타일이다.
- **2. 구성도 (네모 3개)**: `[API Gateway]  →  [독립 서비스·개별 DB]  →  [개별 배포·확장]`
- **3. 키워드 (3개)**: `DDD(Bounded Context)` · `Database-per-Service` · `API Gateway`
- **두음 힌트**: 게·메·서·사 (MSA 도입 필수 패턴: API 게이트웨이, 서비스 메쉬, 서킷 브레이커, Saga(사) 패턴)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/msa-architecture" >}})

</details>

<details>
<summary><strong>18. [B] SLA, SLO, Error Budget</strong></summary>

- **1. 정의 (1줄)**: 서비스 안정성과 혁신의 균형을 위해 정량 지표 SLI를 바탕으로 내부 목표 SLO와 고객 계약 SLA를 수립하고, 허용 가능한 오류 총량인 오류예산을 제어 수단으로 활용하는 품질관리 기법이다.
- **2. 구성도 (네모 3개)**: `[SLI]  →  [오류 예산]  →  [SLA]`
- **3. 키워드 (3개)**: `SLI (지표)` · `SLO (목표)` · `SLA (합의)`
- **두음 힌트**: 지·목·합 (품질 관리 3단계 체계: 지표 SLI, 목표 SLO, 합의/계약 SLA)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sla-slo-error-budget" >}})

</details>

<details>
<summary><strong>19. [B] SW 테스트 기초 및 원칙</strong></summary>

- **1. 정의 (1줄)**: 고품질 소프트웨어 확보를 위해 테스트 7원칙을 바탕으로 SDLC에 대응하는 V-모델(단·통·시·인) 검증을 수행하고, 리스크(발생가능성×영향도) 기준으로 테스트 자원을 배분하는 활동이다.
- **2. 구성도 (네모 3개)**: `[요구사항 정의]  →  [상세 설계]  →  [단위 테스트]`
- **3. 키워드 (3개)**: `테스트 7원칙` · `V-모델 (단·통·시·인)` · `통합테스트 (상향식/하향식)`
- **두음 힌트**: 결·완·초·의·가·살·정 (테스트 7원칙: 결함존재, 완벽불가, 초기테스팅, 결함 의집, 가짜약오류, 살충제, 정황의존)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-testing-fundamentals" >}})

</details>

<details>
<summary><strong>20. [B] SW사업 단계별 발주제도와 상용 SW 직접구매</strong></summary>

- **1. 정의 (1줄)**: 기획·분석과 설계·구현을 분리 계약해 불확실성을 관리하는 단계별 발주제도(행안부 지침)와 상용 SW를 SW사와 직접 계약하는 상용SW 직접구매는, SI 종속과 불공정 하도급을 개선하는 공공 SW 발주 혁신 제도이다.
- **2. 구성도 (네모 3개)**: `[단계별 발주]  ↔  [분리발주]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `단계별 발주(행안부 지침)` · `분리발주` · `나라장터(G2B)`
- **두음 힌트**: 계·분·검·발 (단계별 발주 표준 프로세스: 사업계획 → 1단계(분석) 발주 → 산출물 검수 → 2단계(설계/구현) 발주)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-procurement-process" >}})

</details>

<details>
<summary><strong>21. [B] TA와 AA (기술 아키텍트 vs 애플리케이션 아키텍트)</strong></summary>

- **1. 정의 (1줄)**: TA는 인프라·플랫폼·네트워크·보안 등 기술 아키텍처를 설계하고, AA는 비즈니스 요구사항을 MSA·API 등 소프트웨어 구조로 변환한다.
- **2. 구성도 (네모 3개)**: `[TA]  ↔  [AA]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `인프라 아키텍처` · `애플리케이션 아키텍처` · `K8s/IaC`
- **두음 힌트**: 인·플·네·보 (TA 관심 범위: 인프라, 플랫폼, 네트워크, 보안)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/ta-aa-architect" >}})

</details>

<details>
<summary><strong>22. [B] UML 행위 다이어그램 (Activity·State·Use-Case)</strong></summary>

- **1. 정의 (1줄)**: 시스템의 동적 동작을 표현하는 UML 행위 다이어그램으로, 업무 흐름의 활동 다이어그램, 객체 상태 전이의 상태 다이어그램, 외부 행위자와의 상호작용을 나타내는 유스케이스 다이어그램을 분석·설계에 상호보완적으로 활용한다.
- **2. 구성도 (네모 3개)**: `[Activity: 업무흐름]  ↔  [State: 상태전이]  ↔  [Use Case: 상호작용]`
- **3. 키워드 (3개)**: `스윔레인` · `포크/조인` · `히스토리 상태`
- **두음 힌트**: 유·시·활·상·협 (UML 5대 행위 다이어그램: 유스케이스, 시퀀스, 활동, 상태, 협력)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/uml-behavior-diagrams" >}})

</details>

<details>
<summary><strong>23. [B] 관찰 가능성(Observability)과 Logs·Metrics·Traces</strong></summary>

- **1. 정의 (1줄)**: 사전 정의 지표를 감시하는 모니터링과 달리, 로그·메트릭·트레이스 등 외부 신호만으로 내부 상태를 추론해 예상치 못한 문제까지 진단하는 시스템 속성이 관찰 가능성(Observability)이며, MSA 환경에서 필수적이다.
- **2. 구성도 (네모 3개)**: `[모니터링]  ↔  [관찰가능성]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `Known-Unknowns vs Unknown-Unknowns` · `Logs/Metrics/Traces` · `RCA`
- **두음 힌트**: 로·메·트 (Observability 3대 신호: 로그, 메트릭, 트레이스)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/observability-logs-metrics-traces" >}})

</details>

<details>
<summary><strong>24. [B] 소프트웨어 개발방법론의 발전과정</strong></summary>

- **1. 정의 (1줄)**: SDLC 전 과정의 생산성과 품질을 높이는 절차·기법·도구 체계로, 개발 중심축이 프로세스(구조적), 데이터(정보공학), 객체(객체지향), 컴포넌트(CBD), 사람(애자일) 순으로 통제 중심에서 불확실성 수용 중심으로 진화한 패러다임 계보이다.
- **2. 구성도 (네모 3개)**: `[1970s 구조적]  →  [1990s 객체지향]  →  [2000s~ 애자일]`
- **3. 키워드 (3개)**: `구조적 방법론(DFD/DD)` · `정보공학(ERD)` · `객체지향(UML/SOLID)`
- **두음 힌트**: 구·정·객·C·애 (SW 개발방법론 5대 발전 흐름: 구조적(1970s) → 정보공학(1980s) → 객체지향(1990s) → CBD(2000s) → 애자일(2000s~…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-development-methodology-evolution" >}})

</details>

<details>
<summary><strong>25. [B] 소프트웨어 기술 부채(SW Technical Debt)</strong></summary>

- **1. 정의 (1줄)**: Ward Cunningham이 제시한 개념으로, 단기 편의를 위해 차선의 설계·구현을 선택할 때 미래에 발생하는 추가 작업(이자)을 금융 부채에 비유한다.
- **2. 구성도 (네모 3개)**: `[단기 편의적 설계/구현 선택]  →  [우선순위화]  →  [레지스트리 추적]`
- **3. 키워드 (3개)**: `Ward Cunningham` · `Boy Scout Rule` · `SonarQube`
- **두음 힌트**: 코·설·테·문·인·보 (기술 부채 6대 유형: 코드 부채, 설계 부채, 테스트 부채, 문서 부채, 인프라 부채, 보안 부채)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-technical-debt" >}})

</details>

<details>
<summary><strong>26. [B] 소프트웨어 설계 원리 (추상화, 정보은닉, 단계적분해, 모듈화)</strong></summary>

- **1. 정의 (1줄)**: 소프트웨어 복잡성을 관리하는 4대 설계 원칙으로, 추상화, Parnas(1972)가 제안해 내부 구현을 은폐하는 정보은닉, 단계적 분해, 모듈화가 유기적으로 연결되어 유지보수성과 재사용성의 기반이 된다.
- **2. 구성도 (네모 3개)**: `[복잡한 문제]  →  [추상화·은닉·단계적분해]  →  [모듈화·유지보수성]`
- **3. 키워드 (3개)**: `추상화(기능/자료/제어)` · `Parnas 정보은닉` · `단계적분해(Top-Down)`
- **두음 힌트**: 추·정·단·모 (SW 4대 설계 원리 순서: 추상화 → 정보은닉 → 단계적분해 → 모듈화)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/information-hiding" >}})

</details>

<details>
<summary><strong>27. [B] 소프트웨어 테일러링</strong></summary>

- **1. 정의 (1줄)**: 조직의 표준 소프트웨어 개발 방법론과 프로세스를 개별 프로젝트의 규모·위험도·기술 특성·일정에 맞게 추가·삭제·수정해 최적화하는 맞춤형 프로세스 조정 활동이다.
- **2. 구성도 (네모 3개)**: `[조직 표준 개발방법론]  →  [테일러링 매트릭스 작성]  →  [프로젝트 특화 방법론 적용 및 피드백]`
- **3. 키워드 (3개)**: `방법론 커스터마이징` · `테일러링 절차(특·정·정·승·문)` · `고려 요인(내·외)`
- **두음 힌트**: 특·정·정·승·문 (테일러링 수행 절차: 프로젝트 특성 정의 ➔ 정합성 분석 ➔ 테일러링안 정의 ➔ 승인 ➔ 문서화)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-tailoring" >}})

</details>

<details>
<summary><strong>28. [B] 소프트웨어 품질보증(SQA)과 인스펙션</strong></summary>

- **1. 정의 (1줄)**: SQA는 개발 프로세스와 산출물이 품질 기준을 충족하는지 체계적으로 확인하는 활동이다.
- **2. 구성도 (네모 3개)**: `[인스펙션]  ↔  [워크스루/동료검토]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `ISO/IEC 25010` · `Fagan Inspection` · `정적 검토`
- **두음 힌트**: 계·개·준·회·재·후 (Fagan 인스펙션 6단계: 계획, 개요 설명, 준비(개별 검토), 회의, 재작업, 후속 조치)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-quality-assurance-inspection" >}})

</details>

<details>
<summary><strong>29. [B] 소프트웨어 품질성능 평가시험 (GS인증)</strong></summary>

- **1. 정의 (1줄)**: 소프트웨어의 기능·비기능 품질 요구 충족 여부를 ISO/IEC 25010(SQuaRE) 국제표준 모델로 시험·인증하는 제도이다.
- **2. 구성도 (네모 3개)**: `[신청]  →  [결함 수정 → 재시험]  →  [공공 조달 가산점]`
- **3. 키워드 (3개)**: `ISO/IEC 25010` · `SQuaRE` · `GS인증(TTA)`
- **두음 힌트**: 기·성·호·사·신·보·유·이 (ISO/IEC 25010:2011 8대 특성, 현행 국내 GS시험 준거…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-quality-performance-test" >}})

</details>

<details>
<summary><strong>30. [B] 소프트웨어 프로세스(SP) 품질인증</strong></summary>

- **1. 정의 (1줄)**: 소프트웨어 진흥법에 근거해 조직의 개발·관리 프로세스 역량 수준을 공인 기준(CMMI·SPICE)으로 평가하고 등급을 부여하는 국내 프로세스 품질인증 제도이다.
- **2. 구성도 (네모 3개)**: `[조직 표준 프로세스]  →  [형상/품질/위험 관리]  →  [SP 품질인증 획득]`
- **3. 키워드 (3개)**: `SW진흥법` · `프로세스 영역 (프·프·개·형·품·위)` · `심사 등급 (관·정·정·최)`
- **두음 힌트**: 프·프·개·형·품·위 (6대 프로세스 영역: 프로세스 관리, 프로젝트 관리, 개발, 형상관리, 품질보증, 위험관리)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sp-software-process-quality" >}})

</details>

<details>
<summary><strong>31. [B] 슈퍼앱(Super App)과 미니앱(Mini App) 아키텍처</strong></summary>

- **1. 정의 (1줄)**: 메신저·결제 등 핵심 기반 앱 위에 다양한 독립 서비스(미니앱)를 동적 탑재해, 사용자가 단일 앱에서 금융·쇼핑·교통 등 일상 서비스를 원스톱으로 이용하게 하는 통합 플랫폼 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[Super App 플랫폼]  →  [Mini App·공통 API]  →  [통합 생태계·확장]`
- **3. 키워드 (3개)**: `슈퍼앱` · `미니앱(Mini App)` · `멀티앱`
- **두음 힌트**: 단·미·통·생 (슈퍼앱 4대 요소: 단일 진입점/SSO, 미니앱 런타임, 통합 결제·인증, 개방형 생태계)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/super-app-mini-app" >}})

</details>

<details>
<summary><strong>32. [B] 오픈소스 라이선스 정책 변경과 SBOM 공급망 관리</strong></summary>

- **1. 정의 (1줄)**: 클라우드 무임승차 문제로 Redis·MongoDB 등이 개방형에서 준폐쇄형(SSPL·BSL)으로 전환되면서, SW 구성요소·라이선스·취약점을 기계 판독 형식으로 관리하는 SBOM이 공급망 보안의 핵심 수단으로 활용된다.
- **2. 구성도 (네모 3개)**: `[라이선스 변경·취약점]  →  [SBOM 생성·추적]  →  [공급망 위험 통제]`
- **3. 키워드 (3개)**: `SSPL/BSL` · `클라우드 무임승차` · `포크(Fork)`
- **두음 힌트**: M·A·G·S·B (오픈소스 라이선스 스펙트럼: MIT/Apache(개방형) → GPL계열(카피레프트) → SSPL·BSL(준폐쇄형))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/opensource-license-sbom" >}})

</details>

<details>
<summary><strong>33. [B] 요구사항 공학</strong></summary>

- **1. 정의 (1줄)**: 소프트웨어 생명주기(SDLC) 전 과정에서 이해관계자의 요구사항을 체계적으로 도출·분석·명세·검증(도·분·명·검)하고, 변경사항을 추적·통제(협·기·추·변)하는 시스템 엔지니어링 활동이다.
- **2. 구성도 (네모 3개)**: `[도출]  →  [검증]  →  [요구사항 관리]`
- **3. 키워드 (3개)**: `도·분·명·검` · `RTM (요구사항 추적표)` · `기능/비기능 요구사항`
- **두음 힌트**: 도·분·명·검 (요구사항 개발 프로세스: 도출 ➔ 분석 ➔ 명세 ➔ 검증)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/requirements-engineering" >}})

</details>

<details>
<summary><strong>34. [B] 코드 리팩토링 및 코드 악취</strong></summary>

- **1. 정의 (1줄)**: 외부 기능 동작은 그대로 유지하면서 내부 가독성과 구조를 개선하는 리팩토링과, 결합도 증가·응집도 저하 등 리팩토링이 필요한 신호를 탐지해 통제하는 코드 악취(중·대·발·산) 관리 기술이다.
- **2. 구성도 (네모 3개)**: `[코드 악취 탐지]  →  [동작 보존 리팩토링]  →  [가독성·유지보수성]`
- **3. 키워드 (3개)**: `리팩토링` · `코드 스멜` · `Divergent Change`
- **두음 힌트**: 중·대·발·산 (대표적 리팩토링 대상 코드 악취 4종: 중복 코드 Duplicated, 대형 클래스 Large Class, 발산적 변경 Divergent Change…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-refactoring-badsmells" >}})

</details>

## C급 — 시험 직전 확인 (13개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>35. [C] MCDC & 커버리지</strong></summary>

- **1. 정의 (1줄)**: 복합 조건식 내 각 개별 조건이 다른 조건의 영향 없이 전체 결정 결과에 독립적으로 영향을 미치는 경로를 검증하는 고신뢰성 화이트박스 커버리지 기법이다.
- **2. 구성도 (네모 3개)**: `[복합 조건·결정식]  →  [MCDC 독립영향 검증]  →  [n+1 테스트케이스]`
- **3. 키워드 (3개)**: `구문/결정/조건 커버리지` · `MCDC ($n+1$ 케이스)` · `독립적 영향력`
- **두음 힌트**: 구·결·조·조건결·M·다 (화이트박스 커버리지 강도: 구문 ➔ 결정 ➔ 조건 ➔ 조건/결정 ➔ MCDC ➔ 다중조건)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/mcdc-coverage" >}})

</details>

<details>
<summary><strong>36. [C] McCabe 순환 복잡도</strong></summary>

- **1. 정의 (1줄)**: 프로그램의 제어흐름그래프(CFG) 위상 구조를 분석해 선형 독립 경로 수($V(G)=E-N+2$, 단일 모듈 $P=1$ 기준; 일반식 $E-N+2P$)를 산출함으로써, 모듈의 논리적 복잡도와 최소 테스트 케이스 수를 정량 측정하는 정적 품질 메트릭이다.
- **2. 구성도 (네모 3개)**: `[제어흐름그래프]  →  [V(G)=E-N+2P]  →  [독립경로·최소 테스트]`
- **3. 키워드 (3개)**: `제어 흐름 그래프(CFG)` · `간선(E)` · `노드(V)`
- **두음 힌트**: E − V + 2 (순환 복잡도 기본 공식: 간선 수 E − 노드 수 V + 2)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/mccabe-complexity" >}})

</details>

<details>
<summary><strong>37. [C] SIL과 HIL 테스팅</strong></summary>

- **1. 정의 (1줄)**: 임베디드·실시간 제어시스템에서 V-모델 통합·시스템 테스트를 수행하는 시뮬레이션 검증 기법이다.
- **2. 구성도 (네모 3개)**: `[SIL]  ↔  [HIL]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `V-모델` · `ECU` · `실시간(Hard Real-Time)`
- **두음 힌트**: M·S·P·H (임베디드 검증 4단계 순서: MIL(모델) → SIL(소프트웨어) → PIL(프로세서) → HIL(하드웨어), 점진적으로 실물에 근접)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sil-hil-testing" >}})

</details>

<details>
<summary><strong>38. [C] UML 및 디자인 패턴</strong></summary>

- **1. 정의 (1줄)**: 고품질 객체지향 설계를 위한 5대 원칙(SOLID), 시스템 구조와 동적 행위를 시각화하는 표준 모델링 언어 UML, 반복되는 설계 문제를 해결하는 GoF 디자인 패턴(생·구·행)을 아우르는 종합 설계 기술이다.
- **2. 구성도 (네모 3개)**: `[UML 모델링]  →  [생성·구조·행위 패턴]  →  [유연한 설계·재사용]`
- **3. 키워드 (3개)**: `SOLID` · `정적/동적 UML` · `생·구·행 디자인 패턴`
- **두음 힌트**: S·O·L·I·D (객체지향 5대 원칙: SRP 단일 책임, OCP 개방 폐쇄, LSP 리스코프 치환, ISP 인터페이스 분리, DIP 의존 역전)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/uml-design-pattern" >}})

</details>

<details>
<summary><strong>39. [C] 객체지향 5대 설계 원칙과 다형성, 의존성 주입</strong></summary>

- **1. 정의 (1줄)**: 유지보수성과 확장성을 높이는 5대 객체지향 설계 원칙(SOLID), 구현체를 유연하게 교체하게 하는 다형성, 그리고 의존성 역전 원칙(DIP)을 실행 시점에 구현하는 의존성 주입(DI) 기법이다.
- **2. 구성도 (네모 3개)**: `[SRP·OCP]  →  [LSP·ISP]  →  [DIP·DI]`
- **3. 키워드 (3개)**: `SRP` · `OCP` · `LSP`
- **두음 힌트**: 단·개·리·인·의: SRP·OCP·LSP·ISP·DIP
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/solid-principles" >}})

</details>

<details>
<summary><strong>40. [C] 기능점수(FP) 및 소프트웨어 비용 산정방법</strong></summary>

- **1. 정의 (1줄)**: 기능점수(FP)는 사용자 관점의 언어 독립적 SW 규모 산정법(IFPUG, ISO/IEC 20926)이다.
- **2. 구성도 (네모 3개)**: `[측정 범위 설정]  →  [AFP = UFP×보정계수]  →  [SW개발비 = 보정원가+직접경비+이윤]`
- **3. 키워드 (3개)**: `FP(EI·EO·EQ·ILF·EIF)` · `UFP/AFP` · `「SW사업 대가산정 가이드」`
- **두음 힌트**: EI·EO·EQ·ILF·EIF (기능점수 5대 요소: 외부입력 EI, 외부출력 EO, 외부조회 EQ, 내부논리파일 ILF, 외부인터페이스파일 EIF)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-cost-estimation" >}})

</details>

<details>
<summary><strong>41. [C] 배포 전략 및 무중단 배포</strong></summary>

- **1. 정의 (1줄)**: 운영 중인 서비스의 다운타임과 장애 위험을 최소화하며 신규 버전을 안전하게 릴리즈하기 위해, 트래픽을 점진적으로 전환·검증하는 무중단 배포(Rolling·Blue/Green·Canary) 전략이다.
- **2. 구성도 (네모 3개)**: `[신규 버전]  →  [Rolling·Blue/Green·Canary]  →  [점진 전환·롤백]`
- **3. 키워드 (3개)**: `롤링 배포` · `블루-그린` · `카나리`
- **두음 힌트**: 롤·블·카 (대표적인 무중단 배포 전략 3종: 롤링 Rolling, 블루-그린 Blue-Green, 카나리 Canary)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/deployment-strategy" >}})

</details>

<details>
<summary><strong>42. [C] 블랙박스 & 경계값 테스트</strong></summary>

- **1. 정의 (1줄)**: 요구사항 명세를 기반으로 외부 기능의 정합성을 검증하는 블랙박스 테스팅과, 내부 소스코드의 제어 구조 및 데이터 흐름을 직접 검증하는 화이트박스 테스팅의 기법과 절차이다.
- **2. 구성도 (네모 3개)**: `[블랙박스 테스팅]  ↔  [화이트박스 테스팅]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `명세 기반 테스팅` · `구조 기반 테스팅` · `동등분할`
- **두음 힌트**: 동·경·의·상·유 (블랙박스(명세 기반) 테스트 기법: 동등분할, 경계값분석, 의사결정테이블, 상태전이, 유스케이스)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/black-white-box-testing" >}})

</details>

<details>
<summary><strong>43. [C] 성능 테스트와 리틀의 법칙(Little's Law)</strong></summary>

- **1. 정의 (1줄)**: 부하 상황에서 시스템의 속도·확장성·안정성을 비즈니스 요구 기준으로 검증하는 비기능 테스트이다.
- **2. 구성도 (네모 3개)**: `[목표 동시사용자·응답시간]  →  [L=λW·부하테스트]  →  [필요 TPS·병목 검증]`
- **3. 키워드 (3개)**: `Little's Law(L=λW)` · `TPS` · `부하/스트레스/내구성/스파이크 테스트`
- **두음 힌트**: 부·스·내·스 (성능 테스트 4종: 부하(Load), 스트레스(Stress), 내구성(Endurance/Soak), 스파이크(Spike))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/performance-testing-littlelaw" >}})

</details>

<details>
<summary><strong>44. [C] 소프트웨어 아키텍처 스타일</strong></summary>

- **1. 정의 (1줄)**: 시스템의 핵심 컴포넌트·상호작용·제약조건을 규정하는 검증된 구조적 설계 패턴(아키텍처 스타일)과, 이해관계자 관점별로 시스템을 다각도로 명세·검증하는 Kruchten의 4+1 뷰 모델이다.
- **2. 구성도 (네모 3개)**: `[품질속성·요구]  →  [계층·파이프·MVC·MSA]  →  [스타일 선택·트레이드오프]`
- **3. 키워드 (3개)**: `Layered` · `Event-Driven` · `Pipe-Filter`
- **두음 힌트**: 논·구·프·배·유: 4+1 뷰 — 논리·구현·프로세스·배포 뷰 + 유스케이스
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-architecture-styles" >}})

</details>

<details>
<summary><strong>45. [C] 애자일 규모/일정 산정 기법</strong></summary>

- **1. 정의 (1줄)**: 고정 시간 추정의 한계를 극복하기 위해 스토리의 복잡도와 위험을 스토리 포인트로 상대 산정하고, 플래닝 포커 등 협업 합의로 범위를 조율하는 애자일 일정 관리 기법이다.
- **2. 구성도 (네모 3개)**: `[사용자 스토리]  →  [Planning Poker·Story Point]  →  [Velocity·일정 예측]`
- **3. 키워드 (3개)**: `User Story (INVEST)` · `Story Point` · `Planning Poker`
- **두음 힌트**: 인·베·스·트 (사용자 스토리 품질 요건 INVEST 원칙: 독립적 Independent, 타협가능 Negotiable, 가치있는 Valuable…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/agile-estimation" >}})

</details>

<details>
<summary><strong>46. [C] 품질보증(QA)/품질통제(QC)와 QC 7도구</strong></summary>

- **1. 정의 (1줄)**: QA는 프로세스 중심의 예방 활동이고 QC는 산출물 결함을 검사·수정하는 제품 중심 활동이다.
- **2. 구성도 (네모 3개)**: `[QA]  ↔  [QC]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `QA(프로세스)` · `QC(제품)` · `Barry Boehm 결함비용법칙`
- **두음 힌트**: 파·특·히·산·체·층·관 (구 QC 7도구: 파레토도, 특성요인도, 히스토그램, 산점도, 체크시트, 층별, 관리도)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/qa-qc-7tools" >}})

</details>

<details>
<summary><strong>47. [C] 형상관리와 기준선</strong></summary>

- **1. 정의 (1줄)**: 형상관리는 소프트웨어 전 생명주기 산출물(형상항목)의 변경을 체계적으로 관리해 무결성과 추적성을 보장하는 프로세스이다.
- **2. 구성도 (네모 3개)**: `[형상항목·변경요청]  →  [CCB·버전통제]  →  [기준선·무결성·추적성]`
- **3. 키워드 (3개)**: `형상항목(CI)` · `CCB` · `변경요청(CR)`
- **두음 힌트**: 식·통·기·감 (형상관리 4대 활동: 식별, 통제, 기록(상태 기록), 감사)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/02_SoftwareEngineering/configuration-management-baseline" >}})

</details>
