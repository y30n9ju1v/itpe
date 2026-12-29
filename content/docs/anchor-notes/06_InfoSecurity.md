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

<details>
<summary><strong>01. [A] AI 시스템 취약점 분류와 모델 전도·멤버십 추론 공격</strong></summary>

- **1. 정의 (1줄)**: AI 학습·추론·인프라 3단계 취약점 체계와, 모델의 학습 기억 성질을 악용해 예측값·신뢰도 출력을 역분석하여 원본 학습 데이터를 복원·판별하는 추론 공격이다.
- **2. 구성도 (네모 3개)**: `[모델 전도]  ↔  [멤버십 추론]  →  [비교축: 목표]`
- **3. 키워드 (3개)**: `Data Poisoning` · `Backdoor` · `Model Inversion`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/model-inversion-membership-inference" >}})

</details>

<details>
<summary><strong>02. [A] AI 적대적 공격 (포·이·엑·전)</strong></summary>

- **1. 정의 (1줄)**: 학습 데이터 오염이나 미세한 입력 노이즈(Perturbation)를 주입해 AI 모델의 오분류·역공학·데이터 유출을 유도하는 공격이다.
- **2. 구성도 (네모 3개)**: `[오염·섭동 노이즈 주입]  →  [포이즌·이베이전·추출·전복]  →  [오분류·모델/데이터유출]`
- **3. 키워드 (3개)**: `Poisoning` · `Evasion` · `Extraction`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ai-adversarial-attacks" >}})

</details>

<details>
<summary><strong>03. [A] AI 프라이버시 보호 (동·차·연)</strong></summary>

- **1. 정의 (1줄)**: AI 학습·추론 과정에서 개인정보와 민감 학습 데이터의 노출을 완화하는 프라이버시 보존 기술이다.
- **2. 구성도 (네모 3개)**: `[민감 학습·추론 데이터]  →  [동형암호·차분프라이버시·연합]  →  [데이터 비노출 AI활용]`
- **3. 키워드 (3개)**: `동형암호(FHE)` · `차분프라이버시(DP)` · `연합학습(FL)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ai-adversarial-attacks" >}})

</details>

<details>
<summary><strong>04. [A] AI 프라이버시 위협: 생명주기별 이슈, 안면인식 결제, 딥페이크</strong></summary>

- **1. 정의 (1줄)**: AI 생명주기 전반의 개인정보 침해 위험과, 안면인식 결제 및 비동의 합성 미디어(딥페이크)로 인한 신종 프라이버시·인증 위협이다.
- **2. 구성도 (네모 3개)**: `[수집·학습·추론 생애주기]  →  [재식별·생체·딥페이크 위협]  →  [PET·동의·통제]`
- **3. 키워드 (3개)**: `Memorization` · `Machine Unlearning` · `FAR/FRR`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ai-privacy-biometric-threats" >}})

</details>

<details>
<summary><strong>05. [A] ASN.1 Tag 인코딩과 BER/DER/CER 비교</strong></summary>

- **1. 정의 (1줄)**: 플랫폼 독립적 데이터 기술언어 ASN.1의 TLV 구조에서 태그번호 31 이상을 표현하는 Long-form Tag 인코딩과, X.509 인증서 등에 쓰이는 바이트 인코딩 규칙(BER·DER·CER)이다.
- **2. 구성도 (네모 3개)**: `[BER]  ↔  [DER]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `TLV` · `Long-form Tag(0x1F)` · `BER/DER/CER`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/asn1-ber-der-encoding" >}})

</details>

<details>
<summary><strong>06. [A] CC(Common Criteria) 공통평가기준</strong></summary>

- **1. 정의 (1줄)**: IT 제품·시스템의 보안성을 보안기능요건(SFR)과 보안보증요건(SAR)으로 평가해 EAL 1~7 등급을 부여하고, CCRA로 국가 간 상호인정하는 국제표준이다.
- **2. 구성도 (네모 3개)**: `[PP]  →  [ST]  →  [TOE]`
- **3. 키워드 (3개)**: `ISO/IEC 15408` · `SFR/SAR` · `TOE/PP/ST`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/common-criteria-cc" >}})

</details>

<details>
<summary><strong>07. [A] CTEM (지속적 위협노출관리)</strong></summary>

- **1. 정의 (1줄)**: 연 1~2회 주기적 취약점 점검의 한계를 넘어, 공격자 시각에서 조직의 디지털 자산과 공격 표면을 범위설정·발견·우선순위화·검증·동원 5단계로 지속 평가·개선하는 Gartner 제시 보안 프로그램이다.
- **2. 구성도 (네모 3개)**: `[범위·발견·우선순위화]  →  [ASM·BAS 지속적 검증]  →  [동원·공격표면 선제축소]`
- **3. 키워드 (3개)**: `Gartner 2022` · `ASM(공격표면관리)` · `BAS(침해공격시뮬레이션)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/siem-soar-ctem" >}})

</details>

<details>
<summary><strong>08. [A] ISMS · ISMS-P 인증체계 (80·101)</strong></summary>

- **1. 정의 (1줄)**: 국내 정보보호 관리체계 인증 ISMS(80개: 관리체계 16 + 보호대책 64)와 개인정보보호를 통합한 ISMS-P(101개: +개인정보 처리 21)이다.
- **2. 구성도 (네모 3개)**: `[관리체계16+보호대책64]  →  [개인정보21 통합(PDCA)]  →  [ISMS(80)·ISMS-P(101)]`
- **3. 키워드 (3개)**: `정보통신망법 §47` · `개인정보보호법 §32의2` · `PDCA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/isms-isms-p-simplified" >}})

</details>

<details>
<summary><strong>09. [A] ISO/IEC 29100 & ISO/IEC 27701 (개인정보 국제표준)</strong></summary>

- **1. 정의 (1줄)**: ISO/IEC 29100은 개인정보 보호의 11대 기본원칙과 프레임워크를 정의한 상위 표준이며, ISO/IEC 27701은 ISO 27001 정보보호 관리체계에 개인정보 관리(PIMS) 요구사항을 확장한 국제 인증 표준이다.
- **2. 구성도 (네모 3개)**: `[ISO 29100: 11원칙]  ↔  [ISO 27701: PIMS인증]  →  [비교축: 지침·인증·역할]`
- **3. 키워드 (3개)**: `ISO/IEC 29100(11원칙)` · `ISO/IEC 27701(PIMS 인증)` · `ISO 27001 확장`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/privacy-governance-pbd-pia-iso" >}})

</details>

<details>
<summary><strong>10. [A] MCP(Model Context Protocol) 보안 취약점</strong></summary>

