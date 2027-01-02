---
title: "정보보안 앵커노트"
weight: 6
tags: ["앵커노트", "정보보안", "백지훈련", "1교시"]
draft: false
---

# 정보보안 — 3줄 앵커노트 (74개)

> **분포**: **A급 25개** · B급 26개 · C급 23개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 (1줄) ② 구성도 (네모 3개) ③ 키워드 (3개)**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(두음과 상세 답안은 링노트·서브노트 참고)*

## A급 — 매일 2분 착화 (최우선) (25개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details id="06_InfoSecurity_model-inversion-membership-inference">
<summary><strong>01. [A] AI 시스템 취약점 분류와 모델 전도·멤버십 추론 공격</strong></summary>

- **1. 정의 (1줄)**: AI 학습·추론·인프라 3단계 취약점 체계와, 모델의 학습 기억 성질을 악용해 예측값·신뢰도 출력을 역분석하여 원본 학습 데이터를 복원·판별하는 추론 공격이다.
- **2. 구성도 (네모 3개)**: `[모델 전도]  ↔  [멤버십 추론]  →  [비교축: 목표]`
- **3. 키워드 (3개)**: `Data Poisoning` · `Backdoor` · `Model Inversion`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/model-inversion-membership-inference" >}})

</details>

<details id="06_InfoSecurity_ai-adversarial-attacks__1">
<summary><strong>02. [A] AI 적대적 공격 (포·이·엑·전)</strong></summary>

- **1. 정의 (1줄)**: 학습 데이터 오염이나 미세한 입력 노이즈(Perturbation)를 주입해 AI 모델의 오분류·역공학·데이터 유출을 유도하는 공격이다.
- **2. 구성도 (네모 3개)**: `[오염·섭동 노이즈 주입]  →  [포이즌·이베이전·추출·전복]  →  [오분류·모델/데이터유출]`
- **3. 키워드 (3개)**: `Poisoning` · `Evasion` · `Extraction`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ai-adversarial-attacks" >}})

</details>

<details id="06_InfoSecurity_ai-adversarial-attacks__2">
<summary><strong>03. [A] AI 프라이버시 보호 (동·차·연)</strong></summary>

- **1. 정의 (1줄)**: AI 학습·추론 과정에서 개인정보와 민감 학습 데이터의 노출을 완화하는 프라이버시 보존 기술이다.
- **2. 구성도 (네모 3개)**: `[민감 학습·추론 데이터]  →  [동형암호·차분프라이버시·연합]  →  [데이터 비노출 AI활용]`
- **3. 키워드 (3개)**: `동형암호(FHE)` · `차분프라이버시(DP)` · `연합학습(FL)`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ai-adversarial-attacks" >}})

</details>

<details id="06_InfoSecurity_ai-privacy-biometric-threats">
<summary><strong>04. [A] AI 프라이버시 위협: 생명주기별 이슈, 안면인식 결제, 딥페이크</strong></summary>

- **1. 정의 (1줄)**: AI 생명주기 전반의 개인정보 침해 위험과, 안면인식 결제 및 비동의 합성 미디어(딥페이크)로 인한 신종 프라이버시·인증 위협이다.
- **2. 구성도 (네모 3개)**: `[수집·학습·추론 생애주기]  →  [재식별·생체·딥페이크 위협]  →  [PET·동의·통제]`
- **3. 키워드 (3개)**: `Memorization` · `Machine Unlearning` · `FAR/FRR`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ai-privacy-biometric-threats" >}})

</details>

<details id="06_InfoSecurity_asn1-ber-der-encoding">
<summary><strong>05. [A] ASN.1 Tag 인코딩과 BER/DER/CER 비교</strong></summary>

- **1. 정의 (1줄)**: ASN.1 값은 태그·길이·값(TLV)으로 인코딩할 수 있으며 DER과 CER은 BER을 제한해 표현을 정규화한다.
- **2. 구성도 (네모 3개)**: `[TLV: 태그·길이·값] → [BER: 여러 인코딩 허용] → [제약: DER 확정 길이 ｜ CER 긴 문자열 분할]`
- **3. 키워드 (3개)**: `TLV·태그 번호` · `BER의 인코딩 선택` · `DER·CER 정규화`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/asn1-ber-der-encoding" >}})

</details>

<details id="06_InfoSecurity_common-criteria-cc">
<summary><strong>06. [A] CC(Common Criteria) 공통평가기준</strong></summary>

- **1. 정의 (1줄)**: CC는 평가 대상의 보안기능과 보증 요구사항을 명세하고 평가하는 공통 기준이다. 인증서 상호인정은 협정의 적용 범위를 확인한다.
- **2. 구성도 (네모 3개)**: `[보호프로파일·보안목표명세서] → [평가 대상의 기능·보증 평가] → [인증 범위 확인]`
- **3. 키워드 (3개)**: `ISO/IEC 15408` · `SFR/SAR` · `TOE/PP/ST`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/common-criteria-cc" >}})

</details>

<details id="06_InfoSecurity_siem-soar-ctem__2">
<summary><strong>07. [A] CTEM (지속적 위협노출관리)</strong></summary>

- **1. 정의 (1줄)**: CTEM은 디지털 자산의 보안 노출을 지속적으로 발견·우선순위화하고 검증 결과를 개선 조치에 연결하는 프로그램이다.
- **2. 구성도 (네모 3개)**: `[범위·발견·우선순위화]  →  [ASM·BAS 지속적 검증]  →  [동원·공격표면 선제축소]`
- **3. 키워드 (3개)**: `Gartner 2022` · `ASM(공격표면관리)` · `BAS(침해공격시뮬레이션)`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/siem-soar-ctem" >}})

</details>

<details id="06_InfoSecurity_isms-isms-p-simplified__1">
<summary><strong>08. [A] ISMS · ISMS-P 인증체계 (80·101)</strong></summary>

- **1. 정의 (1줄)**: 국내 정보보호 관리체계 인증 ISMS(80개: 관리체계 16 + 보호대책 64)와 개인정보보호를 통합한 ISMS-P(101개: +개인정보 처리 21)이다.
- **2. 구성도 (네모 3개)**: `[관리체계16+보호대책64]  →  [개인정보21 통합(PDCA)]  →  [ISMS(80)·ISMS-P(101)]`
- **3. 키워드 (3개)**: `정보통신망법 §47` · `개인정보보호법 §32의2` · `PDCA`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/isms-isms-p-simplified" >}})

</details>

<details id="06_InfoSecurity_privacy-governance-pbd-pia-iso__2">
<summary><strong>09. [A] ISO/IEC 29100 & ISO/IEC 27701 (개인정보 국제표준)</strong></summary>

