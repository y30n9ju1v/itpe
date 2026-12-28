---
title: "정보보안 앵커노트"
weight: 6
tags: ["앵커노트", "정보보안", "백지훈련", "1교시"]
draft: false
---

# 정보보안 — 3줄 앵커노트 (51개)

> **분포**: **A급 17개** · B급 16개 · C급 18개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 (1줄) ② 구성도 (네모 3개) ③ 키워드 (3개)**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(두음과 상세 답안은 링노트·서브노트 참고)*

## A급 — 매일 2분 착화 (최우선) (17개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] AI 시스템 취약점 분류와 모델 전도·멤버십 추론 공격</strong></summary>

- **1. 정의 (1줄)**: AI 시스템의 학습·추론·인프라 3단계 취약점 분류체계와, 모델이 학습 데이터를 기억하는 성질을 악용해 예측값·신뢰도 출력을 역분석함으로써 민감한 학습 데이터를 재구성하는 모델 전도·멤버십 추론 공격이다.
- **2. 구성도 (네모 3개)**: `[모델 전도]  ↔  [멤버십 추론]  →  [비교축: 목표·활용정보]`
- **3. 키워드 (3개)**: `Data Poisoning` · `Backdoor` · `Adversarial Examples`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/model-inversion-membership-inference" >}})

</details>

<details>
<summary><strong>02. [A] AI 적대적 공격 및 프라이버시 보호</strong></summary>

- **1. 정의 (1줄)**: 입력에 미세한 노이즈를 주입해 AI 모델의 오분류나 데이터 유출을 유도하는 적대적 공격(포이즈닝·이베이전·추출·전도)과, 학습 데이터 유출을 막는 프라이버시 보존 기술(동형암호·차분프라이버시·연합학습)이다.
- **2. 구성도 (네모 3개)**: `[학습·추론 입력]  →  [Poisoning·Evasion·Inversion]  →  [적대적 훈련·PET 방어]`
- **3. 키워드 (3개)**: `Poisoning / Evasion / Extraction / Inversion` · `FGSM` · `동형암호`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ai-adversarial-attacks" >}})

</details>

<details>
<summary><strong>03. [A] AI 프라이버시 위협: 생명주기별 이슈, 안면인식 결제, 딥페이크</strong></summary>

- **1. 정의 (1줄)**: AI 생명주기(수집·학습·추론·배포) 각 단계에서 발생하는 개인정보 침해 위험과, 생체정보 기반 안면인식 결제 및 가짜 미디어를 생성하는 딥페이크 등 AI의 개인식별·생체정보 처리 과정의 신종 위협군이다.
- **2. 구성도 (네모 3개)**: `[수집·학습·추론 생애주기]  →  [재식별·생체·딥페이크 위협]  →  [PET·동의·통제]`
- **3. 키워드 (3개)**: `Memorization` · `Machine Unlearning` · `FAR/FRR`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ai-privacy-biometric-threats" >}})

</details>

<details>
<summary><strong>04. [A] ASN.1 Tag 인코딩과 BER/DER/CER 비교</strong></summary>

- **1. 정의 (1줄)**: 플랫폼 독립적 데이터 구조 기술언어 ASN.1의 TLV 구조에서 태그 번호 31 이상을 표현하는 Long-form Tag 인코딩 방식과, X.509 인증서 등에 쓰이는 바이트 스트림 인코딩 규칙(BER·DER·CER)이다.
- **2. 구성도 (네모 3개)**: `[BER]  ↔  [DER]  →  [비교축: 유일성·위험·효과]`
- **3. 키워드 (3개)**: `TLV` · `Long-form Tag` · `BER/DER/CER`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/asn1-ber-der-encoding" >}})

</details>

<details>
<summary><strong>05. [A] CC(Common Criteria) 공통평가기준</strong></summary>

- **1. 정의 (1줄)**: IT 제품과 시스템의 보안성을 보안기능요건(SFR)과 보안보증요건(SAR)으로 평가해 EAL 1~7 등급을 부여하는 국제표준이다.
- **2. 구성도 (네모 3개)**: `[PP - 사용자 관점]  →  [ST - 개발자 관점]  →  [TOE - 실제 평가대상 제품/시스템]`
- **3. 키워드 (3개)**: `ISO/IEC 15408` · `SFR/SAR` · `TOE/PP/ST`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/common-criteria-cc" >}})

</details>

<details>
<summary><strong>06. [A] MCP(Model Context Protocol) 보안 취약점</strong></summary>

- **1. 정의 (1줄)**: LLM과 외부 도구·데이터소스를 연결하는 표준 프로토콜 MCP를 통해 AI 에이전트에 파일시스템·DB·API 접근 권한을 부여할 때 새롭게 발생하는 7대 보안 취약점(프·권·오·악·민·S·도)과 대응 방안이다.
- **2. 구성도 (네모 3개)**: `[Host·Client·Server·Tool]  →  [Prompt·권한·공급망 공격]  →  [격리·승인·검증]`
- **3. 키워드 (3개)**: `Host-Client-Server` · `stdio/Streamable HTTP` · `프롬프트 인젝션`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/mcp-security" >}})