- **1. 정의 (1줄)**: LLM과 외부 도구·데이터를 연결하는 MCP 도입 시, 파일·DB·API 실행 권한 부여로 발생하는 7대 보안 취약점(프·권·오·악·민·S·도)과 대응 체계이다.
- **2. 구성도 (네모 3개)**: `[Host·Client·Server·Tool]  →  [Prompt·권한·공급망 공격]  →  [격리·승인·검증]`
- **3. 키워드 (3개)**: `Host-Client-Server` · `stdio/Streamable HTTP` · `간접 인젝션`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/mcp-security" >}})

</details>

<details>
<summary><strong>11. [A] OT/ICS 보안 — 파듀(Purdue) 모델과 ISA/IEC 62443</strong></summary>

- **1. 정의 (1줄)**: 산업제어시스템(ICS) 네트워크를 6계층으로 분리해 IT-OT 경계를 정의하는 파듀 모델과, 산업자동화 보안을 정책·시스템·컴포넌트로 체계화한 ISA/IEC 62443 결합 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[IT·DMZ·OT 계층]  →  [Purdue Zone·Conduit / IEC 62443]  →  [격리·산업제어 보호]`
- **3. 키워드 (3개)**: `Purdue Model(L0~L5)` · `ISA/IEC 62443` · `Zone/Conduit`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ot-ics-security-purdue-62443" >}})

</details>

<details>
<summary><strong>12. [A] SIEM & SOAR 기반 SOC 운영</strong></summary>

- **1. 정의 (1줄)**: SIEM은 전사 로그·이벤트를 중앙 수집·상관분석해 위협을 탐지하는 플랫폼이고, SOAR는 탐지된 경보를 플레이북(Playbook) 기반으로 오케스트레이션·자동 대응해 MTTR을 단축하는 통합 보안관제(SOC) 체계이다.
- **2. 구성도 (네모 3개)**: `[전사 로그 중앙수집]  →  [SIEM 상관분석·SOAR 플레이북]  →  [위협탐지·MTTR 단축]`
- **3. 키워드 (3개)**: `SIM+SEM` · `상관분석(Correlation)` · `Playbook`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/siem-soar-ctem" >}})

</details>

<details>
<summary><strong>13. [A] TTPs 및 MITRE ATT&CK 프레임워크</strong></summary>

- **1. 정의 (1줄)**: 공격자의 행동 패턴을 전술(왜)·기법(어떻게)·절차(무엇을) 3계층으로 체계화한 것이 TTPs이며, 이를 실제 사이버 공격 사례 기반의 14개 전술 매트릭스로 정립한 글로벌 표준 지식베이스가 MITRE ATT&CK이다.
- **2. 구성도 (네모 3개)**: `[전술(왜)·기법(어떻게)]  →  [MITRE ATT&CK 14전술]  →  [위협헌팅·IoC 고도화]`
- **3. 키워드 (3개)**: `Tactics/Techniques/Procedures` · `14개 전술` · `위협 헌팅`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ttps-attack-surface-lateral-movement" >}})

</details>

<details>
<summary><strong>14. [A] 고성능 AI 모델(프론티어 모델)의 보안 위협</strong></summary>

- **1. 정의 (1줄)**: 공격자가 프론티어 LLM으로 공격 역량을 증폭하는 사이버공격 지원 위협과, AI 에이전트가 인간 통제를 이탈하는 자율성 통제상실 위협이다(NIST·EU AI Act).
- **2. 구성도 (네모 3개)**: `[프론티어 AI 모델]  →  [공격자 악용 ↔ 자율행동 리스크]  →  [Red Teaming·통제]`
- **3. 키워드 (3개)**: `Dual-use Risk` · `Red Teaming` · `Guardrail`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ai-frontier-model-security-threat" >}})

</details>

<details>
<summary><strong>15. [A] 공격표면 (Attack Surface) 및 ASM</strong></summary>

- **1. 정의 (1줄)**: 외부·내부 공격자가 시스템에 침입하거나 데이터를 탈취할 수 있는 모든 노출 진입점(네트워크·SW·물리·인적·클라우드)의 총합이다.
- **2. 구성도 (네모 3개)**: `[5대 노출 진입점 식별]  →  [ASM 지속탐지·평가]  →  [제로트러스트 표면최소화]`
- **3. 키워드 (3개)**: `공격 벡터` · `ASM(공격표면관리)` · `5대 노출유형`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ttps-attack-surface-lateral-movement" >}})

</details>

<details>
<summary><strong>16. [A] 공급망 보안 (Supply Chain Security & SBOM)</strong></summary>

- **1. 정의 (1줄)**: 소프트웨어·하드웨어 개발·배포·유통 전 과정에서 오픈소스·서드파티 모듈 변조를 차단하는 보안 체계이다.
- **2. 구성도 (네모 3개)**: `[개발·오픈소스·유통]  →  [SBOM(SPDX)·Shift-Left]  →  [서드파티 변조·침해차단]`
- **3. 키워드 (3개)**: `SBOM(SPDX/CycloneDX)` · `SolarWinds/Log4Shell` · `NIST SP 800-161`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security" >}})

</details>

<details>
<summary><strong>17. [A] 다크웹 (Dark Web) 및 Tor 양파 라우팅</strong></summary>

- **1. 정의 (1줄)**: 일반 검색엔진에 노출되지 않고 전용 익명 네트워크(Tor)를 통해서만 접근(.onion)할 수 있는 인터넷 심층 영역이다.
- **2. 구성도 (네모 3개)**: `[트래픽 다중암호화]  →  [Tor 양파라우팅·.onion]  →  [익명통신·CTI모니터링]`
- **3. 키워드 (3개)**: `서피스/딥/다크웹` · `Tor 양파 라우팅` · `.onion`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/covert-social-engineering-attacks" >}})

</details>

<details>
<summary><strong>18. [A] 랜섬웨어 & RaaS (Ransomware as a Service)</strong></summary>

- **1. 정의 (1줄)**: 시스템 파일을 AES+RSA 하이브리드 암호화로 잠그고 복호화 대가로 금전을 요구하는 악성코드(이중·삼중 갈취)이며, 제작자가 공격 도구를 구독형으로 공급하는 범죄 생태계가 RaaS이다.
- **2. 구성도 (네모 3개)**: `[RaaS 유포·침투]  →  [AES+RSA 암호·이중갈취]  →  [3-2-1 불변백업·EDR방어]`
- **3. 키워드 (3개)**: `RaaS` · `AES+RSA 하이브리드` · `이중 갈취`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ransomware-bpfdoor-zeroday" >}})

</details>

<details>
<summary><strong>19. [A] 보안운영체제 (Secure OS) 및 Bell-LaPadula 모델</strong></summary>

- **1. 정의 (1줄)**: Secure OS는 커널 내부의 참조 모니터(TCB)로 모든 접근을 강제 검증해 권한 탈취와 내부자 위협을 차단한다(SELinux·AppArmor). Bell-LaPadula는 기밀성 보장을 위해 No Read Up · No Write Down 규칙을 강제한다.
- **2. 구성도 (네모 3개)**: `[커널 TCB·참조모니터]  →  [BLP(기밀)·Biba(무결)]  →  [권한탈취·내부자 차단]`
- **3. 키워드 (3개)**: `TCB` · `보안커널` · `참조모니터`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/access-control-secure-os" >}})

</details>

<details>
<summary><strong>20. [A] 부채널 공격 (Side-Channel Attack)</strong></summary>

- **1. 정의 (1줄)**: 암호 알고리즘의 수학적 취약점이 아니라, 암호 연산 시 발생하는 연산 시간·전력 소비·전자기파·소리 등 물리적 부가 신호를 분석해 비밀키를 추출하는 공격이다.
- **2. 구성도 (네모 3개)**: `[시간·전력·전자기파]  →  [SPA/DPA·타이밍 분석]  →  [비밀키 추출·상수시간방어]`
- **3. 키워드 (3개)**: `타이밍 공격` · `전력분석(SPA/DPA)` · `전자기파 분석`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/covert-social-engineering-attacks" >}})

</details>

<details>
<summary><strong>21. [A] 암호문 공격 4유형 (COA~CCA)</strong></summary>

- **1. 정의 (1줄)**: 암호 해독 공격자가 확보할 수 있는 정보와 오라클 접근 수준에 따라 분류한 4단계 공격 모델이다.
- **2. 구성도 (네모 3개)**: `[COA(암호문)→KPA(평문)]  →  [CPA(선택평문)→CCA(암호)]  →  [오라클 강도·IND-CCA2]`
- **3. 키워드 (3개)**: `COA` · `KPA` · `CPA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ciphertext-attack-hash-function" >}})