- **1. 정의 (1줄)**: ISO/IEC 29100은 개인정보 보호 원칙을, ISO/IEC 27701:2025는 독립형 PIMS 요구사항을 제시한다.
- **2. 구성도 (네모 3개)**: `[29100: 개인정보 보호 11원칙] ↔ [27701:2025 독립형 PIMS] / [비교축: 원칙·경영시스템 요구사항]`
- **3. 키워드 (3개)**: `ISO/IEC 29100` · `ISO/IEC 27701:2025` · `PIMS`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/privacy-governance-pbd-pia-iso" >}})

</details>

<details id="06_InfoSecurity_mcp-security">
<summary><strong>10. [A] MCP(Model Context Protocol) 보안 취약점</strong></summary>

- **1. 정의 (1줄)**: LLM과 외부 도구·데이터를 연결하는 MCP 도입 시, 파일·DB·API 실행 권한 부여로 발생하는 7대 보안 취약점(프·권·오·악·민·S·도)과 대응 체계이다.
- **2. 구성도 (네모 3개)**: `[Host·Client·Server·Tool]  →  [Prompt·권한·공급망 공격]  →  [격리·승인·검증]`
- **3. 키워드 (3개)**: `Host-Client-Server` · `stdio/Streamable HTTP` · `간접 인젝션`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/mcp-security" >}})

</details>

<details id="06_InfoSecurity_ot-ics-security-purdue-62443">
<summary><strong>11. [A] OT/ICS 보안 — 파듀(Purdue) 모델과 ISA/IEC 62443</strong></summary>

- **1. 정의 (1줄)**: 파듀 모델은 산업제어 환경의 기능을 계층화하고, ISA/IEC 62443은 산업자동화 시스템의 보안 요구를 정한다.
- **2. 구성도 (네모 3개)**: `[IT·DMZ·OT 계층]  →  [Purdue Zone·Conduit / IEC 62443]  →  [격리·산업제어 보호]`
- **3. 키워드 (3개)**: `Purdue Model(L0~L5)` · `ISA/IEC 62443` · `Zone/Conduit`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ot-ics-security-purdue-62443" >}})

</details>

<details id="06_InfoSecurity_siem-soar-ctem__1">
<summary><strong>12. [A] SIEM & SOAR 기반 SOC 운영</strong></summary>

- **1. 정의 (1줄)**: SIEM은 로그를 수집·분석해 위협을 탐지하고, SOAR는 플레이북으로 대응을 조율·자동화한다.
- **2. 구성도 (네모 3개)**: `[전사 로그 중앙수집]  →  [SIEM 상관분석·SOAR 플레이북]  →  [위협탐지·MTTR 단축]`
- **3. 키워드 (3개)**: `SIM+SEM` · `상관분석(Correlation)` · `Playbook`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/siem-soar-ctem" >}})

</details>

<details id="06_InfoSecurity_ttps-attack-surface-lateral-movement__1">
<summary><strong>13. [A] TTPs 및 MITRE ATT&CK 프레임워크</strong></summary>

- **1. 정의 (1줄)**: MITRE ATT&CK은 관측된 공격자 행위를 전술·기법·절차로 정리해 위협 탐지와 대응을 돕는 지식베이스다.
- **2. 구성도 (네모 3개)**: `[행위 관측] → [ATT&CK: 전술·기법·절차] → [탐지 범위 점검·대응]`
- **3. 키워드 (3개)**: `전술·기법·절차` · `Enterprise v20: 15개 전술` · `탐지 범위 평가`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ttps-attack-surface-lateral-movement" >}})

</details>

<details id="06_InfoSecurity_ai-frontier-model-security-threat">
<summary><strong>14. [A] 고성능 AI 모델(프론티어 모델)의 보안 위협</strong></summary>

- **1. 정의 (1줄)**: 프론티어 AI의 보안 위협은 외부 주체의 모델 악용과 자율적 행위에 대한 통제 상실 위험을 포함한다.
- **2. 구성도 (네모 3개)**: `[프론티어 AI 모델]  →  [공격자 악용 ↔ 자율행동 리스크]  →  [Red Teaming·통제]`
- **3. 키워드 (3개)**: `Dual-use Risk` · `Red Teaming` · `Guardrail`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ai-frontier-model-security-threat" >}})

</details>

<details id="06_InfoSecurity_ttps-attack-surface-lateral-movement__2">
<summary><strong>15. [A] 공격표면 (Attack Surface) 및 ASM</strong></summary>

- **1. 정의 (1줄)**: 외부·내부 공격자가 시스템에 침입하거나 데이터를 탈취할 수 있는 모든 노출 진입점(네트워크·SW·물리·인적·클라우드)의 총합이다.
- **2. 구성도 (네모 3개)**: `[5대 노출 진입점 식별]  →  [ASM 지속탐지·평가]  →  [제로트러스트 표면최소화]`
- **3. 키워드 (3개)**: `공격 벡터` · `ASM(공격표면관리)` · `5대 노출유형`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ttps-attack-surface-lateral-movement" >}})

</details>

<details id="06_InfoSecurity_supply-chain-cloud-native-security__1">
<summary><strong>16. [A] 공급망 보안 (Supply Chain Security & SBOM)</strong></summary>

- **1. 정의 (1줄)**: 소프트웨어·하드웨어 개발·배포·유통 전 과정에서 오픈소스·서드파티 모듈 변조를 차단하는 보안 체계이다.
- **2. 구성도 (네모 3개)**: `[개발·오픈소스·유통]  →  [SBOM(SPDX)·Shift-Left]  →  [서드파티 변조·침해차단]`
- **3. 키워드 (3개)**: `SBOM(SPDX/CycloneDX)` · `SolarWinds/Log4Shell` · `NIST SP 800-161`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security" >}})

</details>

<details id="06_InfoSecurity_covert-social-engineering-attacks__3">
<summary><strong>17. [A] 다크웹 (Dark Web) 및 Tor 양파 라우팅</strong></summary>

- **1. 정의 (1줄)**: 일반 검색엔진에 노출되지 않고 전용 익명 네트워크(Tor)를 통해서만 접근(.onion)할 수 있는 인터넷 심층 영역이다.
- **2. 구성도 (네모 3개)**: `[트래픽 다중암호화]  →  [Tor 양파라우팅·.onion]  →  [익명통신·CTI모니터링]`
- **3. 키워드 (3개)**: `서피스/딥/다크웹` · `Tor 양파 라우팅` · `.onion`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/covert-social-engineering-attacks" >}})

</details>

<details id="06_InfoSecurity_ransomware-bpfdoor-zeroday__1">
<summary><strong>18. [A] 랜섬웨어 & RaaS (Ransomware as a Service)</strong></summary>