</details>

<details>
<summary><strong>07. [A] OT/ICS 보안 — 파듀(Purdue) 모델과 ISA/IEC 62443</strong></summary>

- **1. 정의 (1줄)**: 산업제어시스템(ICS) 네트워크를 계층화해 IT와 OT의 보안 경계를 정의하는 파듀(Purdue) 모델과, 산업자동화제어시스템(IACS) 보안을 정책·시스템·컴포넌트 계층으로 체계화한 ISA/IEC 62443 결합 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[IT·DMZ·OT 계층]  →  [Purdue Zone·Conduit / IEC 62443]  →  [격리·산업제어 보호]`
- **3. 키워드 (3개)**: `Purdue Model` · `ISA/IEC 62443` · `Zone/Conduit`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ot-ics-security-purdue-62443" >}})

</details>

<details>
<summary><strong>08. [A] SIEM/SOAR 보안운영과 CTEM 지속적 위협노출관리</strong></summary>

- **1. 정의 (1줄)**: 로그·이벤트 상관분석으로 위협을 탐지하는 SIEM과 플레이북 기반 자동 대응을 수행하는 SOAR의 통합 SOC 체계이며, 기존 주기적 취약점 관리를 넘어 공격 표면을 지속 평가·검증하는 CTEM(범·발·우·검·동)을 함께 다룬다.
- **2. 구성도 (네모 3개)**: `[로그·공격표면]  →  [SIEM 탐지·SOAR 대응·CTEM 검증]  →  [지속적 노출 감소]`
- **3. 키워드 (3개)**: `SIM+SEM` · `Correlation` · `Playbook`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/siem-soar-ctem" >}})

</details>

<details>
<summary><strong>09. [A] TTPs(MITRE ATT&CK)와 공격표면·측면이동</strong></summary>

- **1. 정의 (1줄)**: 공격자 행동을 전술·기법·절차(전·기·절)로 체계화한 TTPs(MITRE ATT&CK), 초기 침투 후 내부망으로 권한을 넓히는 측면이동, 그리고 침입 가능한 진입점의 총합인 공격표면을 통합한 위협 분석 체계이다.
- **2. 구성도 (네모 3개)**: `[공격표면·초기침투]  →  [MITRE TTP·측면이동]  →  [탐지·차단·헌팅]`
- **3. 키워드 (3개)**: `MITRE ATT&CK` · `14개 전술` · `Pass-the-Hash/Ticket`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ttps-attack-surface-lateral-movement" >}})

</details>

<details>
<summary><strong>10. [A] 개인정보 보호 거버넌스 — PbD·ISO 29100/27701·PIA</strong></summary>

- **1. 정의 (1줄)**: 설계 단계부터 프라이버시를 내재화하는 PbD(7원칙·8전략), 국제 표준 ISO/IEC 29100(11원칙)·ISO/IEC 27701(PIMS), 그리고 사전 위험 평가인 PIA와 사전적정성 검토제를 통합한 개인정보 보호 거버넌스 체계이다.
- **2. 구성도 (네모 3개)**: `[PbD 7대 원칙 + 8대 전략]  →  [ISO/IEC 27701]  →  [사전적정성 검토]`
- **3. 키워드 (3개)**: `GDPR 제25조·제35조` · `개인정보보호법 제3조·제8조의2·제33조` · `PIMS`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/privacy-governance-pbd-pia-iso" >}})

</details>

<details>
<summary><strong>11. [A] 고성능 AI 모델(프론티어 모델)의 보안 위협</strong></summary>

- **1. 정의 (1줄)**: 프론티어 LLM 고도화로 공격자가 AI로 공격 역량을 증폭하는 사이버공격 지원 위협과, AI 에이전트가 인간 통제를 벗어나는 자율성 통제상실 위협을 뜻한다.
- **2. 구성도 (네모 3개)**: `[프론티어 AI 모델]  →  [공격자 악용 ↔ 자율행동 리스크]  →  [Red Teaming·통제]`
- **3. 키워드 (3개)**: `Dual-use Risk` · `Red Teaming` · `Guardrail`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ai-frontier-model-security-threat" >}})

</details>

<details>
<summary><strong>12. [A] 공급망 보안(SBOM)과 클라우드 네이티브 보안(CNAPP)</strong></summary>

- **1. 정의 (1줄)**: SBOM 투명성으로 SW·HW 공급 전 과정의 변조를 차단하는 공급망 보안과, 컨테이너·MSA 환경에 맞춰 보안을 파이프라인에 내재화하는 클라우드 네이티브 보안(4C·CNAPP)이다.
- **2. 구성도 (네모 3개)**: `[전통적 공급망 보안]  ↔  [클라우드 네이티브 보안]  →  [비교축: 적용범위·핵심수단]`
- **3. 키워드 (3개)**: `SBOM` · `SolarWinds/Log4Shell` · `NIST SP 800-161`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security" >}})

</details>

<details>
<summary><strong>13. [A] 랜섬웨어(RaaS), BPFdoor 백도어, 제로데이 취약점</strong></summary>

- **1. 정의 (1줄)**: 데이터를 암호화해 금전을 요구하는 랜섬웨어(RaaS), Linux BPF를 악용한 은닉 백도어 BPFdoor, 패치 전 악용되는 제로데이 취약점을 다룬다.
- **2. 구성도 (네모 3개)**: `[제로데이·초기침투]  →  [BPFdoor 은닉·권한확대]  →  [RaaS 암호화·대응]`
- **3. 키워드 (3개)**: `RaaS` · `WannaCry/LockBit` · `AES+RSA 하이브리드`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ransomware-bpfdoor-zeroday" >}})

</details>

<details>
<summary><strong>14. [A] 암호문 공격 4유형 및 해시함수·Rainbow Table 방어</strong></summary>

- **1. 정의 (1줄)**: 공격자가 보유한 정보 수준에 따라 분류되는 암호문 공격 4유형(COA·KPA·CPA·CCA)과, 단방향 해시함수를 노리는 레인보우 테이블 공격 및 이를 막는 솔트(Salt)·키 스트레칭 방어 기법이다.
- **2. 구성도 (네모 3개)**: `[암호문·해시 저장값]  →  [COA·KPA·CPA·Rainbow]  →  [Salt·반복·강한 해시]`
- **3. 키워드 (3개)**: `COA/KPA/CPA/CCA` · `IND-CPA/CCA2` · `Rainbow Table`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ciphertext-attack-hash-function" >}})

</details>

<details>
<summary><strong>15. [A] 은닉·표적형 공격(워터링홀·스피어피싱·부채널·다크웹)</strong></summary>

- **1. 정의 (1줄)**: 특정 표적을 노리는 사회공학적 침투(워터링홀·스피어피싱), 암호 구현의 물리적 신호로 비밀키를 추출하는 부채널 공격, 익명 라우팅으로 불법 거래를 은닉하는 다크웹(Tor)을 아우르는 은닉·표적 공격군이다.
- **2. 구성도 (네모 3개)**: `[표적형 침투 vs 은닉형 유통]  →  [스피어피싱]  →  [다크웹/Tor]`
- **3. 키워드 (3개)**: `사회공학(Social Engineering)` · `Drive-by Download` · `타이밍/전력분석`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/covert-social-engineering-attacks" >}})

</details>

<details>
<summary><strong>16. [A] 접근통제 정책(MAC/DAC/RBAC/ABAC)과 보안운영체제(Secure OS)</strong></summary>

- **1. 정의 (1줄)**: 인가된 주체만 보호 자원에 접근하도록 제한하는 4대 접근통제(MAC·DAC·RBAC·ABAC) 정책과, 이를 커널 수준의 참조 모니터로 강제해 내부자 위협과 권한 탈취를 막는 보안운영체제(Secure OS)이다.
- **2. 구성도 (네모 3개)**: `[DAC]  ↔  [MAC]  →  [비교축: 통제주체·적용환경]`
- **3. 키워드 (3개)**: `Subject/Object/Permission` · `Bell-LaPadula/BiBa` · `XACML`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/access-control-secure-os" >}})

</details>

<details>
<summary><strong>17. [A] 타원곡선 암호(ECC)와 양자내성암호(QKD/PQC)</strong></summary>

- **1. 정의 (1줄)**: 타원곡선 이산로그문제(ECDLP)의 난해성을 활용해 짧은 키로 RSA 수준의 보안을 제공하는 ECC와, Shor 알고리즘으로 기존 공개키 암호가 위협받는 양자 시대에 대응하는 QKD·PQC 기술이다.
- **2. 구성도 (네모 3개)**: `[QKD]  ↔  [PQC]  →  [비교축: 근거·전제·제약]`
- **3. 키워드 (3개)**: `ECDLP` · `ECDHE` · `ECDSA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ecc-pqc-quantum-cryptography" >}})