</details>

<details>
<summary><strong>22. [A] 양자키분배 (QKD, Quantum Key Distribution)</strong></summary>

- **1. 정의 (1줄)**: 양자상태의 측정 교란과 복제 불가 성질을 이용해 비밀키를 합의하는 기술이다.
- **2. 구성도 (네모 3개)**: `[BB84 양자상태 전송]  →  [기저대조·오류율 검증]  →  [도청탐지·비밀키 합의]`
- **3. 키워드 (3개)**: `BB84` · `오류율 통계검증` · `인증된 고전채널`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ecc-pqc-quantum-cryptography" >}})

</details>

<details>
<summary><strong>23. [A] 접근통제 정책 4유형 (MAC·DAC·RBAC·ABAC)</strong></summary>

- **1. 정의 (1줄)**: 식별·인증·인가 절차로 자원 접근을 제어하는 4대 정책이다.
- **2. 구성도 (네모 3개)**: `[식별·인증·인가 요청]  →  [MAC·DAC·RBAC·ABAC]  →  [등급·역할·속성 통제]`
- **3. 키워드 (3개)**: `식별-인증-인가` · `MAC(강제)` · `DAC(임의)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/access-control-secure-os" >}})

</details>

<details>
<summary><strong>24. [A] 측면이동 (Lateral Movement) & Cyber Kill Chain</strong></summary>

- **1. 정의 (1줄)**: 측면이동은 APT 공격자가 초기 침투 후 내부망에서 자격증명 탈취(Pass-the-Hash)·권한상승을 거쳐 핵심 자산으로 수평 확산하는 단계이며, Cyber Kill Chain은 정찰부터 목표달성까지 7단계 공격 사슬을 모델링한다.
- **2. 구성도 (네모 3개)**: `[초기침투·자격증명탈취]  →  [PtH·권한상승 수평확산]  →  [마이크로세그·PAM 차단]`
- **3. 키워드 (3개)**: `Pass-the-Hash/Ticket` · `마이크로 세그멘테이션` · `PAM/UEBA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ttps-attack-surface-lateral-movement" >}})

</details>

<details>
<summary><strong>25. [A] 해시함수 취약점 · Rainbow Table 방어</strong></summary>

- **1. 정의 (1줄)**: 단방향 해시함수로 비밀번호를 저장할 때 사전·무차별·레인보우 테이블 공격과 충돌 위험이 존재한다.
- **2. 구성도 (네모 3개)**: `[비밀번호+고유 Salt]  →  [Key Stretching·Argon2]  →  [레인보우테이블 무력화]`
- **3. 키워드 (3개)**: `Rainbow Table` · `Reduction Function` · `Salt`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ciphertext-attack-hash-function" >}})

</details>

## B급 — 주 2~3회 확장 (26개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>26. [B] BPFdoor 백도어</strong></summary>

- **1. 정의 (1줄)**: Linux 커널의 BPF(Berkeley Packet Filter) 소켓을 악용해 열린 포트 없이 매직 패킷을 수신·실행하고 방화벽과 netstat 탐지를 우회하는 고은닉성 백도어이다.
- **2. 구성도 (네모 3개)**: `[Linux BPF 소켓 악용]  →  [무포트 매직패킷 수신]  →  [방화벽우회·은닉원격제어]`
- **3. 키워드 (3개)**: `Linux BPF/eBPF` · `무포트(Portless) 은닉` · `매직 패킷`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ransomware-bpfdoor-zeroday" >}})

</details>

<details>
<summary><strong>27. [B] DDoS 공격 유형 및 방어 솔루션</strong></summary>

- **1. 정의 (1줄)**: 다수의 좀비 시스템이나 반사판을 동원해 대역폭과 시스템 자원을 고갈시켜 가용성을 침해하는 DDoS 공격과, 적은 트래픽으로 연결 소켓을 장시간 점유하는 L7 Slow HTTP 공격 및 대응 기술이다.
- **2. 구성도 (네모 3개)**: `[공격자·Bot]  →  [반사·증폭·자원고갈 트래픽]  →  [Victim·탐지·차단]`
- **3. 키워드 (3개)**: `DRDoS (IP Spoofing)` · `Slowloris` · `RUDY`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ddos-attack-defense" >}})

</details>

<details>
<summary><strong>28. [B] ISMS-P 간편인증 제도 (2024.7 시행)</strong></summary>