- **1. 정의 (1줄)**: 랜섬웨어는 데이터 접근 제한이나 유출 협박으로 금전을 요구하고, RaaS는 이를 서비스 형태로 공급하는 범죄 모델이다.
- **2. 구성도 (네모 3개)**: `[RaaS 유포·침투]  →  [AES+RSA 암호·이중갈취]  →  [3-2-1 불변백업·EDR방어]`
- **3. 키워드 (3개)**: `RaaS` · `AES+RSA 하이브리드` · `이중 갈취`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ransomware-bpfdoor-zeroday" >}})

</details>

<details id="06_InfoSecurity_access-control-secure-os__2">
<summary><strong>19. [A] 보안운영체제 (Secure OS) 및 Bell-LaPadula 모델</strong></summary>

- **1. 정의 (1줄)**: Secure OS는 참조 모니터로 접근을 통제하며, Bell-LaPadula 모델은 보안등급으로 기밀성을 보호한다.
- **2. 구성도 (네모 3개)**: `[주체·객체 보안등급] → [참조 모니터: 읽기·쓰기 검사] → [상위 읽기 금지·하위 쓰기 금지]`
- **3. 키워드 (3개)**: `TCB` · `보안커널` · `참조모니터`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/access-control-secure-os" >}})

</details>

<details id="06_InfoSecurity_covert-social-engineering-attacks__2">
<summary><strong>20. [A] 부채널 공격 (Side-Channel Attack)</strong></summary>

- **1. 정의 (1줄)**: 암호 알고리즘의 수학적 취약점이 아니라, 암호 연산 시 발생하는 연산 시간·전력 소비·전자기파·소리 등 물리적 부가 신호를 분석해 비밀키를 추출하는 공격이다.
- **2. 구성도 (네모 3개)**: `[시간·전력·전자기파]  →  [SPA/DPA·타이밍 분석]  →  [비밀키 추출·상수시간방어]`
- **3. 키워드 (3개)**: `타이밍 공격` · `전력분석(SPA/DPA)` · `전자기파 분석`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/covert-social-engineering-attacks" >}})

</details>

<details id="06_InfoSecurity_ciphertext-attack-hash-function__1">
<summary><strong>21. [A] 암호문 공격 4유형 (COA~CCA)</strong></summary>

- **1. 정의 (1줄)**: 암호 해독 공격자가 확보할 수 있는 정보와 오라클 접근 수준에 따라 분류한 4단계 공격 모델이다.
- **2. 구성도 (네모 3개)**: `[COA(암호문)→KPA(평문)]  →  [CPA(선택평문)→CCA(암호)]  →  [오라클 강도·IND-CCA2]`
- **3. 키워드 (3개)**: `COA` · `KPA` · `CPA`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ciphertext-attack-hash-function" >}})

</details>

<details id="06_InfoSecurity_ecc-pqc-quantum-cryptography__2">
<summary><strong>22. [A] 양자키분배 (QKD, Quantum Key Distribution)</strong></summary>

- **1. 정의 (1줄)**: 양자상태의 측정 교란과 복제 불가 성질을 이용해 비밀키를 합의하는 기술이다.
- **2. 구성도 (네모 3개)**: `[BB84 양자상태 전송]  →  [기저대조·오류율 검증]  →  [도청탐지·비밀키 합의]`
- **3. 키워드 (3개)**: `BB84` · `오류율 통계검증` · `인증된 고전채널`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ecc-pqc-quantum-cryptography" >}})

</details>

<details id="06_InfoSecurity_access-control-secure-os__1">
<summary><strong>23. [A] 접근통제 정책 4유형 (MAC·DAC·RBAC·ABAC)</strong></summary>

- **1. 정의 (1줄)**: 식별·인증·인가 절차로 자원 접근을 제어하는 4대 정책이다.
- **2. 구성도 (네모 3개)**: `[식별·인증·인가 요청]  →  [MAC·DAC·RBAC·ABAC]  →  [등급·역할·속성 통제]`
- **3. 키워드 (3개)**: `식별-인증-인가` · `MAC(강제)` · `DAC(임의)`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/access-control-secure-os" >}})

</details>

<details id="06_InfoSecurity_ttps-attack-surface-lateral-movement__3">
<summary><strong>24. [A] 측면이동 (Lateral Movement) & Cyber Kill Chain</strong></summary>

- **1. 정의 (1줄)**: 측면이동은 침해된 환경 내부에서 다른 시스템으로 접근이 확산되는 행위이며, Kill Chain은 침해 단계를 설명한다.
- **2. 구성도 (네모 3개)**: `[침해 이후 내부 접근 확산] → [동서 트래픽·인증 이상 탐지] → [망 분리·권한관리로 확산 억제]`
- **3. 키워드 (3개)**: `Pass-the-Hash/Ticket` · `마이크로 세그멘테이션` · `PAM/UEBA`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ttps-attack-surface-lateral-movement" >}})

</details>

<details id="06_InfoSecurity_ciphertext-attack-hash-function__2">
<summary><strong>25. [A] 해시함수 취약점 · Rainbow Table 방어</strong></summary>

- **1. 정의 (1줄)**: 단방향 해시함수로 비밀번호를 저장할 때 사전·무차별·레인보우 테이블 공격과 충돌 위험이 존재한다.
- **2. 구성도 (네모 3개)**: `[비밀번호+고유 Salt]  →  [Key Stretching·Argon2]  →  [레인보우테이블 무력화]`
- **3. 키워드 (3개)**: `Rainbow Table` · `Reduction Function` · `Salt`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ciphertext-attack-hash-function" >}})

</details>

## B급 — 주 2~3회 확장 (26개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details id="06_InfoSecurity_ransomware-bpfdoor-zeroday__2">
<summary><strong>26. [B] BPFdoor 백도어</strong></summary>

- **1. 정의 (1줄)**: BPFDoor는 리눅스 환경의 백도어로, 대응 시 프로세스와 네트워크 기록을 대조해 이상 행위를 확인한다.
- **2. 구성도 (네모 3개)**: `[서버 관측 기록] → [프로세스·통신 대조] → [격리·증거 보존]`
- **3. 키워드 (3개)**: `리눅스` · `행위 탐지` · `사고 대응`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ransomware-bpfdoor-zeroday" >}})

</details>

<details id="06_InfoSecurity_ddos-attack-defense">
<summary><strong>27. [B] DDoS 공격 유형 및 방어 솔루션</strong></summary>

- **1. 정의 (1줄)**: DDoS는 분산된 트래픽이 회선이나 서비스 자원을 소진시켜 가용성을 떨어뜨리는 위협으로, 병목 위치별 방어가 필요하다.
- **2. 구성도 (네모 3개)**: `[공격자·Bot]  →  [반사·증폭·자원고갈 트래픽]  →  [Victim·탐지·차단]`
- **3. 키워드 (3개)**: `DRDoS (IP Spoofing)` · `Slowloris` · `RUDY`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ddos-attack-defense" >}})