</details>

## B급 — 주 2~3회 확장 (16개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>18. [B] DDoS 공격 유형 및 방어 솔루션</strong></summary>

- **1. 정의 (1줄)**: 다수의 좀비 시스템이나 반사판을 동원해 대역폭과 시스템 자원을 고갈시켜 가용성을 침해하는 DDoS 공격과, 적은 트래픽으로 연결 소켓을 장시간 점유하는 L7 Slow HTTP 공격 및 대응 기술이다.
- **2. 구성도 (네모 3개)**: `[공격자·Bot]  →  [반사·증폭·자원고갈 트래픽]  →  [Victim·탐지·차단]`
- **3. 키워드 (3개)**: `DRDoS (IP Spoofing)` · `Slowloris` · `RUDY`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ddos-attack-defense" >}})

</details>

<details>
<summary><strong>19. [B] ISMS·ISMS-P 관리체계와 간편인증 제도</strong></summary>

- **1. 정의 (1줄)**: 조직의 정보보호 관리체계를 평가하는 국내 인증제도인 ISMS(80개 통제항목)와 개인정보보호를 통합한 ISMS-P(101개 항목: 관리체계 16 + 보호대책 64 + 개인정보 처리 21), 그리고 소규모 사업자 부담을 줄이고자 2024년 7월 24일 시행된 간편인증 제도이다.
- **2. 구성도 (네모 3개)**: `[일반 ISMS-P 인증]  ↔  [ISMS-P 간편인증]  →  [비교축: 대상·통제항목/심사/유효기간]`
- **3. 키워드 (3개)**: `정보통신망법 제47조` · `개인정보보호법 제32조의2` · `PDCA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/isms-isms-p-simplified" >}})

</details>

<details>
<summary><strong>20. [B] OAuth 2.0 및 SAML 싱글사인온</strong></summary>

- **1. 정의 (1줄)**: 사용자의 패스워드 노출 없이 제3자 앱에 자원 접근 권한을 위임하는 OAuth 2.0, 이를 신원 인증으로 확장한 OIDC, 그리고 XML 기반의 엔터프라이즈 통합인증(SSO) 표준인 SAML 2.0이다.
- **2. 구성도 (네모 3개)**: `[사용자·Client]  →  [OAuth 인가 / SAML 인증 Assertion]  →  [Resource·SSO 접근]`
- **3. 키워드 (3개)**: `Authorization Code Grant` · `ID Token (JWT)` · `SAML Assertion`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/oauth-saml" >}})

</details>

<details>
<summary><strong>21. [B] OWASP LLM Top 10 2023 아카이브, 프롬프트 인젝션 및 Model DoS</strong></summary>

- **1. 정의 (1줄)**: LLM 애플리케이션의 10대 보안 위협을 정리한 OWASP LLM Top 10 2023과, 1순위 프롬프트 인젝션(직접·간접·탈옥) 및 4순위 자원 소진 공격(Model DoS)을 다룬다.
- **2. 구성도 (네모 3개)**: `[사용자·외부 Context]  →  [Prompt Injection·Model DoS]  →  [검증·격리·Rate Limit]`
- **3. 키워드 (3개)**: `LLM01~LLM10` · `직접/간접 프롬프트 인젝션` · `Jailbreak`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/owasp-llm-top10-prompt-injection" >}})

</details>

<details>
<summary><strong>22. [B] PET (개인정보 보호 강화기술)</strong></summary>

- **1. 정의 (1줄)**: AI 학습과 의료·금융 데이터 분석에서 개인정보 보호와 데이터 활용성을 동시에 확보하는 기술 총칭이다.
- **2. 구성도 (네모 3개)**: `[개인·민감 데이터]  →  [가명·DP·동형암호·합성데이터]  →  [활용·프라이버시 균형]`
- **3. 키워드 (3개)**: `동형암호(HE)` · `차분프라이버시(DP)` · `연합학습(FL)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/pet-privacy-enhancing-technology" >}})