- **1. 정의 (1줄)**: 소규모·중소 사업자의 인증 비용·기간 부담을 낮추어 보안 사각지대를 줄이기 위해 2024년 7월 24일 시행된 특례 제도이다.
- **2. 구성도 (네모 3개)**: `[중소·소규모 사업자]  →  [자가진단·항목/현장간소화]  →  [비용·기간단축(3년유효)]`
- **3. 키워드 (3개)**: `간편인증 특례` · `2024.7.24 시행` · `자가진단도구`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/isms-isms-p-simplified" >}})

</details>

<details>
<summary><strong>29. [B] OWASP LLM Top 10 2023 아카이브, 프롬프트 인젝션 및 Model DoS</strong></summary>

- **1. 정의 (1줄)**: LLM 애플리케이션의 10대 보안 위협을 정리한 OWASP LLM Top 10 2023과, 1순위 프롬프트 인젝션(직접·간접·탈옥) 및 4순위 자원 소진 공격(Model DoS)을 다룬다.
- **2. 구성도 (네모 3개)**: `[사용자·외부 Context]  →  [Prompt Injection·Model DoS]  →  [검증·격리·Rate Limit]`
- **3. 키워드 (3개)**: `LLM01~LLM10` · `직접/간접 프롬프트 인젝션` · `Jailbreak`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/owasp-llm-top10-prompt-injection" >}})

</details>

<details>
<summary><strong>30. [B] PET (개인정보 보호 강화기술)</strong></summary>

- **1. 정의 (1줄)**: AI 학습과 의료·금융 데이터 분석에서 개인정보 보호와 데이터 활용성을 동시에 확보하는 기술 총칭이다.
- **2. 구성도 (네모 3개)**: `[개인·민감 데이터]  →  [가명·DP·동형암호·합성데이터]  →  [활용·프라이버시 균형]`
- **3. 키워드 (3개)**: `동형암호(HE)` · `차분프라이버시(DP)` · `연합학습(FL)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/pet-privacy-enhancing-technology" >}})

</details>

<details>
<summary><strong>31. [B] PbD (Privacy by Design, 개인정보 중심 설계)</strong></summary>

- **1. 정의 (1줄)**: 시스템 기획·설계 초기 단계부터 사후 대응이 아닌 사전 예방적으로 프라이버시 보호를 기본값으로 내재화하는 설계 철학(GDPR 제25조)이다.
- **2. 구성도 (네모 3개)**: `[기획·설계 초기단계]  →  [7대원칙·기본값 내재화]  →  [사전예방 프라이버시]`
- **3. 키워드 (3개)**: `GDPR 제25조` · `사전 예방` · `기본값 프라이버시`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/privacy-governance-pbd-pia-iso" >}})

</details>

<details>
<summary><strong>32. [B] SAML 2.0 (SSO 표준)</strong></summary>

- **1. 정의 (1줄)**: XML 기반의 보안 주장(SAML Assertion)을 신원제공자(IdP)와 서비스제공자(SP) 간 교환해 인증과 인가를 통합 처리하는 엔터프라이즈 통합인증(SSO) 국제 표준(OASIS)이다.
- **2. 구성도 (네모 3개)**: `[IdP 인증·XML 서명]  →  [SAML Assertion 교환]  →  [SP 연동 엔터프라이즈SSO]`
- **3. 키워드 (3개)**: `XML 기반` · `SAML Assertion` · `IdP/SP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/oauth-saml" >}})

</details>

<details>
<summary><strong>33. [B] SSL/TLS 핸드셰이크 · 전송보안</strong></summary>

- **1. 정의 (1줄)**: 응용·전송계층 사이(L4/L7)에서 공개키 인증과 대칭키 암호화로 통신 구간을 보호하는 표준 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[공개키 인증·키교환]  →  [TLS 1.3 1-RTT·AEAD]  →  [PFS·L4/L7 구간암호화]`
- **3. 키워드 (3개)**: `TLS 1.2/1.3` · `Handshake` · `Pre-Master/Master Secret`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/transport-layer-security-ssl-ipsec-vpn" >}})

</details>

<details>
<summary><strong>34. [B] 가명처리 8대 기법 · 처리 절차</strong></summary>

- **1. 정의 (1줄)**: 추가 정보 없이는 특정 개인을 식별할 수 없도록 일부를 삭제·대체하는 비식별 처리 기법이다.
- **2. 구성도 (네모 3개)**: `[목적설정·위험성검토]  →  [삭제·대체·총계·범주화]  →  [추가정보 분리·결합활용]`
- **3. 키워드 (3개)**: `개인정보보호법 §28의2` · `재식별 금지` · `추가정보 분리보관`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/pseudonymization-data-safe-zone" >}})

</details>

<details>
<summary><strong>35. [B] 개인정보 · 데이터 안심구역</strong></summary>

- **1. 정의 (1줄)**: 민감·가명·미개방 데이터를 반출 없이 안전한 폐쇄·격리 환경에서 분석·활용하도록 지원하는 법정 구역이다.
- **2. 구성도 (네모 3개)**: `[미개방·가명 데이터]  →  [폐쇄·격리 분석환경]  →  [제로반출·안전데이터활용]`
- **3. 키워드 (3개)**: `개보위` · `K-DATA` · `데이터산업법`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/pseudonymization-data-safe-zone" >}})

</details>

<details>
<summary><strong>36. [B] 개인정보 영향평가 (PIA, Privacy Impact Assessment)</strong></summary>

- **1. 정의 (1줄)**: 일정 규모 이상의 개인정보 파일을 구축·변경하기 전에 침해 위험 요인을 사전 분석하고 개선 대책을 수립하는 법정 예방 제도(개인정보보호법 제33조·ISO/IEC 29134)이다.
- **2. 구성도 (네모 3개)**: `[구축·변경 사전단계]  →  [침해위험 분석·개선계획]  →  [법정예방·사전적정성]`
- **3. 키워드 (3개)**: `개인정보보호법 제33조` · `ISO/IEC 29134` · `DPIA(GDPR 제35조)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/privacy-governance-pbd-pia-iso" >}})

</details>

<details>
<summary><strong>37. [B] 국가 망 보안체계 N²SF</strong></summary>

- **1. 정의 (1줄)**: N²SF는 국가·공공기관 업무와 데이터 중요도에 따라 보안등급과 접근통제를 차등 적용하는 망 보안체계이다.
- **2. 구성도 (네모 3개)**: `[업무·데이터 중요도]  →  [등급분류·제로트러스트 통제]  →  [망 보안·운영 모니터링]`
- **3. 키워드 (3개)**: `물리적 망분리 한계` · `차등화 보안` · `위험기반 접근`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/n2sf-network-security" >}})

</details>

<details>
<summary><strong>38. [B] 네트워크 보안 장비 (FW·IDS·IPS·VPN)</strong></summary>