</details>

<details id="06_InfoSecurity_isms-isms-p-simplified__2">
<summary><strong>28. [B] ISMS-P 간편인증 제도 (2024.7 시행)</strong></summary>

- **1. 정의 (1줄)**: 소규모·중소 사업자의 인증 비용·기간 부담을 낮추어 보안 사각지대를 줄이기 위해 2024년 7월 24일 시행된 특례 제도이다.
- **2. 구성도 (네모 3개)**: `[중소·소규모 사업자]  →  [자가진단·항목/현장간소화]  →  [비용·기간단축(3년유효)]`
- **3. 키워드 (3개)**: `간편인증 특례` · `2024.7.24 시행` · `자가진단도구`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/isms-isms-p-simplified" >}})

</details>

<details id="06_InfoSecurity_owasp-llm-top10-prompt-injection">
<summary><strong>29. [B] OWASP LLM Top 10 2023 아카이브, 프롬프트 인젝션 및 Model DoS</strong></summary>

- **1. 정의 (1줄)**: OWASP LLM Top 10의 2023판은 프롬프트 인젝션을 LLM01, 모델 서비스 거부를 LLM04로 분류한다.
- **2. 구성도 (네모 3개)**: `[사용자·외부 Context]  →  [Prompt Injection·Model DoS]  →  [검증·격리·Rate Limit]`
- **3. 키워드 (3개)**: `2023판 기준` · `LLM01 입력 신뢰 경계` · `LLM04 자원 통제`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/owasp-llm-top10-prompt-injection" >}})

</details>

<details id="06_InfoSecurity_pet-privacy-enhancing-technology">
<summary><strong>30. [B] PET (개인정보 보호 강화기술)</strong></summary>

- **1. 정의 (1줄)**: AI 학습과 의료·금융 데이터 분석에서 개인정보 보호와 데이터 활용성을 동시에 확보하는 기술 총칭이다.
- **2. 구성도 (네모 3개)**: `[개인·민감 데이터]  →  [가명·DP·동형암호·합성데이터]  →  [활용·프라이버시 균형]`
- **3. 키워드 (3개)**: `동형암호(HE)` · `차분프라이버시(DP)` · `연합학습(FL)`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/pet-privacy-enhancing-technology" >}})

</details>

<details id="06_InfoSecurity_privacy-governance-pbd-pia-iso__1">
<summary><strong>31. [B] PbD (Privacy by Design, 개인정보 중심 설계)</strong></summary>

- **1. 정의 (1줄)**: 시스템 기획·설계 초기 단계부터 사후 대응이 아닌 사전 예방적으로 프라이버시 보호를 기본값으로 내재화하는 설계 철학(GDPR 제25조)이다.
- **2. 구성도 (네모 3개)**: `[기획·설계 초기단계]  →  [7대원칙·기본값 내재화]  →  [사전예방 프라이버시]`
- **3. 키워드 (3개)**: `GDPR 제25조` · `사전 예방` · `기본값 프라이버시`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/privacy-governance-pbd-pia-iso" >}})

</details>

<details id="06_InfoSecurity_oauth-saml__3">
<summary><strong>32. [B] SAML 2.0 (SSO 표준)</strong></summary>

- **1. 정의 (1줄)**: SAML 2.0은 신원 제공자가 발행한 XML 형식의 인증·속성 주장 등을 서비스 제공자가 검증해 연합 인증과 SSO를 지원하는 표준이다.
- **2. 구성도 (네모 3개)**: `[IdP 인증·XML 서명]  →  [SAML Assertion 교환]  →  [SP 연동 엔터프라이즈SSO]`
- **3. 키워드 (3개)**: `XML 기반` · `SAML Assertion` · `IdP/SP`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/oauth-saml" >}})

</details>

<details id="06_InfoSecurity_transport-layer-security-ssl-ipsec-vpn__1">
<summary><strong>33. [B] SSL/TLS 핸드셰이크 · 전송보안</strong></summary>