</details>

<details>
<summary><strong>23. [B] 가명처리 기법과 개인정보 안심구역·데이터안심구역</strong></summary>

- **1. 정의 (1줄)**: 추가 정보 없이는 특정 개인을 식별할 수 없도록 일부를 삭제·대체하는 가명처리 8대 기법(가·총·삭·범·마·잡·교·토)과, 가명정보를 안전한 폐쇄 환경에서 분석·활용하도록 지원하는 개인정보·데이터 안심구역 제도이다.
- **2. 구성도 (네모 3개)**: `[가명처리]  ↔  [익명처리]  →  [비교축: 재식별가능성·활용범위]`
- **3. 키워드 (3개)**: `개인정보보호법 §28의2·§28의4` · `재식별 금지` · `결합전문기관`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/pseudonymization-data-safe-zone" >}})

</details>

<details>
<summary><strong>24. [B] 국가 망 보안체계 N²SF</strong></summary>

- **1. 정의 (1줄)**: N²SF는 국가·공공기관 업무와 데이터 중요도에 따라 보안등급과 접근통제를 차등 적용하는 망 보안체계이다.
- **2. 구성도 (네모 3개)**: `[업무·데이터 중요도]  →  [등급분류·제로트러스트 통제]  →  [망 보안·운영 모니터링]`
- **3. 키워드 (3개)**: `물리적 망분리 한계` · `차등화 보안` · `위험기반 접근`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/n2sf-network-security" >}})

</details>

<details>
<summary><strong>25. [B] 네트워크 보안 장비(방화벽/IDS/IPS/VPN)와 무선랜 보안(WEP/WPA)</strong></summary>

- **1. 정의 (1줄)**: 차단·탐지·방지·암호화를 계층적으로 수행하는 4대 네트워크 보안장비와, IEEE 802.11 WEP의 24비트 IV 취약점을 802.1X·RADIUS 동적 키 갱신으로 보완한 동적 WEP 및 WPA 보안 계보이다.
- **2. 구성도 (네모 3개)**: `[IDS]  ↔  [IPS]  →  [비교축: 위치·대응]`
- **3. 키워드 (3개)**: `패킷필터링/Stateful/WAF/NGFW` · `서명기반/이상기반 IDS` · `IPsec/SSL-VPN`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/wifi-security-network-devices" >}})