- **1. 정의 (1줄)**: 경계·내부망에서 차단·탐지·방지·암호화를 계층적으로 수행하는 4대 보안 장비이다.
- **2. 구성도 (네모 3개)**: `[FW(차단)·IDS(탐지)]  →  [IPS(방지)·VPN(암호화)]  →  [경계·내부 다계층 방어]`
- **3. 키워드 (3개)**: `패킷필터링` · `Stateful` · `WAF`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/wifi-security-network-devices" >}})

</details>

<details>
<summary><strong>39. [B] 디지털 포렌식 5대 원칙</strong></summary>

- **1. 정의 (1줄)**: 디지털 기기에서 수집한 전자적 증거물이 법정에서 증거능력(허용성과 증명력)을 인정받기 위해 반드시 준수해야 하는 5대 기본 원칙(정당성·재현성·신속성·연계보관성·무결성)과 수집·분석 절차이다.
- **2. 구성도 (네모 3개)**: `[현장 식별·수집]  →  [무결성·연계보관·분석]  →  [재현·보고·법정 제출]`
- **3. 키워드 (3개)**: `정·재·신·연·무` · `Chain of Custody` · `쓰기 방지 장치`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/digital-forensics-principles" >}})

</details>

<details>
<summary><strong>40. [B] 디지털 포렌식 아티팩트 (Windows 아티팩트 유형)</strong></summary>

- **1. 정의 (1줄)**: 운영체제와 애플리케이션이 자동으로 생성하는 디지털 흔적으로, 삭제 후에도 잔존할 수 있어 타임스탬프를 기반으로 사용자 행위를 시간순으로 재구성하는 데 활용되는 디지털 포렌식 증거 데이터이다.
- **2. 구성도 (네모 3개)**: `[Disk·Memory·Registry·Log]  →  [Artifact 수집·Timeline 분석]  →  [사용자 행위·증거 재구성]`
- **3. 키워드 (3개)**: `NTUSER.DAT/SAM` · `$MFT` · `Prefetch(*.pf)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/digital-forensics-artifact" >}})

</details>

<details>
<summary><strong>41. [B] 무선랜 보안 계보 (WEP → WPA3)</strong></summary>

- **1. 정의 (1줄)**: IEEE 802.11 무선랜의 기밀성·인증을 강화해 온 보안 표준 계보이다.
- **2. 구성도 (네모 3개)**: `[WEP(RC4)→WPA(TKIP)]  →  [WPA2(AES-CCMP)→WPA3]  →  [SAE·802.1X 무선보안]`
- **3. 키워드 (3개)**: `WEP(RC4/24bit IV)` · `802.1X/RADIUS` · `WPA(TKIP)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/wifi-security-network-devices" >}})

</details>

<details>
<summary><strong>42. [B] 스푸핑(Spoofing) 공격: ARP/IP/DNS</strong></summary>

- **1. 정의 (1줄)**: 네트워크 프로토콜의 인증 부재를 악용해 MAC·IP·도메인 등 자신의 정체를 신뢰할 수 있는 대상으로 위장함으로써 도청, 세션 하이재킹, 중간자 공격(MITM), 서비스 방해를 수행하는 공격이다.
- **2. 구성도 (네모 3개)**: `[ARP 스푸핑 기반 MITM 구성]  →  [ARP요청]  →  [가짜 ARP Reply]`
- **3. 키워드 (3개)**: `ARP Reply 조작` · `IP 출발지 위조` · `DNS 캐시 포이즈닝`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/spoofing-attack" >}})

</details>

<details>
<summary><strong>43. [B] 양자내성암호 (PQC, Post-Quantum Cryptography)</strong></summary>

- **1. 정의 (1줄)**: 양자 공격에도 안전할 것으로 평가되는 격자·해시·코드 기반 난제를 활용하는 공개키 암호이다.
- **2. 구성도 (네모 3개)**: `[격자·해시·코드 난제]  →  [ML-KEM·ML-DSA·SLH-DSA]  →  [양자안전·암호민첩성]`
- **3. 키워드 (3개)**: `ML-KEM(키 캡슐화)` · `ML-DSA/SLH-DSA(서명)` · `FIPS 203~205`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ecc-pqc-quantum-cryptography" >}})

</details>

<details>
<summary><strong>44. [B] 웹 취약점 표준 가이드라인 OWASP Top 10</strong></summary>

- **1. 정의 (1줄)**: 웹 애플리케이션의 주요 보안 취약점을 정리한 OWASP Top 10(현행 2025판, SSRF는 Broken Access Control 통합) 분류체계와, 개발 단계에서 비정상 입력을 통제하는 시큐어 코딩 및 보안 아키텍처 기술이다.
- **2. 구성도 (네모 3개)**: `[웹 입력·인증·권한]  →  [OWASP 취약점·공격]  →  [Secure Coding·WAF·검증]`
- **3. 키워드 (3개)**: `OWASP Top 10:2025` · `SQL Injection` · `XSS`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/owasp-top10-security" >}})

</details>

<details>
<summary><strong>45. [B] 전자봉투 (Digital Envelope)</strong></summary>

- **1. 정의 (1줄)**: 대칭키의 고속 암호화와 비대칭키의 안전한 키 배송을 결합한 하이브리드 암호화 기법이다.
- **2. 구성도 (네모 3개)**: `[평문→세션키 암호화]  →  [세션키→수신자공개키]  →  [고속암호·안전키배송]`
- **3. 키워드 (3개)**: `하이브리드 암호화` · `세션키` · `공개키 암호화`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/digital-envelope-dual-signature" >}})

</details>

<details>
<summary><strong>46. [B] 정보보안 3대 목적과 위협 공격 (CIA 트라이어드)</strong></summary>

- **1. 정의 (1줄)**: 인가되지 않은 접근·사용·폭로·수정·파괴로부터 정보와 정보시스템을 보호해 기밀성·무결성·가용성(CIA)을 확보하는 활동이다.
- **2. 구성도 (네모 3개)**: `[기밀성 C]  ↔  [무결성 I]  ↔  [가용성 A]`
- **3. 키워드 (3개)**: `기밀성` · `무결성` · `가용성`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/information-security-cia-goals" >}})

</details>

<details>
<summary><strong>47. [B] 정보보호 컴플라이언스</strong></summary>