- **1. 정의 (1줄)**: 응용·전송계층 사이(L4/L7)에서 공개키 인증과 대칭키 암호화로 통신 구간을 보호하는 표준 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[공개키 인증·키교환]  →  [TLS 1.3 1-RTT·AEAD]  →  [PFS·L4/L7 구간암호화]`
- **3. 키워드 (3개)**: `TLS 1.2/1.3` · `Handshake` · `Pre-Master/Master Secret`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/transport-layer-security-ssl-ipsec-vpn" >}})

</details>

<details id="06_InfoSecurity_pseudonymization-data-safe-zone__1">
<summary><strong>34. [B] 가명처리 8대 기법 · 처리 절차</strong></summary>

- **1. 정의 (1줄)**: 추가 정보 없이는 특정 개인을 식별할 수 없도록 일부를 삭제·대체하는 비식별 처리 기법이다.
- **2. 구성도 (네모 3개)**: `[목적설정·위험성검토]  →  [삭제·대체·총계·범주화]  →  [추가정보 분리·결합활용]`
- **3. 키워드 (3개)**: `개인정보보호법 §28의2` · `재식별 금지` · `추가정보 분리보관`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/pseudonymization-data-safe-zone" >}})

</details>

<details id="06_InfoSecurity_pseudonymization-data-safe-zone__2">
<summary><strong>35. [B] 개인정보 · 데이터 안심구역</strong></summary>

- **1. 정의 (1줄)**: 민감·가명·미개방 데이터를 반출 없이 안전한 폐쇄·격리 환경에서 분석·활용하도록 지원하는 법정 구역이다.
- **2. 구성도 (네모 3개)**: `[미개방·가명 데이터]  →  [폐쇄·격리 분석환경]  →  [제로반출·안전데이터활용]`
- **3. 키워드 (3개)**: `개보위` · `K-DATA` · `데이터산업법`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/pseudonymization-data-safe-zone" >}})

</details>

<details id="06_InfoSecurity_privacy-governance-pbd-pia-iso__3">
<summary><strong>36. [B] 개인정보 영향평가 (PIA, Privacy Impact Assessment)</strong></summary>

- **1. 정의 (1줄)**: 개인정보 영향평가는 개인정보파일의 구축·변경 등에 따른 침해 위험을 사전에 분석하고 개선 방안을 마련하는 절차다.
- **2. 구성도 (네모 3개)**: `[구축·변경 사전단계]  →  [침해위험 분석·개선계획]  →  [법정예방·사전적정성]`
- **3. 키워드 (3개)**: `개인정보보호법 제33조` · `ISO/IEC 29134` · `DPIA(GDPR 제35조)`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/privacy-governance-pbd-pia-iso" >}})

</details>

<details id="06_InfoSecurity_n2sf-network-security">
<summary><strong>37. [B] 국가 망 보안체계 N²SF</strong></summary>

- **1. 정의 (1줄)**: N²SF는 국가·공공기관 업무와 데이터 중요도에 따라 보안등급과 접근통제를 차등 적용하는 망 보안체계이다.
- **2. 구성도 (네모 3개)**: `[업무·데이터 중요도]  →  [등급분류·제로트러스트 통제]  →  [망 보안·운영 모니터링]`
- **3. 키워드 (3개)**: `물리적 망분리 한계` · `차등화 보안` · `위험기반 접근`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/n2sf-network-security" >}})

</details>

<details id="06_InfoSecurity_wifi-security-network-devices__1">
<summary><strong>38. [B] 네트워크 보안 장비 (FW·IDS·IPS·VPN)</strong></summary>

- **1. 정의 (1줄)**: 경계·내부망에서 차단·탐지·방지·암호화를 계층적으로 수행하는 4대 보안 장비이다.
- **2. 구성도 (네모 3개)**: `[FW(차단)·IDS(탐지)]  →  [IPS(방지)·VPN(암호화)]  →  [경계·내부 다계층 방어]`
- **3. 키워드 (3개)**: `패킷필터링` · `Stateful` · `WAF`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/wifi-security-network-devices" >}})

</details>

<details id="06_InfoSecurity_digital-forensics-principles">
<summary><strong>39. [B] 디지털 포렌식 5대 원칙</strong></summary>

- **1. 정의 (1줄)**: 디지털 포렌식은 전자 증거를 적법하게 수집·보존·분석해 증거의 무결성과 처리 과정의 신뢰성을 입증하는 활동이다.
- **2. 구성도 (네모 3개)**: `[현장 식별·수집]  →  [무결성·연계보관·분석]  →  [재현·보고·법정 제출]`
- **3. 키워드 (3개)**: `정·재·신·연·무` · `Chain of Custody` · `쓰기 방지 장치`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/digital-forensics-principles" >}})

</details>

<details id="06_InfoSecurity_digital-forensics-artifact">
<summary><strong>40. [B] 디지털 포렌식 아티팩트 (Windows 아티팩트 유형)</strong></summary>

- **1. 정의 (1줄)**: 디지털 포렌식 아티팩트는 운영체제와 앱이 남긴 기록으로, 여러 출처의 시각과 행위 정보를 대조해 사건을 재구성하는 데 쓰인다.
- **2. 구성도 (네모 3개)**: `[Disk·Memory·Registry·Log]  →  [Artifact 수집·Timeline 분석]  →  [사용자 행위·증거 재구성]`
- **3. 키워드 (3개)**: `NTUSER.DAT/SAM` · `$MFT` · `Prefetch(*.pf)`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/digital-forensics-artifact" >}})

</details>

<details id="06_InfoSecurity_wifi-security-network-devices__2">
<summary><strong>41. [B] 무선랜 보안 계보 (WEP → WPA3)</strong></summary>

- **1. 정의 (1줄)**: IEEE 802.11 무선랜의 기밀성·인증을 강화해 온 보안 표준 계보이다.
- **2. 구성도 (네모 3개)**: `[WEP(RC4)→WPA(TKIP)]  →  [WPA2(AES-CCMP)→WPA3]  →  [SAE·802.1X 무선보안]`
- **3. 키워드 (3개)**: `WEP(RC4/24bit IV)` · `802.1X/RADIUS` · `WPA(TKIP)`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/wifi-security-network-devices" >}})

</details>

<details id="06_InfoSecurity_spoofing-attack">
<summary><strong>42. [B] 스푸핑(Spoofing) 공격: ARP/IP/DNS</strong></summary>

- **1. 정의 (1줄)**: 스푸핑은 주소·이름 등 식별 정보를 위조해 다른 주체로 오인시키는 위협으로, 계층별 출처 확인과 무결성 검증이 필요하다.
- **2. 구성도 (네모 3개)**: `[ARP 스푸핑 기반 MITM 구성]  →  [ARP요청]  →  [가짜 ARP Reply]`
- **3. 키워드 (3개)**: `ARP Reply 조작` · `IP 출발지 위조` · `DNS 캐시 포이즈닝`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/spoofing-attack" >}})

</details>

<details id="06_InfoSecurity_ecc-pqc-quantum-cryptography__3">
<summary><strong>43. [B] 양자내성암호 (PQC, Post-Quantum Cryptography)</strong></summary>

- **1. 정의 (1줄)**: 양자 공격에도 안전할 것으로 평가되는 격자·해시·코드 기반 난제를 활용하는 공개키 암호이다.
- **2. 구성도 (네모 3개)**: `[격자·해시·코드 난제]  →  [ML-KEM·ML-DSA·SLH-DSA]  →  [양자안전·암호민첩성]`
- **3. 키워드 (3개)**: `ML-KEM(키 캡슐화)` · `ML-DSA/SLH-DSA(서명)` · `FIPS 203~205`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ecc-pqc-quantum-cryptography" >}})

</details>

<details id="06_InfoSecurity_owasp-top10-security">
<summary><strong>44. [B] 웹 취약점 표준 가이드라인 OWASP Top 10</strong></summary>

- **1. 정의 (1줄)**: OWASP Top 10은 주요 웹 애플리케이션 위험을 분류한다. 각 위험을 설계·구현 단계의 예방 통제와 검증 항목에 연결한다.
- **2. 구성도 (네모 3개)**: `[웹 입력·인증·권한]  →  [OWASP 취약점·공격]  →  [Secure Coding·WAF·검증]`
- **3. 키워드 (3개)**: `OWASP Top 10:2025` · `SQL Injection` · `XSS`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/owasp-top10-security" >}})

</details>

<details id="06_InfoSecurity_digital-envelope-dual-signature__1">
<summary><strong>45. [B] 전자봉투 (Digital Envelope)</strong></summary>

- **1. 정의 (1줄)**: 대칭키의 고속 암호화와 비대칭키의 안전한 키 배송을 결합한 하이브리드 암호화 기법이다.
- **2. 구성도 (네모 3개)**: `[평문→세션키 암호화]  →  [세션키→수신자공개키]  →  [고속암호·안전키배송]`
- **3. 키워드 (3개)**: `하이브리드 암호화` · `세션키` · `공개키 암호화`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/digital-envelope-dual-signature" >}})

</details>

<details id="06_InfoSecurity_information-security-cia-goals">
<summary><strong>46. [B] 정보보안 3대 목적과 위협 공격 (CIA 트라이어드)</strong></summary>

- **1. 정의 (1줄)**: 인가되지 않은 접근·사용·폭로·수정·파괴로부터 정보와 정보시스템을 보호해 기밀성·무결성·가용성(CIA)을 확보하는 활동이다.
- **2. 구성도 (네모 3개)**: `[기밀성 C]  ↔  [무결성 I]  ↔  [가용성 A]`
- **3. 키워드 (3개)**: `기밀성` · `무결성` · `가용성`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/information-security-cia-goals" >}})

</details>

<details id="06_InfoSecurity_info-security-compliance">
<summary><strong>47. [B] 정보보호 컴플라이언스</strong></summary>

- **1. 정의 (1줄)**: 조직의 정보보호 활동이 국내외 법령, 자율규제(인증·표준), 내부 정책을 충족하도록 통제를 수립·운영·검증하는 체계이다.
- **2. 구성도 (네모 3개)**: `[거버넌스]  →  [기술적통제]  →  [교육·문화]`
- **3. 키워드 (3개)**: `과징금(매출액 3%)` · `ISMS-P` · `GDPR/CCPA`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/info-security-compliance" >}})

</details>

<details id="06_InfoSecurity_zero-trust-architecture">
<summary><strong>48. [B] 제로 트러스트 보안 모델 및 ZTNA</strong></summary>

- **1. 정의 (1줄)**: 제로 트러스트는 네트워크 위치만으로 신뢰하지 않고 주체·단말·자원과 요청 맥락을 평가해 최소한의 권한을 부여한다.
- **2. 구성도 (네모 3개)**: `[사용자·기기·요청]  →  [PE·PA·PEP 지속검증]  →  [최소권한·세션 통제]`
- **3. 키워드 (3개)**: `NIST SP 800-207(PE/PA/PEP)` · `CISA 성숙도 2.0(5기둥·4단계)` · `SDP/ZTNA`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/zero-trust-architecture" >}})

</details>

<details id="06_InfoSecurity_ransomware-bpfdoor-zeroday__3">
<summary><strong>49. [B] 제로데이 (Zero-Day) 취약점</strong></summary>

- **1. 정의 (1줄)**: 소프트웨어 제조사가 아직 인지하지 못해 공식 보안 패치가 존재하지 않는 상태에서 공격자에게 발견·악용되는 치명적 취약점이다.
- **2. 구성도 (네모 3개)**: `[공식패치 부재 취약점]  →  [CVE 공개 전 악용]  →  [가상패칭·행위기반 EDR]`
- **3. 키워드 (3개)**: `패치 부재` · `CVE 공개` · `Log4Shell`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ransomware-bpfdoor-zeroday" >}})

</details>

<details id="06_InfoSecurity_supply-chain-cloud-native-security__2">
<summary><strong>50. [B] 클라우드 네이티브 보안 (4C 모델 & CNAPP)</strong></summary>

- **1. 정의 (1줄)**: 컨테이너·쿠버네티스·MSA 환경에 맞춰 코드·컨테이너·클러스터·클라우드(4C) 전 계층을 보호하는 보안 체계이다.
- **2. 구성도 (네모 3개)**: `[4C(코드·컨테이너·클러·클라)]  →  [CNAPP(CSPM+CWPP)·mTLS]  →  [MSA·K8s 전계층 보호]`
- **3. 키워드 (3개)**: `4C 모델` · `CNAPP(CSPM+CWPP)` · `Istio mTLS`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security" >}})

</details>

<details id="06_InfoSecurity_ecc-pqc-quantum-cryptography__1">
<summary><strong>51. [B] 타원곡선 암호 (ECC, Elliptic Curve Cryptography)</strong></summary>

- **1. 정의 (1줄)**: 타원곡선 암호는 타원곡선 위 점의 연산을 사용하는 공개키 암호 기술로, 키 합의와 전자서명 등에 활용한다.
- **2. 구성도 (네모 3개)**: `[유한체 타원곡선(ECDLP)]  →  [ECDH·ECDSA 연산]  →  [짧은키(256b)·저전력]`
- **3. 키워드 (3개)**: `ECDLP(P=kG)` · `ECDH/ECDHE` · `ECDSA`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ecc-pqc-quantum-cryptography" >}})

</details>

## C급 — 시험 직전 확인 (23개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details id="06_InfoSecurity_apec-cbpr-cross-border-privacy">
<summary><strong>52. [C] APEC CBPR (국경 간 프라이버시 규칙)</strong></summary>

- **1. 정의 (1줄)**: CBPR은 참여 기업의 국경 간 개인정보 처리 체계가 공통 프라이버시 기준을 충족하는지 평가하는 인증 제도다.
- **2. 구성도 (네모 3개)**: `[기업의 개인정보 처리 체계] → [기준 충족 평가] → [인증·이전 근거 별도 확인]`
- **3. 키워드 (3개)**: `APEC CBPR` · `프라이버시 9원칙` · `개인정보 국외이전`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/apec-cbpr-cross-border-privacy" >}})

</details>

<details id="06_InfoSecurity_api-aiot-security">
<summary><strong>53. [C] API 보안과 AIoT 보안</strong></summary>

- **1. 정의 (1줄)**: API 보안은 호출 주체와 대상 자원의 권한을 확인하며, AIoT 보안은 단말 신뢰와 데이터·모델·업데이트의 무결성까지 관리한다.
- **2. 구성도 (네모 3개)**: `[API 보안]  ↔  [AIoT 보안]  →  [비교축: 위협대상·대응축]`
- **3. 키워드 (3개)**: `OWASP API Security Top 10` · `BOLA/BFLA` · `API Gateway`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/api-aiot-security" >}})

</details>

<details id="06_InfoSecurity_drm-dlp-content-protection">
<summary><strong>54. [C] DRM(디지털저작권관리)과 DLP(데이터유출방지)</strong></summary>

- **1. 정의 (1줄)**: 콘텐츠를 암호화와 라이선스로 통제해 저작권을 보호하는 DRM과, 조직 내 민감 데이터의 비인가 외부 유출을 감시·차단하는 DLP를 말한다.
- **2. 구성도 (네모 3개)**: `[DRM]  ↔  [DLP]  →  [비교축: 보호대상·접근방식·적용사례]`
- **3. 키워드 (3개)**: `콘텐츠 패키저/라이선스서버` · `워터마킹` · `네트워크·엔드포인트·스토리지·클라우드 DLP`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/drm-dlp-content-protection" >}})

</details>

<details id="06_InfoSecurity_fds-fraud-detection-system">
<summary><strong>55. [C] FDS(이상금융거래탐지시스템)</strong></summary>

- **1. 정의 (1줄)**: FDS는 거래와 접속 이력에서 이상 징후를 찾아 위험도에 따라 추가 확인이나 거래 보류를 수행하는 시스템이다.
- **2. 구성도 (네모 3개)**: `[거래·단말 정보] → [규칙·모델 기반 위험 평가] → [추가 확인·보류·사후 검토]`
- **3. 키워드 (3개)**: `전자금융거래법 제21조` · `전자금융감독규정·FDS 운영 가이드라인` · `위험 점수(Risk Score)`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/fds-fraud-detection-system" >}})

</details>

<details id="06_InfoSecurity_fido-passwordless">
<summary><strong>56. [C] FIDO2와 패스키 기반 인증</strong></summary>

- **1. 정의 (1줄)**: FIDO2는 서비스별 공개키 자격 증명으로 사용자를 인증한다. 생체정보나 PIN은 인증기에서 사용자를 확인하는 수단이다.
- **2. 구성도 (네모 3개)**: `[서비스별 키 등록] → [인증기의 요청 서명] → [서버의 공개키 검증]`
- **3. 키워드 (3개)**: `WebAuthn` · `CTAP` · `기기 내 사용자 확인`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/fido-passwordless" >}})

</details>

<details id="06_InfoSecurity_transport-layer-security-ssl-ipsec-vpn__2">
<summary><strong>57. [C] IPSec · VPN 아키텍처</strong></summary>

- **1. 정의 (1줄)**: IPsec은 IP 계층에서 통신을 보호하는 프로토콜 모음으로, 터널 모드 등을 통해 네트워크 간 VPN을 구성할 수 있다.
- **2. 구성도 (네모 3개)**: `[IKEv2 SA(SPI) 협상]  →  [AH/ESP 전송·터널모드]  →  [L3 IP패킷·VPN 터널]`
- **3. 키워드 (3개)**: `IKEv2` · `AH/ESP` · `SA(SPI)`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/transport-layer-security-ssl-ipsec-vpn" >}})

</details>

<details id="06_InfoSecurity_oauth-saml__1">
<summary><strong>58. [C] OAuth 2.0 인가 프레임워크</strong></summary>

- **1. 정의 (1줄)**: OAuth 2.0은 클라이언트가 액세스 토큰으로 허용된 범위의 보호 자원에 접근하게 하는 인가 프레임워크다.
- **2. 구성도 (네모 3개)**: `[인가 코드·PKCE] → [액세스 토큰 발급] → [자원 서버에서 대상·권한 확인]`
- **3. 키워드 (3개)**: `인가(Authorization)` · `Authorization Code+PKCE` · `Access/Refresh Token`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/oauth-saml" >}})

</details>

<details id="06_InfoSecurity_oauth-saml__2">
<summary><strong>59. [C] OIDC (OpenID Connect)</strong></summary>

- **1. 정의 (1줄)**: OIDC는 OAuth 2.0에 인증 계층을 더해 클라이언트가 ID 토큰을 검증하고 사용자의 신원을 확인하게 한다.
- **2. 구성도 (네모 3개)**: `[사용자 인증] → [ID 토큰 발급] → [클라이언트의 발급자·대상·서명 검증]`
- **3. 키워드 (3개)**: `신원 인증(Authentication)` · `OAuth 2.0 확장` · `ID Token(JWT)`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/oauth-saml" >}})

</details>

<details id="06_InfoSecurity_pki-digital-signature">
<summary><strong>60. [C] PKI 및 전자서명 메커니즘</strong></summary>

- **1. 정의 (1줄)**: PKI는 인증서로 신원과 공개키를 연결한다. 전자서명은 대응하는 공개키로 서명자와 메시지 무결성을 검증할 수 있게 한다.
- **2. 구성도 (네모 3개)**: `[원문·개인키]  →  [Hash·전자서명·인증서]  →  [공개키 검증·부인방지]`
- **3. 키워드 (3개)**: `CA / RA` · `X.509 인증서` · `CRL vs OCSP`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/pki-digital-signature" >}})

</details>

<details id="06_InfoSecurity_tpm-hardware-root-of-trust">
<summary><strong>61. [C] TPM (Trusted Platform Module)</strong></summary>

- **1. 정의 (1줄)**: TPM은 키를 보호하고 플랫폼 상태 측정값을 관리해 부팅 과정과 장치의 신뢰 상태를 확인하도록 지원하는 보안 모듈이다.
- **2. 구성도 (네모 3개)**: `[전원 ON]  →  [OS 로더 검증]  →  [PCR 일치 시 디스크 키 해제]`
- **3. 키워드 (3개)**: `TPM 2.0` · `Root of Trust` · `EK/SRK`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/tpm-hardware-root-of-trust" >}})

</details>

<details id="06_InfoSecurity_nis-security-review">
<summary><strong>62. [C] 국가정보원 보안성 검토 제도</strong></summary>

- **1. 정의 (1줄)**: 공공 정보화사업의 보안성 검토는 적용 대상과 검토 기관을 확인하고 구축 전에 보안대책의 적정성을 점검하는 절차다.
- **2. 구성도 (네모 3개)**: `[사업계획·보안대책 수립]  →  [국정원·상급기관 검토]  →  [구축 후 이행확인]`
- **3. 키워드 (3개)**: `보안성 검토` · `국가정보보안 기본지침` · `사전 보안대책`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/nis-security-review" >}})

</details>

<details id="06_InfoSecurity_symmetric-asymmetric-key">
<summary><strong>63. [C] 대칭키 및 비대칭키 암호화 알고리즘</strong></summary>

- **1. 정의 (1줄)**: 대칭키 방식은 공유 비밀키를 사용하고, 비대칭키 방식은 공개키와 개인키의 쌍을 사용한다.
- **2. 구성도 (네모 3개)**: `[송신측]  →  [임시 세션키]  →  [수신측]`
- **3. 키워드 (3개)**: `블록/스트림 암호` · `AES` · `RSA`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/symmetric-asymmetric-key" >}})

</details>

<details id="06_InfoSecurity_chinese-wall-brewer-nash-model">
<summary><strong>64. [C] 만리장성 모델 (Chinese Wall / Brewer-Nash Model)</strong></summary>

- **1. 정의 (1줄)**: 만리장성 모델은 사용자의 과거 접근 이력을 바탕으로 이해충돌 관계에 있는 다른 조직의 정보 접근을 제한한다.
- **2. 구성도 (네모 3개)**: `[COI 클래스]  →  [A은행 접근 허용]  →  [경쟁 B은행 접근 즉시 차단]`
- **3. 키워드 (3개)**: `만리장성 모델(Chinese Wall)` · `Brewer-Nash` · `이해상충 클래스(COI)`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/chinese-wall-brewer-nash-model" >}})

</details>

<details id="06_InfoSecurity_continuous-authentication">
<summary><strong>65. [C] 무자각 지속인증</strong></summary>

- **1. 정의 (1줄)**: 무자각 지속인증은 로그인 이후에도 행동과 환경 신호로 신뢰 수준을 재평가해 필요할 때 추가 인증을 요구한다.
- **2. 구성도 (네모 3개)**: `[데이터수집]  →  [실시간 분석]  →  [대응]`
- **3. 키워드 (3개)**: `Trust Score` · `행동생체인식` · `UEBA`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/continuous-authentication" >}})

</details>

<details id="06_InfoSecurity_non-human-identity">
<summary><strong>66. [C] 비인간 신원(NHI, Non-Human Identities) 보안 취약점</strong></summary>

- **1. 정의 (1줄)**: 사람이 아닌 애플리케이션·서비스계정·API키·봇·AI 에이전트가 시스템 접근에 사용하는 디지털 신원이다.
- **2. 구성도 (네모 3개)**: `[NHI 생명주기와 취약점 발생 지점]  →  [사용]  →  [폐기]`
- **3. 키워드 (3개)**: `Shadow NHI` · `Over-privilege` · `Secret Hardcoding`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/non-human-identity" >}})

</details>

<details id="06_InfoSecurity_sandbox-and-whitebox">
<summary><strong>67. [C] 샌드박스(Sandbox)와 화이트박스(Whitebox)</strong></summary>

- **1. 정의 (1줄)**: 샌드박스는 격리 환경에서 실행 행위를 관찰하고, 화이트박스 분석은 코드와 내부 구조를 조사해 위험을 찾는다.
- **2. 구성도 (네모 3개)**: `[샌드박스]  ↔  [화이트박스]  →  [비교축: 목적/전제]`
- **3. 키워드 (3개)**: `격리 실행(Isolation)` · `동적 악성코드 분석` · `Anti-Sandbox`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/sandbox-and-whitebox" >}})

</details>

<details id="06_InfoSecurity_anti-drone-system">
<summary><strong>68. [C] 안티드론 시스템 프레임워크 (TTAK.KO-10.1460)</strong></summary>

- **1. 정의 (1줄)**: 안티드론 시스템은 비행체를 탐지·추적·식별하고 위험도와 권한에 따라 대응을 조정하는 통합 방호 체계다.
- **2. 구성도 (네모 3개)**: `[불법·위협 드론]  →  [탐지·추적·식별·C2]  →  [재밍·포획·무력화]`
- **3. 키워드 (3개)**: `UAV` · `TTA표준` · `레이다/RF/열화상`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/anti-drone-system" >}})

</details>

<details id="06_InfoSecurity_zero-knowledge-proof-zkp">
<summary><strong>69. [C] 영지식 증명 (ZKP, Zero-Knowledge Proof)</strong></summary>

- **1. 정의 (1줄)**: 영지식 증명은 증명자가 명제의 참 여부 이외에 비밀에 관한 추가 정보를 드러내지 않고 검증자를 납득시키는 증명 방식이다.
- **2. 구성도 (네모 3개)**: `[증명자·비밀 Witness]  →  [상호작용·Commit/Challenge]  →  [완전성·건전성·영지식성]`
- **3. 키워드 (3개)**: `영지식 증명(ZKP)` · `완전성·건전성·영지식성` · `zk-SNARK`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/zero-knowledge-proof-zkp" >}})

</details>

<details id="06_InfoSecurity_covert-social-engineering-attacks__1">
<summary><strong>70. [C] 워터링홀 & 스피어피싱 (표적형 사회공학 공격)</strong></summary>

- **1. 정의 (1줄)**: 워터링홀은 표적 집단이 방문하는 사이트를 이용하고, 스피어피싱은 특정 수신자에게 맞춘 메시지로 신뢰를 악용한다.
- **2. 구성도 (네모 3개)**: `[워터링홀: 사이트감염]  ↔  [스피어피싱: 표적메일]  →  [비교축: 유포·접근·APT]`
- **3. 키워드 (3개)**: `사회공학` · `Drive-by Download` · `표적형 침투`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/covert-social-engineering-attacks" >}})

</details>

<details id="06_InfoSecurity_digital-envelope-dual-signature__2">
<summary><strong>71. [C] 이중서명 (Dual Signature, SET)</strong></summary>

- **1. 정의 (1줄)**: 전자결제 프로토콜 SET에서 주문정보(OI)와 결제정보(PI)를 연결해 고객이 단일 서명을 생성하는 기법이다.
- **2. 구성도 (네모 3개)**: `[OI·PI 해시 결합(POMD)]  →  [고객 개인키 단일서명]  →  [상점/은행 정보분리검증]`
- **3. 키워드 (3개)**: `SET` · `OI/PI 해시` · `POMD`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/digital-envelope-dual-signature" >}})

</details>

<details id="06_InfoSecurity_credential-stuffing-qshing">
<summary><strong>72. [C] 크리덴셜 스터핑(Credential Stuffing)과 큐싱(Qshing)</strong></summary>

- **1. 정의 (1줄)**: 크리덴셜 스터핑은 유출된 계정 정보의 재사용을, 큐싱은 QR 코드로 위장한 피싱을 이용하는 위협이다.
- **2. 구성도 (네모 3개)**: `[계정 재사용 위험] ↔ [QR 링크 위장] → [다중 인증·이동 주소 확인]`
- **3. 키워드 (3개)**: `비밀번호 재사용` · `QR 피싱` · `다중 인증`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/credential-stuffing-qshing" >}})

</details>

<details id="06_InfoSecurity_hash-collision-resolution__2">
<summary><strong>73. [C] 해시 충돌 · 오버플로우 해결 기법</strong></summary>

- **1. 정의 (1줄)**: 서로 다른 키가 동일 버킷 주소로 매핑되는 충돌(Collision)과 슬롯 포화(오버플로우)를 해결하는 기법이다.
- **2. 구성도 (네모 3개)**: `[Chaining: 연결리스트]  ↔  [Open Addressing: 조사]  →  [비교축: 메모리·클러스터링]`
- **3. 키워드 (3개)**: `Chaining` · `Open Addressing` · `선형조사`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/hash-collision-resolution" >}})

</details>

<details id="06_InfoSecurity_hash-collision-resolution__1">
<summary><strong>74. [C] 해시함수 종류 (자료구조 관점)</strong></summary>

- **1. 정의 (1줄)**: 탐색키를 고정 크기의 해시테이블 버킷 인덱스로 매핑해 평균 O(1) 조회를 가능하게 하는 함수이다.
- **2. 구성도 (네모 3개)**: `[탐색키 입력]  →  [제산·제곱중간·폴딩법]  →  [버킷인덱스 O(1)조회]`
- **3. 키워드 (3개)**: `해시테이블` · `버킷/슬롯` · `로드팩터(Load Factor)`
- **관련 교재**: {{< book-chapter "06_InfoSecurity" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/hash-collision-resolution" >}})

</details>