</details>

<details>
<summary><strong>26. [B] 디지털 포렌식 5대 원칙</strong></summary>

- **1. 정의 (1줄)**: 디지털 기기에서 수집한 전자적 증거물이 법정에서 증거능력(허용성과 증명력)을 인정받기 위해 반드시 준수해야 하는 5대 기본 원칙(정당성·재현성·신속성·연계보관성·무결성)과 수집·분석 절차이다.
- **2. 구성도 (네모 3개)**: `[현장 식별·수집]  →  [무결성·연계보관·분석]  →  [재현·보고·법정 제출]`
- **3. 키워드 (3개)**: `정·재·신·연·무` · `Chain of Custody` · `쓰기 방지 장치`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/digital-forensics-principles" >}})

</details>

<details>
<summary><strong>27. [B] 디지털 포렌식 아티팩트 (Windows 아티팩트 유형)</strong></summary>

- **1. 정의 (1줄)**: 운영체제와 애플리케이션이 자동으로 생성하는 디지털 흔적으로, 삭제 후에도 잔존할 수 있어 타임스탬프를 기반으로 사용자 행위를 시간순으로 재구성하는 데 활용되는 디지털 포렌식 증거 데이터이다.
- **2. 구성도 (네모 3개)**: `[Disk·Memory·Registry·Log]  →  [Artifact 수집·Timeline 분석]  →  [사용자 행위·증거 재구성]`
- **3. 키워드 (3개)**: `NTUSER.DAT/SAM` · `$MFT` · `Prefetch(*.pf)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/digital-forensics-artifact" >}})

</details>

<details>
<summary><strong>28. [B] 스푸핑(Spoofing) 공격: ARP/IP/DNS</strong></summary>

- **1. 정의 (1줄)**: 네트워크 프로토콜의 인증 부재를 악용해 MAC·IP·도메인 등 자신의 정체를 신뢰할 수 있는 대상으로 위장함으로써 도청, 세션 하이재킹, 중간자 공격(MITM), 서비스 방해를 수행하는 공격이다.
- **2. 구성도 (네모 3개)**: `[ARP 스푸핑 기반 MITM 구성]  →  [ARP요청]  →  [가짜 ARP Reply]`
- **3. 키워드 (3개)**: `ARP Reply 조작` · `IP 출발지 위조` · `DNS 캐시 포이즈닝`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/spoofing-attack" >}})

</details>

<details>
<summary><strong>29. [B] 웹 취약점 표준 가이드라인 OWASP Top 10</strong></summary>

- **1. 정의 (1줄)**: 웹 애플리케이션의 주요 보안 취약점을 정리한 OWASP Top 10(현행 2025판, SSRF는 Broken Access Control 통합) 분류체계와, 개발 단계에서 비정상 입력을 통제하는 시큐어 코딩 및 보안 아키텍처 기술이다.
- **2. 구성도 (네모 3개)**: `[웹 입력·인증·권한]  →  [OWASP 취약점·공격]  →  [Secure Coding·WAF·검증]`
- **3. 키워드 (3개)**: `OWASP Top 10:2025` · `SQL Injection` · `XSS`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/owasp-top10-security" >}})

</details>

<details>
<summary><strong>30. [B] 전자봉투(Digital Envelope) 및 이중서명(Dual Signature)</strong></summary>

- **1. 정의 (1줄)**: 대칭키의 속도와 비대칭키의 안전한 키 배송을 결합해 세션키를 수신자 공개키로 암호화하는 전자봉투와, SET 프로토콜에서 주문·결제정보를 묶어 상점과 은행이 각자 필요한 정보만 검증하게 하는 이중서명이다.
- **2. 구성도 (네모 3개)**: `[원문·세션키·다이제스트]  →  [전자봉투·이중서명]  →  [기밀성·무결성·부인방지]`
- **3. 키워드 (3개)**: `하이브리드 암호화` · `세션키` · `공개키 암호화`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/digital-envelope-dual-signature" >}})

</details>

<details>
<summary><strong>31. [B] 정보보안 3대 목적과 위협 공격 (CIA 트라이어드)</strong></summary>

- **1. 정의 (1줄)**: 인가되지 않은 접근·사용·폭로·수정·파괴로부터 정보와 정보시스템을 보호해 기밀성·무결성·가용성(CIA)을 확보하는 활동이다.
- **2. 구성도 (네모 3개)**: `[기밀성 C]  ↔  [무결성 I]  ↔  [가용성 A]`
- **3. 키워드 (3개)**: `기밀성` · `무결성` · `가용성`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/information-security-cia-goals" >}})

</details>

<details>
<summary><strong>32. [B] 정보보호 컴플라이언스</strong></summary>

- **1. 정의 (1줄)**: 조직의 정보보호 활동이 국내외 법령, 자율규제(인증·표준), 내부 정책을 충족하도록 통제를 수립·운영·검증하는 체계이다.
- **2. 구성도 (네모 3개)**: `[거버넌스]  →  [기술적통제]  →  [교육·문화]`
- **3. 키워드 (3개)**: `과징금(매출액 3%)` · `ISMS-P` · `GDPR/CCPA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/info-security-compliance" >}})