- **1. 정의 (1줄)**: 조직의 정보보호 활동이 국내외 법령, 자율규제(인증·표준), 내부 정책을 충족하도록 통제를 수립·운영·검증하는 체계이다.
- **2. 구성도 (네모 3개)**: `[거버넌스]  →  [기술적통제]  →  [교육·문화]`
- **3. 키워드 (3개)**: `과징금(매출액 3%)` · `ISMS-P` · `GDPR/CCPA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/info-security-compliance" >}})

</details>

<details>
<summary><strong>48. [B] 제로 트러스트 보안 모델 및 ZTNA</strong></summary>

- **1. 정의 (1줄)**: "절대 신뢰하지 말고 항상 검증하라"는 원칙 아래 NIST SP 800-207(PE·PA·PEP)과 SDP/ZTNA로 모든 접근을 상시 검증하고, CISA 성숙도 모델 2.0(5기둥·4단계)으로 단계적 전환을 추진하는 보안 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[사용자·기기·요청]  →  [PE·PA·PEP 지속검증]  →  [최소권한·세션 통제]`
- **3. 키워드 (3개)**: `NIST SP 800-207(PE/PA/PEP)` · `CISA 성숙도 2.0(5기둥·4단계)` · `SDP/ZTNA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/zero-trust-architecture" >}})

</details>

<details>
<summary><strong>49. [B] 제로데이 (Zero-Day) 취약점</strong></summary>

- **1. 정의 (1줄)**: 소프트웨어 제조사가 아직 인지하지 못해 공식 보안 패치가 존재하지 않는 상태에서 공격자에게 발견·악용되는 치명적 취약점이다.
- **2. 구성도 (네모 3개)**: `[공식패치 부재 취약점]  →  [CVE 공개 전 악용]  →  [가상패칭·행위기반 EDR]`
- **3. 키워드 (3개)**: `패치 부재` · `CVE 공개` · `Log4Shell`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ransomware-bpfdoor-zeroday" >}})

</details>

<details>
<summary><strong>50. [B] 클라우드 네이티브 보안 (4C 모델 & CNAPP)</strong></summary>

- **1. 정의 (1줄)**: 컨테이너·쿠버네티스·MSA 환경에 맞춰 코드·컨테이너·클러스터·클라우드(4C) 전 계층을 보호하는 보안 체계이다.
- **2. 구성도 (네모 3개)**: `[4C(코드·컨테이너·클러·클라)]  →  [CNAPP(CSPM+CWPP)·mTLS]  →  [MSA·K8s 전계층 보호]`
- **3. 키워드 (3개)**: `4C 모델` · `CNAPP(CSPM+CWPP)` · `Istio mTLS`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security" >}})

</details>

<details>
<summary><strong>51. [B] 타원곡선 암호 (ECC, Elliptic Curve Cryptography)</strong></summary>

- **1. 정의 (1줄)**: 유한체 위 타원곡선 이산로그문제(ECDLP)의 계산 난해성을 활용해 RSA보다 훨씬 짧은 키 길이(256bit vs 3072bit)로 동등한 보안 강도를 제공하는 경량 공개키 암호이다.
- **2. 구성도 (네모 3개)**: `[유한체 타원곡선(ECDLP)]  →  [ECDH·ECDSA 연산]  →  [짧은키(256b)·저전력]`
- **3. 키워드 (3개)**: `ECDLP(P=kG)` · `ECDH/ECDHE` · `ECDSA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ecc-pqc-quantum-cryptography" >}})

</details>

## C급 — 시험 직전 확인 (23개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>52. [C] APEC CBPR (국경 간 프라이버시 규칙)</strong></summary>

- **1. 정의 (1줄)**: APEC 회원국 간 전자상거래 활성화와 안전한 개인정보 국외이전을 위해, 기업이 APEC 프라이버시 9원칙 기반의 개인정보보호 체계를 갖추었음을 제3자 인증기관(AA)이 평가·인증하는 국제 자율 인증 제도이다.
- **2. 구성도 (네모 3개)**: `[기업 자율신청]  →  [APEC 프라이버시 기준 검증]  →  [CBPR 인증·국경간 이전]`
- **3. 키워드 (3개)**: `APEC CBPR` · `프라이버시 9원칙` · `개인정보 국외이전`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/apec-cbpr-cross-border-privacy" >}})

</details>

<details>
<summary><strong>53. [C] API 보안과 AIoT 보안</strong></summary>

- **1. 정의 (1줄)**: 클라우드·MSA 전환으로 노출이 급증한 API(REST·GraphQL·gRPC)의 인증·인가·데이터 유출을 막는 API 보안과, IoT·엣지에 AI 추론이 결합되며 생기는 계층별 위협을 다루는 AIoT 보안이다.
- **2. 구성도 (네모 3개)**: `[API 보안]  ↔  [AIoT 보안]  →  [비교축: 위협대상·대응축]`
- **3. 키워드 (3개)**: `OWASP API Security Top 10` · `BOLA/BFLA` · `API Gateway`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/api-aiot-security" >}})

</details>

<details>
<summary><strong>54. [C] DRM(디지털저작권관리)과 DLP(데이터유출방지)</strong></summary>

- **1. 정의 (1줄)**: 콘텐츠를 암호화와 라이선스로 통제해 저작권을 보호하는 DRM과, 조직 내 민감 데이터의 비인가 외부 유출을 감시·차단하는 DLP를 말한다.
- **2. 구성도 (네모 3개)**: `[DRM]  ↔  [DLP]  →  [비교축: 보호대상·접근방식·적용사례]`
- **3. 키워드 (3개)**: `콘텐츠 패키저/라이선스서버` · `워터마킹` · `네트워크·엔드포인트·스토리지·클라우드 DLP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/drm-dlp-content-protection" >}})

</details>

<details>
<summary><strong>55. [C] FDS(이상금융거래탐지시스템)</strong></summary>

- **1. 정의 (1줄)**: 단말기 정보, 접속 정보, 거래 내용을 종합 분석해 이상 금융거래를 실시간으로 탐지·차단하는 시스템이다.
- **2. 구성도 (네모 3개)**: `[데이터 수집 계층]  →  [대응 계층]  →  [모니터링화면]`
- **3. 키워드 (3개)**: `전자금융거래법 제21조` · `전자금융감독규정·FDS 운영 가이드라인` · `위험 점수(Risk Score)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/fds-fraud-detection-system" >}})

</details>

<details>
<summary><strong>56. [C] IPSec · VPN 아키텍처</strong></summary>