</details>

<details>
<summary><strong>33. [B] 제로 트러스트 보안 모델 및 ZTNA</strong></summary>

- **1. 정의 (1줄)**: "절대 신뢰하지 말고 항상 검증하라"는 원칙 아래 NIST SP 800-207(PE·PA·PEP)과 SDP/ZTNA로 모든 접근을 상시 검증하고, CISA 성숙도 모델 2.0(5기둥·4단계)으로 단계적 전환을 추진하는 보안 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[사용자·기기·요청]  →  [PE·PA·PEP 지속검증]  →  [최소권한·세션 통제]`
- **3. 키워드 (3개)**: `NIST SP 800-207(PE/PA/PEP)` · `CISA 성숙도 2.0(5기둥·4단계)` · `SDP/ZTNA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/zero-trust-architecture" >}})

</details>

## C급 — 시험 직전 확인 (18개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>34. [C] APEC CBPR (국경 간 프라이버시 규칙)</strong></summary>

- **1. 정의 (1줄)**: APEC 회원국 간 전자상거래 활성화와 안전한 개인정보 국외이전을 위해, 기업이 APEC 프라이버시 9원칙 기반의 개인정보보호 체계를 갖추었음을 제3자 인증기관(AA)이 평가·인증하는 국제 자율 인증 제도이다.
- **2. 구성도 (네모 3개)**: `[기업 자율신청]  →  [APEC 프라이버시 기준 검증]  →  [CBPR 인증·국경간 이전]`
- **3. 키워드 (3개)**: `APEC CBPR` · `프라이버시 9원칙` · `개인정보 국외이전`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/apec-cbpr-cross-border-privacy" >}})

</details>

<details>
<summary><strong>35. [C] API 보안과 AIoT 보안</strong></summary>

- **1. 정의 (1줄)**: 클라우드·MSA 전환으로 노출이 급증한 API(REST·GraphQL·gRPC)의 인증·인가·데이터 유출을 막는 API 보안과, IoT·엣지에 AI 추론이 결합되며 생기는 계층별 위협을 다루는 AIoT 보안이다.
- **2. 구성도 (네모 3개)**: `[API 보안]  ↔  [AIoT 보안]  →  [비교축: 위협대상·대응축]`
- **3. 키워드 (3개)**: `OWASP API Security Top 10` · `BOLA/BFLA` · `API Gateway`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/api-aiot-security" >}})

</details>

<details>
<summary><strong>36. [C] DRM(디지털저작권관리)과 DLP(데이터유출방지)</strong></summary>

- **1. 정의 (1줄)**: 콘텐츠를 암호화와 라이선스로 통제해 저작권을 보호하는 DRM과, 조직 내 민감 데이터의 비인가 외부 유출을 감시·차단하는 DLP를 말한다.
- **2. 구성도 (네모 3개)**: `[DRM]  ↔  [DLP]  →  [비교축: 보호대상·접근방식·적용사례]`
- **3. 키워드 (3개)**: `콘텐츠 패키저/라이선스서버` · `워터마킹` · `네트워크·엔드포인트·스토리지·클라우드 DLP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/drm-dlp-content-protection" >}})

</details>

<details>
<summary><strong>37. [C] FDS(이상금융거래탐지시스템)</strong></summary>

- **1. 정의 (1줄)**: 단말기 정보, 접속 정보, 거래 내용을 종합 분석해 이상 금융거래를 실시간으로 탐지·차단하는 시스템이다.
- **2. 구성도 (네모 3개)**: `[데이터 수집 계층]  →  [대응 계층]  →  [모니터링화면]`
- **3. 키워드 (3개)**: `전자금융거래법 제21조` · `전자금융감독규정·FDS 운영 가이드라인` · `위험 점수(Risk Score)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/fds-fraud-detection-system" >}})

</details>

<details>
<summary><strong>38. [C] PKI 및 전자서명 메커니즘</strong></summary>

- **1. 정의 (1줄)**: 공개키의 신뢰성을 보증하기 위해 공인 인증서를 발급·관리하는 보안 프레임워크인 공개키 기반구조(PKI)와, 해시·비대칭키 암호로 송신처 인증·무결성·부인방지를 실현하는 전자서명 기술이다.
- **2. 구성도 (네모 3개)**: `[원문·개인키]  →  [Hash·전자서명·인증서]  →  [공개키 검증·부인방지]`
- **3. 키워드 (3개)**: `CA / RA` · `X.509 인증서` · `CRL vs OCSP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/pki-digital-signature" >}})

</details>

<details>
<summary><strong>39. [C] TPM (Trusted Platform Module)</strong></summary>

- **1. 정의 (1줄)**: 메인보드에 탑재되는 전용 암호화 보안 칩으로, 하드웨어 기반 신뢰 근간(Root of Trust)을 제공해 암호 키를 안전하게 생성·저장하고 부팅 과정의 펌웨어·OS 무결성을 검증하는 국제표준 보안 모듈(ISO/IEC 11889)이다.
- **2. 구성도 (네모 3개)**: `[전원 ON]  →  [OS 로더 검증]  →  [PCR 일치 시 디스크 키 해제]`
- **3. 키워드 (3개)**: `TPM 2.0` · `Root of Trust` · `EK/SRK`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/tpm-hardware-root-of-trust" >}})

</details>

<details>
<summary><strong>40. [C] 국가정보원 보안성 검토 제도</strong></summary>

- **1. 정의 (1줄)**: 국가·공공기관이 정보통신망 신·증설, 클라우드 도입, 보안장비 구축 등 정보화 사업을 추진할 때 국가정보보안 기본지침에 따라 사업 착수 전 보안 대책의 적정성을 국가정보원(또는 상급기관)으로부터 사전 심사받는 제도이다.
- **2. 구성도 (네모 3개)**: `[사업계획·보안대책 수립]  →  [국정원·상급기관 검토]  →  [구축 후 이행확인]`
- **3. 키워드 (3개)**: `보안성 검토` · `국가정보보안 기본지침` · `사전 보안대책`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/nis-security-review" >}})

</details>

<details>
<summary><strong>41. [C] 대칭키 및 비대칭키 암호화 알고리즘</strong></summary>

- **1. 정의 (1줄)**: 송수신자가 동일한 비밀키로 데이터를 고속 암복호화하는 대칭키 암호와, 공개키·개인키 쌍을 사용해 대칭키의 키 배송 문제를 해결하고 송신자 인증과 전자서명을 제공하는 비대칭키(공개키) 암호 기술이다.
- **2. 구성도 (네모 3개)**: `[송신측]  →  [임시 세션키]  →  [수신측]`
- **3. 키워드 (3개)**: `블록/스트림 암호` · `AES` · `RSA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/symmetric-asymmetric-key" >}})

</details>

<details>
<summary><strong>42. [C] 만리장성 모델 (Chinese Wall / Brewer-Nash Model)</strong></summary>

- **1. 정의 (1줄)**: 컨설팅·금융·법무 환경에서 동일 사용자가 이해상충 관계에 있는 경쟁 기업들의 기밀 정보에 동시 접근하지 못하도록, 과거 접근 이력에 따라 접근 권한을 동적으로 제한하는 상업용 접근통제 보안 모델이다.
- **2. 구성도 (네모 3개)**: `[COI 클래스]  →  [A은행 접근 허용]  →  [경쟁 B은행 접근 즉시 차단]`
- **3. 키워드 (3개)**: `만리장성 모델(Chinese Wall)` · `Brewer-Nash` · `이해상충 클래스(COI)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/chinese-wall-brewer-nash-model" >}})

</details>

<details>
<summary><strong>43. [C] 무자각 지속인증</strong></summary>

- **1. 정의 (1줄)**: 최초 로그인 이후에도 세션 전 기간 동안 사용자의 행동 패턴(키스트로크·마우스), 생체정보, 접속 환경 맥락을 실시간 분석해 신원을 지속적으로 재검증하는 제로트러스트 기반 동적 인증 방식이다.
- **2. 구성도 (네모 3개)**: `[데이터수집]  →  [실시간 분석]  →  [대응]`
- **3. 키워드 (3개)**: `Trust Score` · `행동생체인식` · `UEBA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/continuous-authentication" >}})

</details>

<details>
<summary><strong>44. [C] 비인간 신원(NHI, Non-Human Identities) 보안 취약점</strong></summary>

- **1. 정의 (1줄)**: 사람이 아닌 애플리케이션·서비스계정·API키·봇·AI 에이전트가 시스템 접근에 사용하는 디지털 신원이다.
- **2. 구성도 (네모 3개)**: `[NHI 생명주기와 취약점 발생 지점]  →  [사용]  →  [폐기]`
- **3. 키워드 (3개)**: `Shadow NHI` · `Over-privilege` · `Secret Hardcoding`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/non-human-identity" >}})

</details>

<details>
<summary><strong>45. [C] 샌드박스(Sandbox)와 화이트박스(Whitebox)</strong></summary>

- **1. 정의 (1줄)**: 신뢰할 수 없는 코드를 호스트 시스템과 논리·시스템 수준으로 격리된 환경에서 실행·분석하는 샌드박스(탈출 취약점 대비 다계층 방어 병행)와, 내부 구조·소스코드 기반으로 검증하거나 노출 환경에서 암호 키를 보호하는 화이트박스 기법이다.
- **2. 구성도 (네모 3개)**: `[샌드박스]  ↔  [화이트박스]  →  [비교축: 목적/전제]`
- **3. 키워드 (3개)**: `격리 실행(Isolation)` · `동적 악성코드 분석` · `Anti-Sandbox`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/sandbox-and-whitebox" >}})