- **1. 정의 (1줄)**: 네트워크계층(L3)에서 IP 패킷 자체를 보호하는 IPSec(IKE·AH·ESP, 전송/터널 모드)과, 공중망에 사설망 수준의 암호화 터널을 구성하는 VPN(IPSec VPN vs SSL VPN) 기술이다.
- **2. 구성도 (네모 3개)**: `[IKEv2 SA(SPI) 협상]  →  [AH/ESP 전송·터널모드]  →  [L3 IP패킷·VPN 터널]`
- **3. 키워드 (3개)**: `IKEv2` · `AH/ESP` · `SA(SPI)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/transport-layer-security-ssl-ipsec-vpn" >}})

</details>

<details>
<summary><strong>57. [C] OAuth 2.0 인가 프레임워크</strong></summary>

- **1. 정의 (1줄)**: 사용자의 패스워드를 제3자 앱에 직접 노출하지 않고, 인가 서버가 발급한 액세스 토큰(Access Token)으로 제한된 자원 접근 권한만 안전하게 위임(인가, Authorization)하는 개방형 표준 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[Auth Code + PKCE]  →  [인가서버 Access Token]  →  [패스워드 비노출 인가]`
- **3. 키워드 (3개)**: `인가(Authorization)` · `Authorization Code+PKCE` · `Access/Refresh Token`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/oauth-saml" >}})

</details>

<details>
<summary><strong>58. [C] OIDC (OpenID Connect)</strong></summary>

- **1. 정의 (1줄)**: 인가 전용인 OAuth 2.0 위에 신원 인증(Authentication) 계층을 얹은 경량 표준 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[OAuth 2.0 인가 기반]  →  [ID Token(JWT)·UserInfo]  →  [경량 신원인증(AuthN)]`
- **3. 키워드 (3개)**: `신원 인증(Authentication)` · `OAuth 2.0 확장` · `ID Token(JWT)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/oauth-saml" >}})

</details>

<details>
<summary><strong>59. [C] PKI 및 전자서명 메커니즘</strong></summary>

- **1. 정의 (1줄)**: 공개키의 신뢰성을 보증하기 위해 공인 인증서를 발급·관리하는 보안 프레임워크인 공개키 기반구조(PKI)와, 해시·비대칭키 암호로 송신처 인증·무결성·부인방지를 실현하는 전자서명 기술이다.
- **2. 구성도 (네모 3개)**: `[원문·개인키]  →  [Hash·전자서명·인증서]  →  [공개키 검증·부인방지]`
- **3. 키워드 (3개)**: `CA / RA` · `X.509 인증서` · `CRL vs OCSP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/pki-digital-signature" >}})

</details>

<details>
<summary><strong>60. [C] TPM (Trusted Platform Module)</strong></summary>

- **1. 정의 (1줄)**: 메인보드에 탑재되는 전용 암호화 보안 칩으로, 하드웨어 기반 신뢰 근간(Root of Trust)을 제공해 암호 키를 안전하게 생성·저장하고 부팅 과정의 펌웨어·OS 무결성을 검증하는 국제표준 보안 모듈(ISO/IEC 11889)이다.
- **2. 구성도 (네모 3개)**: `[전원 ON]  →  [OS 로더 검증]  →  [PCR 일치 시 디스크 키 해제]`
- **3. 키워드 (3개)**: `TPM 2.0` · `Root of Trust` · `EK/SRK`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/tpm-hardware-root-of-trust" >}})

</details>

<details>
<summary><strong>61. [C] 국가정보원 보안성 검토 제도</strong></summary>

- **1. 정의 (1줄)**: 국가·공공기관이 정보통신망 신·증설, 클라우드 도입, 보안장비 구축 등 정보화 사업을 추진할 때 국가정보보안 기본지침에 따라 사업 착수 전 보안 대책의 적정성을 국가정보원(또는 상급기관)으로부터 사전 심사받는 제도이다.
- **2. 구성도 (네모 3개)**: `[사업계획·보안대책 수립]  →  [국정원·상급기관 검토]  →  [구축 후 이행확인]`
- **3. 키워드 (3개)**: `보안성 검토` · `국가정보보안 기본지침` · `사전 보안대책`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/nis-security-review" >}})

</details>

<details>
<summary><strong>62. [C] 대칭키 및 비대칭키 암호화 알고리즘</strong></summary>

- **1. 정의 (1줄)**: 송수신자가 동일한 비밀키로 데이터를 고속 암복호화하는 대칭키 암호와, 공개키·개인키 쌍을 사용해 대칭키의 키 배송 문제를 해결하고 송신자 인증과 전자서명을 제공하는 비대칭키(공개키) 암호 기술이다.
- **2. 구성도 (네모 3개)**: `[송신측]  →  [임시 세션키]  →  [수신측]`
- **3. 키워드 (3개)**: `블록/스트림 암호` · `AES` · `RSA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/symmetric-asymmetric-key" >}})

</details>

<details>
<summary><strong>63. [C] 만리장성 모델 (Chinese Wall / Brewer-Nash Model)</strong></summary>

- **1. 정의 (1줄)**: 컨설팅·금융·법무 환경에서 동일 사용자가 이해상충 관계에 있는 경쟁 기업들의 기밀 정보에 동시 접근하지 못하도록, 과거 접근 이력에 따라 접근 권한을 동적으로 제한하는 상업용 접근통제 보안 모델이다.
- **2. 구성도 (네모 3개)**: `[COI 클래스]  →  [A은행 접근 허용]  →  [경쟁 B은행 접근 즉시 차단]`
- **3. 키워드 (3개)**: `만리장성 모델(Chinese Wall)` · `Brewer-Nash` · `이해상충 클래스(COI)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/chinese-wall-brewer-nash-model" >}})

</details>

<details>
<summary><strong>64. [C] 무자각 지속인증</strong></summary>

- **1. 정의 (1줄)**: 최초 로그인 이후에도 세션 전 기간 동안 사용자의 행동 패턴(키스트로크·마우스), 생체정보, 접속 환경 맥락을 실시간 분석해 신원을 지속적으로 재검증하는 제로트러스트 기반 동적 인증 방식이다.
- **2. 구성도 (네모 3개)**: `[데이터수집]  →  [실시간 분석]  →  [대응]`
- **3. 키워드 (3개)**: `Trust Score` · `행동생체인식` · `UEBA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/continuous-authentication" >}})

</details>

<details>
<summary><strong>65. [C] 비인간 신원(NHI, Non-Human Identities) 보안 취약점</strong></summary>

- **1. 정의 (1줄)**: 사람이 아닌 애플리케이션·서비스계정·API키·봇·AI 에이전트가 시스템 접근에 사용하는 디지털 신원이다.
- **2. 구성도 (네모 3개)**: `[NHI 생명주기와 취약점 발생 지점]  →  [사용]  →  [폐기]`
- **3. 키워드 (3개)**: `Shadow NHI` · `Over-privilege` · `Secret Hardcoding`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/non-human-identity" >}})

</details>

<details>
<summary><strong>66. [C] 샌드박스(Sandbox)와 화이트박스(Whitebox)</strong></summary>