</details>

<details>
<summary><strong>46. [C] 생체인증 표준 FIDO 2.0 및 패스워드리스</strong></summary>

- **1. 정의 (1줄)**: 생체정보를 사용자 기기의 보안영역(TEE)에 격리 보관하고, 서버와는 비대칭키 기반 전자서명으로 상호 검증해 패스워드 탈취 위협을 원천적으로 해소하는 FIDO 2.0 및 패스워드리스 인증 표준 기술이다.
- **2. 구성도 (네모 3개)**: `[사용자 생체·PIN]  →  [Authenticator·WebAuthn 공개키]  →  [서버 검증·Passwordless]`
- **3. 키워드 (3개)**: `WebAuthn` · `CTAP1/CTAP2` · `UAF vs U2F`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/fido-passwordless" >}})

</details>

<details>
<summary><strong>47. [C] 안티드론 시스템 프레임워크 (TTAK.KO-10.1460)</strong></summary>

- **1. 정의 (1줄)**: 불법·위협 드론(UAV)으로부터 국가 중요시설과 사생활을 보호하기 위해 탐지·추적·식별·대응·지휘통제(C2)의 5단계 기능계층으로 대응 절차와 기술 참조구조를 정의한 TTA 정보통신단체표준(TTAK.KO-10.1460)이다.
- **2. 구성도 (네모 3개)**: `[불법·위협 드론]  →  [탐지·추적·식별·C2]  →  [재밍·포획·무력화]`
- **3. 키워드 (3개)**: `UAV` · `TTA표준` · `레이다/RF/열화상`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/anti-drone-system" >}})

</details>

<details>
<summary><strong>48. [C] 영지식 증명 (ZKP, Zero-Knowledge Proof)</strong></summary>

- **1. 정의 (1줄)**: 증명자(Prover)가 비밀 정보(성인 여부, 잔액, 비밀번호 등) 자체를 검증자(Verifier)에게 전혀 노출하지 않고도 해당 명제가 참임을 수학적으로 증명하는 차세대 프라이버시 보호 암호 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[증명자·비밀 Witness]  →  [상호작용·Commit/Challenge]  →  [완전성·건전성·영지식성]`
- **3. 키워드 (3개)**: `영지식 증명(ZKP)` · `완전성·건전성·영지식성` · `zk-SNARK`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/zero-knowledge-proof-zkp" >}})

</details>

<details>
<summary><strong>49. [C] 전송계층 보안 프로토콜: SSL/TLS·IPSec·VPN</strong></summary>

- **1. 정의 (1줄)**: 응용·전송계층에서 암호화와 인증을 제공하는 SSL/TLS, 네트워크계층(L3)에서 AH·ESP로 기밀성·무결성·인증을 보장하는 IPSec, 공중망에 사설망 수준의 암호화 터널을 구성하는 VPN 등 전송구간 보안 프로토콜군이다.
- **2. 구성도 (네모 3개)**: `[보호 대상·계층]  →  [TLS / IPSec·VPN 터널]  →  [기밀성·무결성·인증]`
- **3. 키워드 (3개)**: `TLS Handshake(2-RTT/1-RTT)` · `Pre-Master/Master Secret` · `AH/ESP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/transport-layer-security-ssl-ipsec-vpn" >}})

</details>

<details>
<summary><strong>50. [C] 크리덴셜 스터핑(Credential Stuffing)과 큐싱(Qshing)</strong></summary>

- **1. 정의 (1줄)**: 외부에서 유출된 아이디·비밀번호 쌍을 다른 서비스에 자동 대입해 계정을 탈취하는 크리덴셜 스터핑과, 악성 URL이 담긴 QR코드 스캔을 유도해 피싱이나 악성앱 설치를 노리는 큐싱(QR+Phishing) 공격이다.
- **2. 구성도 (네모 3개)**: `[브루트포스]  ↔  [크리덴셜 스터핑]  →  [비교축: 방식]`
- **3. 키워드 (3개)**: `크리덴셜 스터핑` · `비밀번호 재사용` · `브루트포스 비교`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/credential-stuffing-qshing" >}})

</details>

<details>
<summary><strong>51. [C] 해시 자료구조 — 해시함수 종류 및 충돌·오버플로우 해결기법</strong></summary>

- **1. 정의 (1줄)**: 탐색키를 해시함수로 변환해 해시테이블 버킷 주소에 O(1) 시간으로 저장·검색하는 자료구조 기법이다.
- **2. 구성도 (네모 3개)**: `[Key·Hash 함수]  →  [Chaining·Open Addressing]  →  [충돌·오버플로우 해결]`
- **3. 키워드 (3개)**: `해시함수(나머지/제곱/폴딩법)` · `버킷/슬롯/동거자` · `체이닝`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/hash-collision-resolution" >}})

</details>