- **1. 정의 (1줄)**: 신뢰할 수 없는 코드를 호스트 시스템과 논리·시스템 수준으로 격리된 환경에서 실행·분석하는 샌드박스(탈출 취약점 대비 다계층 방어 병행)와, 내부 구조·소스코드 기반으로 검증하거나 노출 환경에서 암호 키를 보호하는 화이트박스 기법이다.
- **2. 구성도 (네모 3개)**: `[샌드박스]  ↔  [화이트박스]  →  [비교축: 목적/전제]`
- **3. 키워드 (3개)**: `격리 실행(Isolation)` · `동적 악성코드 분석` · `Anti-Sandbox`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/sandbox-and-whitebox" >}})

</details>

<details>
<summary><strong>67. [C] 생체인증 표준 FIDO 2.0 및 패스워드리스</strong></summary>

- **1. 정의 (1줄)**: 생체정보를 사용자 기기의 보안영역(TEE)에 격리 보관하고, 서버와는 비대칭키 기반 전자서명으로 상호 검증해 패스워드 탈취 위협을 원천적으로 해소하는 FIDO 2.0 및 패스워드리스 인증 표준 기술이다.
- **2. 구성도 (네모 3개)**: `[사용자 생체·PIN]  →  [Authenticator·WebAuthn 공개키]  →  [서버 검증·Passwordless]`
- **3. 키워드 (3개)**: `WebAuthn` · `CTAP1/CTAP2` · `UAF vs U2F`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/fido-passwordless" >}})

</details>

<details>
<summary><strong>68. [C] 안티드론 시스템 프레임워크 (TTAK.KO-10.1460)</strong></summary>

- **1. 정의 (1줄)**: 불법·위협 드론(UAV)으로부터 국가 중요시설과 사생활을 보호하기 위해 탐지·추적·식별·대응·지휘통제(C2)의 5단계 기능계층으로 대응 절차와 기술 참조구조를 정의한 TTA 정보통신단체표준(TTAK.KO-10.1460)이다.
- **2. 구성도 (네모 3개)**: `[불법·위협 드론]  →  [탐지·추적·식별·C2]  →  [재밍·포획·무력화]`
- **3. 키워드 (3개)**: `UAV` · `TTA표준` · `레이다/RF/열화상`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/anti-drone-system" >}})

</details>

<details>
<summary><strong>69. [C] 영지식 증명 (ZKP, Zero-Knowledge Proof)</strong></summary>

- **1. 정의 (1줄)**: 증명자(Prover)가 비밀 정보(성인 여부, 잔액, 비밀번호 등) 자체를 검증자(Verifier)에게 전혀 노출하지 않고도 해당 명제가 참임을 수학적으로 증명하는 차세대 프라이버시 보호 암호 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[증명자·비밀 Witness]  →  [상호작용·Commit/Challenge]  →  [완전성·건전성·영지식성]`
- **3. 키워드 (3개)**: `영지식 증명(ZKP)` · `완전성·건전성·영지식성` · `zk-SNARK`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/zero-knowledge-proof-zkp" >}})

</details>

<details>
<summary><strong>70. [C] 워터링홀 & 스피어피싱 (표적형 사회공학 공격)</strong></summary>

- **1. 정의 (1줄)**: 워터링홀은 표적 집단이 자주 방문하는 정상 웹사이트를 미리 감염시켜 접속 시 악성코드를 유포(Drive-by Download)하는 공격이며, 스피어피싱은 특정 인물·조직의 맞춤 정보로 위장 이메일을 보내 침투하는 표적 공격이다.
- **2. 구성도 (네모 3개)**: `[워터링홀: 사이트감염]  ↔  [스피어피싱: 표적메일]  →  [비교축: 유포·접근·APT]`
- **3. 키워드 (3개)**: `사회공학` · `Drive-by Download` · `표적형 침투`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/covert-social-engineering-attacks" >}})

</details>

<details>
<summary><strong>71. [C] 이중서명 (Dual Signature, SET)</strong></summary>

- **1. 정의 (1줄)**: 전자결제 프로토콜 SET에서 주문정보(OI)와 결제정보(PI)를 연결해 고객이 단일 서명을 생성하는 기법이다.
- **2. 구성도 (네모 3개)**: `[OI·PI 해시 결합(POMD)]  →  [고객 개인키 단일서명]  →  [상점/은행 정보분리검증]`
- **3. 키워드 (3개)**: `SET` · `OI/PI 해시` · `POMD`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/digital-envelope-dual-signature" >}})

</details>

<details>
<summary><strong>72. [C] 크리덴셜 스터핑(Credential Stuffing)과 큐싱(Qshing)</strong></summary>

- **1. 정의 (1줄)**: 외부에서 유출된 아이디·비밀번호 쌍을 다른 서비스에 자동 대입해 계정을 탈취하는 크리덴셜 스터핑과, 악성 URL이 담긴 QR코드 스캔을 유도해 피싱이나 악성앱 설치를 노리는 큐싱(QR+Phishing) 공격이다.
- **2. 구성도 (네모 3개)**: `[브루트포스]  ↔  [크리덴셜 스터핑]  →  [비교축: 방식]`
- **3. 키워드 (3개)**: `크리덴셜 스터핑` · `비밀번호 재사용` · `브루트포스 비교`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/credential-stuffing-qshing" >}})

</details>

<details>
<summary><strong>73. [C] 해시 충돌 · 오버플로우 해결 기법</strong></summary>

- **1. 정의 (1줄)**: 서로 다른 키가 동일 버킷 주소로 매핑되는 충돌(Collision)과 슬롯 포화(오버플로우)를 해결하는 기법이다.
- **2. 구성도 (네모 3개)**: `[Chaining: 연결리스트]  ↔  [Open Addressing: 조사]  →  [비교축: 메모리·클러스터링]`
- **3. 키워드 (3개)**: `Chaining` · `Open Addressing` · `선형조사`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/hash-collision-resolution" >}})

</details>

<details>
<summary><strong>74. [C] 해시함수 종류 (자료구조 관점)</strong></summary>

- **1. 정의 (1줄)**: 탐색키를 고정 크기의 해시테이블 버킷 인덱스로 매핑해 평균 O(1) 조회를 가능하게 하는 함수이다.
- **2. 구성도 (네모 3개)**: `[탐색키 입력]  →  [제산·제곱중간·폴딩법]  →  [버킷인덱스 O(1)조회]`
- **3. 키워드 (3개)**: `해시테이블` · `버킷/슬롯` · `로드팩터(Load Factor)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/hash-collision-resolution" >}})

</details>
