---
title: "정보보안 앵커노트"
weight: 6
tags: ["앵커노트", "정보보안", "백지훈련", "1교시"]
draft: false
---

# 정보보안 — 3줄 앵커노트 (51개)

> **분포**: **A급 17개** · B급 16개 · C급 18개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 3어절(목적·수단·유형) ② 구성도(네모 3개) ③ 키워드 3개**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(완성형 정의 문장과 두음은 링노트에서 반복 암기)*

## A급 — 매일 2분 착화 (최우선) (17개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] AI 시스템 취약점 분류와 모델 전도·멤버십 추론 공격</strong></summary>

- **1. 정의 3어절**: `목적: 모델이 학습 데이터 기억` · `수단: Data Poisoning·Backdoor` · `유형: 공격`
- **2. 구성도 (네모 3개)**: `[모델 전도]  ↔  [멤버십 추론]  →  [비교축: 목표·활용정보]`
- **3. 키워드 (3개)**: `Data Poisoning` · `Backdoor` · `Adversarial Examples`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/model-inversion-membership-inference" >}})

</details>

<details>
<summary><strong>02. [A] AI 적대적 공격 및 프라이버시 보호</strong></summary>

- **1. 정의 3어절**: `목적: AI 모델 오분류·데이터 유출 위협 대응 및 강건성 확보` · `수단: Poisoning·Evasion·Inversion 대응·적대적 훈련·PET` · `유형: 보안기술`
- **2. 구성도 (네모 3개)**: `[학습·추론 입력]  →  [Poisoning·Evasion·Inversion]  →  [적대적 훈련·PET 방어]`
- **3. 키워드 (3개)**: `Poisoning / Evasion / Extraction / Inversion` · `FGSM` · `동형암호`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ai-adversarial-attacks" >}})

</details>

<details>
<summary><strong>03. [A] AI 프라이버시 위협: 생명주기별 이슈, 안면인식 결제, 딥페이크</strong></summary>

- **1. 정의 3어절**: `목적: 가짜 미디어 생성` · `수단: Memorization·Machine` · `유형: 위협`
- **2. 구성도 (네모 3개)**: `[수집·학습·추론 생애주기]  →  [재식별·생체·딥페이크 위협]  →  [PET·동의·통제]`
- **3. 키워드 (3개)**: `Memorization` · `Machine Unlearning` · `FAR/FRR`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ai-privacy-biometric-threats" >}})

</details>

<details>
<summary><strong>04. [A] ASN.1 Tag 인코딩과 BER/DER/CER 비교</strong></summary>

- **1. 정의 3어절**: `목적: 번호 31 이상 표현` · `수단: TLV·Long-form Tag` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[BER]  ↔  [DER]  →  [비교축: 유일성·위험·효과]`
- **3. 키워드 (3개)**: `TLV` · `Long-form Tag` · `BER/DER/CER`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/asn1-ber-der-encoding" >}})

</details>

<details>
<summary><strong>05. [A] CC(Common Criteria) 공통평가기준</strong></summary>

- **1. 정의 3어절**: `목적: 등급 부여` · `수단: 보안성을 보안기능요건과 보안보증요건` · `유형: 표준`
- **2. 구성도 (네모 3개)**: `[PP - 사용자 관점]  →  [ST - 개발자 관점]  →  [TOE - 실제 평가대상 제품/시스템]`
- **3. 키워드 (3개)**: `ISO/IEC 15408` · `SFR/SAR` · `TOE/PP/ST`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/common-criteria-cc" >}})

</details>

<details>
<summary><strong>06. [A] MCP(Model Context Protocol) 보안 취약점</strong></summary>

- **1. 정의 3어절**: `목적: 격리·승인·검증` · `수단: 표준 프로토콜 MCP` · `유형: 취약점`
- **2. 구성도 (네모 3개)**: `[Host·Client·Server·Tool]  →  [Prompt·권한·공급망 공격]  →  [격리·승인·검증]`
- **3. 키워드 (3개)**: `Host-Client-Server` · `stdio/Streamable HTTP` · `프롬프트 인젝션`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/mcp-security" >}})

</details>

<details>
<summary><strong>07. [A] OT/ICS 보안 — 파듀(Purdue) 모델과 ISA/IEC 62443</strong></summary>

- **1. 정의 3어절**: `목적: 산업제어시스템 네트워크 계층화` · `수단: 보안을 정책·시스템·컴포넌트 계층` · `유형: 아키텍처`
- **2. 구성도 (네모 3개)**: `[IT·DMZ·OT 계층]  →  [Purdue Zone·Conduit / IEC 62443]  →  [격리·산업제어 보호]`
- **3. 키워드 (3개)**: `Purdue Model` · `ISA/IEC 62443` · `Zone/Conduit`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ot-ics-security-purdue-62443" >}})

</details>

<details>
<summary><strong>08. [A] SIEM/SOAR 보안운영과 CTEM 지속적 위협노출관리</strong></summary>

- **1. 정의 3어절**: `목적: 기반 자동 대응 수행` · `수단: SIM+SEM·Correlation` · `유형: 공격`
- **2. 구성도 (네모 3개)**: `[로그·공격표면]  →  [SIEM 탐지·SOAR 대응·CTEM 검증]  →  [지속적 노출 감소]`
- **3. 키워드 (3개)**: `SIM+SEM` · `Correlation` · `Playbook`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/siem-soar-ctem" >}})

</details>

<details>
<summary><strong>09. [A] TTPs(MITRE ATT&CK)와 공격표면·측면이동</strong></summary>

- **1. 정의 3어절**: `목적: 탐지·차단·헌팅` · `수단: 공격자 행동을 전술·기법·절차` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[공격표면·초기침투]  →  [MITRE TTP·측면이동]  →  [탐지·차단·헌팅]`
- **3. 키워드 (3개)**: `MITRE ATT&CK` · `14개 전술` · `Pass-the-Hash/Ticket`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ttps-attack-surface-lateral-movement" >}})

</details>

<details>
<summary><strong>10. [A] 개인정보 보호 거버넌스 — PbD·ISO 29100/27701·PIA</strong></summary>

- **1. 정의 3어절**: `목적: 사전적정성 검토` · `수단: GDPR 제25조·제35조` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[PbD 7대 원칙 + 8대 전략]  →  [ISO/IEC 27701]  →  [사전적정성 검토]`
- **3. 키워드 (3개)**: `GDPR 제25조·제35조` · `개인정보보호법 제3조·제8조의2·제33조` · `PIMS`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/privacy-governance-pbd-pia-iso" >}})

</details>

<details>
<summary><strong>11. [A] 고성능 AI 모델(프론티어 모델)의 보안 위협</strong></summary>

- **1. 정의 3어절**: `목적: 프론티어 AI의 악용 및 자율 에이전트 통제불능 위험 완화` · `수단: Dual-use 위험평가·Red Teaming·가드레일` · `유형: 보안위협`
- **2. 구성도 (네모 3개)**: `[프론티어 AI 모델]  →  [공격자 악용 ↔ 자율행동 리스크]  →  [Red Teaming·통제]`
- **3. 키워드 (3개)**: `Dual-use Risk` · `Red Teaming` · `Guardrail`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ai-frontier-model-security-threat" >}})

</details>

<details>
<summary><strong>12. [A] 공급망 보안(SBOM)과 클라우드 네이티브 보안(CNAPP)</strong></summary>

- **1. 정의 3어절**: `목적: 공급망 보안과` · `수단: SBOM·SolarWinds` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[전통적 공급망 보안]  ↔  [클라우드 네이티브 보안]  →  [비교축: 적용범위·핵심수단]`
- **3. 키워드 (3개)**: `SBOM` · `SolarWinds/Log4Shell` · `NIST SP 800-161`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security" >}})

</details>

<details>
<summary><strong>13. [A] 랜섬웨어(RaaS), BPFdoor 백도어, 제로데이 취약점</strong></summary>

- **1. 정의 3어절**: `목적: RaaS 암호화·대응` · `수단: WannaCry·AES+RSA 하이브리드` · `유형: 취약점`
- **2. 구성도 (네모 3개)**: `[제로데이·초기침투]  →  [BPFdoor 은닉·권한확대]  →  [RaaS 암호화·대응]`
- **3. 키워드 (3개)**: `RaaS` · `WannaCry/LockBit` · `AES+RSA 하이브리드`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ransomware-bpfdoor-zeroday" >}})

</details>

<details>
<summary><strong>14. [A] 암호문 공격 4유형 및 해시함수·Rainbow Table 방어</strong></summary>

- **1. 정의 3어절**: `목적: 암호문·해시 패스워드 역산 및 Rainbow Table 공격 방어` · `수단: COA/KPA/CPA 모델 대응·Salt·Key Stretching` · `유형: 보안기법`
- **2. 구성도 (네모 3개)**: `[암호문·해시 저장값]  →  [COA·KPA·CPA·Rainbow]  →  [Salt·반복·강한 해시]`
- **3. 키워드 (3개)**: `COA/KPA/CPA/CCA` · `IND-CPA/CCA2` · `Rainbow Table`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ciphertext-attack-hash-function" >}})

</details>

<details>
<summary><strong>15. [A] 은닉·표적형 공격(워터링홀·스피어피싱·부채널·다크웹)</strong></summary>

- **1. 정의 3어절**: `목적: 물리적 신호로 비밀키 추출` · `수단: 구현의 물리적 신호` · `유형: 공격`
- **2. 구성도 (네모 3개)**: `[표적형 침투 vs 은닉형 유통]  →  [스피어피싱]  →  [다크웹/Tor]`
- **3. 키워드 (3개)**: `사회공학(Social Engineering)` · `Drive-by Download` · `타이밍/전력분석`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/covert-social-engineering-attacks" >}})

</details>

<details>
<summary><strong>16. [A] 접근통제 정책(MAC/DAC/RBAC/ABAC)과 보안운영체제(Secure OS)</strong></summary>

- **1. 정의 3어절**: `목적: 인가된 주체만 자원에 접근하도록 OS 커널 수준 통제` · `수단: MAC·DAC·RBAC·ABAC·참조모니터(Reference Monitor)` · `유형: 보안체계`
- **2. 구성도 (네모 3개)**: `[DAC]  ↔  [MAC]  →  [비교축: 통제주체·적용환경]`
- **3. 키워드 (3개)**: `Subject/Object/Permission` · `Bell-LaPadula/BiBa` · `XACML`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/access-control-secure-os" >}})

</details>

<details>
<summary><strong>17. [A] 타원곡선 암호(ECC)와 양자내성암호(QKD/PQC)</strong></summary>

- **1. 정의 3어절**: `목적: RSA 수준의 보안 제공` · `수단: Shor 알고리즘` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[QKD]  ↔  [PQC]  →  [비교축: 근거·전제·제약]`
- **3. 키워드 (3개)**: `ECDLP` · `ECDHE` · `ECDSA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ecc-pqc-quantum-cryptography" >}})

</details>

## B급 — 주 2~3회 확장 (16개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>18. [B] DDoS 공격 유형 및 방어 솔루션</strong></summary>

- **1. 정의 3어절**: `목적: 좀비 시스템이나 반사판 동원` · `수단: 트래픽` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[공격자·Bot]  →  [반사·증폭·자원고갈 트래픽]  →  [Victim·탐지·차단]`
- **3. 키워드 (3개)**: `DRDoS (IP Spoofing)` · `Slowloris` · `RUDY`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/ddos-attack-defense" >}})

</details>

<details>
<summary><strong>19. [B] ISMS·ISMS-P 관리체계와 간편인증 제도</strong></summary>

- **1. 정의 3어절**: `목적: 국내 인증제도인 ISMS와 개인정보보호` · `수단: 정보통신망법 제47조` · `유형: 제도`
- **2. 구성도 (네모 3개)**: `[일반 ISMS-P 인증]  ↔  [ISMS-P 간편인증]  →  [비교축: 대상·통제항목/심사/유효기간]`
- **3. 키워드 (3개)**: `정보통신망법 제47조` · `개인정보보호법 제32조의2` · `PDCA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/isms-isms-p-simplified" >}})

</details>

<details>
<summary><strong>20. [B] OAuth 2.0 및 SAML 싱글사인온</strong></summary>

- **1. 정의 3어절**: `목적: Resource·SSO 접근` · `수단: 이를 신원 인증` · `유형: 표준`
- **2. 구성도 (네모 3개)**: `[사용자·Client]  →  [OAuth 인가 / SAML 인증 Assertion]  →  [Resource·SSO 접근]`
- **3. 키워드 (3개)**: `Authorization Code Grant` · `ID Token (JWT)` · `SAML Assertion`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/oauth-saml" >}})

</details>

<details>
<summary><strong>21. [B] OWASP LLM Top 10 2023 아카이브, 프롬프트 인젝션 및 Model DoS</strong></summary>

- **1. 정의 3어절**: `목적: 검증·격리·Rate Limit` · `수단: LLM01~LLM10` · `유형: 공격`
- **2. 구성도 (네모 3개)**: `[사용자·외부 Context]  →  [Prompt Injection·Model DoS]  →  [검증·격리·Rate Limit]`
- **3. 키워드 (3개)**: `LLM01~LLM10` · `직접/간접 프롬프트 인젝션` · `Jailbreak`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/owasp-llm-top10-prompt-injection" >}})

</details>

<details>
<summary><strong>22. [B] PET (개인정보 보호 강화기술)</strong></summary>

- **1. 정의 3어절**: `목적: 활용·프라이버시 균형` · `수단: 동형암호·차분프라이버시` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[개인·민감 데이터]  →  [가명·DP·동형암호·합성데이터]  →  [활용·프라이버시 균형]`
- **3. 키워드 (3개)**: `동형암호(HE)` · `차분프라이버시(DP)` · `연합학습(FL)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/pet-privacy-enhancing-technology" >}})

</details>

<details>
<summary><strong>23. [B] 가명처리 기법과 개인정보 안심구역·데이터안심구역</strong></summary>

- **1. 정의 3어절**: `목적: 없도록 일부 삭제·대체` · `수단: 개인정보보호법 §28의2·재식별 금지` · `유형: 제도`
- **2. 구성도 (네모 3개)**: `[가명처리]  ↔  [익명처리]  →  [비교축: 재식별가능성·활용범위]`
- **3. 키워드 (3개)**: `개인정보보호법 §28의2·§28의4` · `재식별 금지` · `결합전문기관`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/pseudonymization-data-safe-zone" >}})

</details>

<details>
<summary><strong>24. [B] 국가 망 보안체계 N²SF</strong></summary>

- **1. 정의 3어절**: `목적: 망 보안·운영 모니터링` · `수단: 물리적 망분리 한계·차등화 보안` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[업무·데이터 중요도]  →  [등급분류·제로트러스트 통제]  →  [망 보안·운영 모니터링]`
- **3. 키워드 (3개)**: `물리적 망분리 한계` · `차등화 보안` · `위험기반 접근`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/n2sf-network-security" >}})

</details>

<details>
<summary><strong>25. [B] 네트워크 보안 장비(방화벽/IDS/IPS/VPN)와 무선랜 보안(WEP/WPA)</strong></summary>

- **1. 정의 3어절**: `목적: 4대 네트워크 보안장비와` · `수단: 동적 키 갱신` · `유형: 취약점`
- **2. 구성도 (네모 3개)**: `[IDS]  ↔  [IPS]  →  [비교축: 위치·대응]`
- **3. 키워드 (3개)**: `패킷필터링/Stateful/WAF/NGFW` · `서명기반/이상기반 IDS` · `IPsec/SSL-VPN`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/wifi-security-network-devices" >}})

</details>

<details>
<summary><strong>26. [B] 디지털 포렌식 5대 원칙</strong></summary>

- **1. 정의 3어절**: `목적: 증거물이 법정에서 증거능력을 인정받기` · `수단: 정·재·신·연·무·Chain of` · `유형: 원칙`
- **2. 구성도 (네모 3개)**: `[현장 식별·수집]  →  [무결성·연계보관·분석]  →  [재현·보고·법정 제출]`
- **3. 키워드 (3개)**: `정·재·신·연·무` · `Chain of Custody` · `쓰기 방지 장치`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/digital-forensics-principles" >}})

</details>

<details>
<summary><strong>27. [B] 디지털 포렌식 아티팩트 (Windows 아티팩트 유형)</strong></summary>

- **1. 정의 3어절**: `목적: 사용자 행위·증거 재구성` · `수단: 잔존할 수 있어 타임스탬프` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[Disk·Memory·Registry·Log]  →  [Artifact 수집·Timeline 분석]  →  [사용자 행위·증거 재구성]`
- **3. 키워드 (3개)**: `NTUSER.DAT/SAM` · `$MFT` · `Prefetch(*.pf)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/digital-forensics-artifact" >}})

</details>

<details>
<summary><strong>28. [B] 스푸핑(Spoofing) 공격: ARP/IP/DNS</strong></summary>

- **1. 정의 3어절**: `목적: 프로토콜의 인증 부재 악용` · `수단: ARP Reply 조작·IP 출발지 위조` · `유형: 공격`
- **2. 구성도 (네모 3개)**: `[ARP 스푸핑 기반 MITM 구성]  →  [ARP요청]  →  [가짜 ARP Reply]`
- **3. 키워드 (3개)**: `ARP Reply 조작` · `IP 출발지 위조` · `DNS 캐시 포이즈닝`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/spoofing-attack" >}})

</details>

<details>
<summary><strong>29. [B] 웹 취약점 표준 가이드라인 OWASP Top 10</strong></summary>

- **1. 정의 3어절**: `목적: 단계에서 비정상 입력 통제` · `수단: OWASP Top·SQL Injection` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[웹 입력·인증·권한]  →  [OWASP 취약점·공격]  →  [Secure Coding·WAF·검증]`
- **3. 키워드 (3개)**: `OWASP Top 10:2025` · `SQL Injection` · `XSS`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/owasp-top10-security" >}})

</details>

<details>
<summary><strong>30. [B] 전자봉투(Digital Envelope) 및 이중서명(Dual Signature)</strong></summary>

- **1. 정의 3어절**: `목적: 안전한 키 배송 결합` · `수단: 세션키를 수신자 공개키` · `유형: 프로토콜`
- **2. 구성도 (네모 3개)**: `[원문·세션키·다이제스트]  →  [전자봉투·이중서명]  →  [기밀성·무결성·부인방지]`
- **3. 키워드 (3개)**: `하이브리드 암호화` · `세션키` · `공개키 암호화`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/digital-envelope-dual-signature" >}})

</details>

<details>
<summary><strong>31. [B] 정보보안 3대 목적과 위협 공격 (CIA 트라이어드)</strong></summary>

- **1. 정의 3어절**: `목적: 접근·사용·폭로·수정 보호` · `수단: 기밀성·무결성` · `유형: 활동`
- **2. 구성도 (네모 3개)**: `[기밀성 C]  ↔  [무결성 I]  ↔  [가용성 A]`
- **3. 키워드 (3개)**: `기밀성` · `무결성` · `가용성`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/information-security-cia-goals" >}})

</details>

<details>
<summary><strong>32. [B] 정보보호 컴플라이언스</strong></summary>

- **1. 정의 3어절**: `목적: 정책을 충족하도록 통제 수립·운영·검증` · `수단: 과징금·ISMS-P` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[거버넌스]  →  [기술적통제]  →  [교육·문화]`
- **3. 키워드 (3개)**: `과징금(매출액 3%)` · `ISMS-P` · `GDPR/CCPA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/info-security-compliance" >}})

</details>

<details>
<summary><strong>33. [B] 제로 트러스트 보안 모델 및 ZTNA</strong></summary>

- **1. 정의 3어절**: `목적: 0으로 단계적 전환 추진` · `수단: SP 800-207과 SDP/ZTNA` · `유형: 아키텍처`
- **2. 구성도 (네모 3개)**: `[사용자·기기·요청]  →  [PE·PA·PEP 지속검증]  →  [최소권한·세션 통제]`
- **3. 키워드 (3개)**: `NIST SP 800-207(PE/PA/PEP)` · `CISA 성숙도 2.0(5기둥·4단계)` · `SDP/ZTNA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/zero-trust-architecture" >}})

</details>

## C급 — 시험 직전 확인 (18개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>34. [C] APEC CBPR (국경 간 프라이버시 규칙)</strong></summary>

- **1. 정의 3어절**: `목적: 활성화와 안전한 개인정보 국외이전` · `수단: APEC CBPR·프라이버시 9원칙` · `유형: 제도`
- **2. 구성도 (네모 3개)**: `[기업 자율신청]  →  [APEC 프라이버시 기준 검증]  →  [CBPR 인증·국경간 이전]`
- **3. 키워드 (3개)**: `APEC CBPR` · `프라이버시 9원칙` · `개인정보 국외이전`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/apec-cbpr-cross-border-privacy" >}})

</details>

<details>
<summary><strong>35. [C] API 보안과 AIoT 보안</strong></summary>

- **1. 정의 3어절**: `목적: API 보안과` · `수단: 클라우드·MSA 전환` · `유형: 위협`
- **2. 구성도 (네모 3개)**: `[API 보안]  ↔  [AIoT 보안]  →  [비교축: 위협대상·대응축]`
- **3. 키워드 (3개)**: `OWASP API Security Top 10` · `BOLA/BFLA` · `API Gateway`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/api-aiot-security" >}})

</details>

<details>
<summary><strong>36. [C] DRM(디지털저작권관리)과 DLP(데이터유출방지)</strong></summary>

- **1. 정의 3어절**: `목적: 비인가 외부 유출 감시·차단` · `수단: 콘텐츠 패키저/라이선스서버·워터마킹` · `유형: 관리체계`
- **2. 구성도 (네모 3개)**: `[DRM]  ↔  [DLP]  →  [비교축: 보호대상·접근방식·적용사례]`
- **3. 키워드 (3개)**: `콘텐츠 패키저/라이선스서버` · `워터마킹` · `네트워크·엔드포인트·스토리지·클라우드 DLP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/drm-dlp-content-protection" >}})

</details>

<details>
<summary><strong>37. [C] FDS(이상금융거래탐지시스템)</strong></summary>

- **1. 정의 3어절**: `목적: 모니터링화면` · `수단: 이상 금융거래를 실시간` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[데이터 수집 계층]  →  [대응 계층]  →  [모니터링화면]`
- **3. 키워드 (3개)**: `전자금융거래법 제21조` · `전자금융감독규정·FDS 운영 가이드라인` · `위험 점수(Risk Score)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/fds-fraud-detection-system" >}})

</details>

<details>
<summary><strong>38. [C] PKI 및 전자서명 메커니즘</strong></summary>

- **1. 정의 3어절**: `목적: 암호로 송신처 인증·무결성 실현` · `수단: 해시·비대칭키 암호` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[원문·개인키]  →  [Hash·전자서명·인증서]  →  [공개키 검증·부인방지]`
- **3. 키워드 (3개)**: `CA / RA` · `X.509 인증서` · `CRL vs OCSP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/pki-digital-signature" >}})

</details>

<details>
<summary><strong>39. [C] TPM (Trusted Platform Module)</strong></summary>

- **1. 정의 3어절**: `목적: 기반 신뢰 근간 제공` · `수단: TPM 2.0·Root of Trust` · `유형: 표준`
- **2. 구성도 (네모 3개)**: `[전원 ON]  →  [OS 로더 검증]  →  [PCR 일치 시 디스크 키 해제]`
- **3. 키워드 (3개)**: `TPM 2.0` · `Root of Trust` · `EK/SRK`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/tpm-hardware-root-of-trust" >}})

</details>

<details>
<summary><strong>40. [C] 국가정보원 보안성 검토 제도</strong></summary>

- **1. 정의 3어절**: `목적: 구축 후 이행확인` · `수단: 보안성 검토·국가정보보안 기본지침` · `유형: 제도`
- **2. 구성도 (네모 3개)**: `[사업계획·보안대책 수립]  →  [국정원·상급기관 검토]  →  [구축 후 이행확인]`
- **3. 키워드 (3개)**: `보안성 검토` · `국가정보보안 기본지침` · `사전 보안대책`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/nis-security-review" >}})

</details>

<details>
<summary><strong>41. [C] 대칭키 및 비대칭키 암호화 알고리즘</strong></summary>

- **1. 정의 3어절**: `목적: 공개키·개인키 쌍 사용` · `수단: 블록/스트림 암호·AES` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[송신측]  →  [임시 세션키]  →  [수신측]`
- **3. 키워드 (3개)**: `블록/스트림 암호` · `AES` · `RSA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/symmetric-asymmetric-key" >}})

</details>

<details>
<summary><strong>42. [C] 만리장성 모델 (Chinese Wall / Brewer-Nash Model)</strong></summary>

- **1. 정의 3어절**: `목적: 경쟁 B은행 접근 즉시 차단` · `수단: 접근 권한을 동적` · `유형: 모델`
- **2. 구성도 (네모 3개)**: `[COI 클래스]  →  [A은행 접근 허용]  →  [경쟁 B은행 접근 즉시 차단]`
- **3. 키워드 (3개)**: `만리장성 모델(Chinese Wall)` · `Brewer-Nash` · `이해상충 클래스(COI)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/chinese-wall-brewer-nash-model" >}})

</details>

<details>
<summary><strong>43. [C] 무자각 지속인증</strong></summary>

- **1. 정의 3어절**: `목적: 사용자 개입 없이 세션 중 신원을 실시간 지속 검증` · `수단: 행동생체인식·컨텍스트 기반 Trust Score 평가` · `유형: 인증기술`
- **2. 구성도 (네모 3개)**: `[데이터수집]  →  [실시간 분석]  →  [대응]`
- **3. 키워드 (3개)**: `Trust Score` · `행동생체인식` · `UEBA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/continuous-authentication" >}})

</details>

<details>
<summary><strong>44. [C] 비인간 신원(NHI, Non-Human Identities) 보안 취약점</strong></summary>

- **1. 정의 3어절**: `목적: API키·토큰 등 비인간 신원 탈취 및 권한 남용 방지` · `수단: Shadow NHI 식별·단기 자격증명·자동 순환/폐기` · `유형: 보안체계`
- **2. 구성도 (네모 3개)**: `[NHI 생명주기와 취약점 발생 지점]  →  [사용]  →  [폐기]`
- **3. 키워드 (3개)**: `Shadow NHI` · `Over-privilege` · `Secret Hardcoding`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/non-human-identity" >}})

</details>

<details>
<summary><strong>45. [C] 샌드박스(Sandbox)와 화이트박스(Whitebox)</strong></summary>

- **1. 정의 3어절**: `목적: 환경에서 암호 키 보호` · `수단: 내부 구조·소스코드` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[샌드박스]  ↔  [화이트박스]  →  [비교축: 목적/전제]`
- **3. 키워드 (3개)**: `격리 실행(Isolation)` · `동적 악성코드 분석` · `Anti-Sandbox`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/sandbox-and-whitebox" >}})

</details>

<details>
<summary><strong>46. [C] 생체인증 표준 FIDO 2.0 및 패스워드리스</strong></summary>

- **1. 정의 3어절**: `목적: 서버 검증·Passwordless` · `수단: 비대칭키 기반 전자서명` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[사용자 생체·PIN]  →  [Authenticator·WebAuthn 공개키]  →  [서버 검증·Passwordless]`
- **3. 키워드 (3개)**: `WebAuthn` · `CTAP1/CTAP2` · `UAF vs U2F`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/fido-passwordless" >}})

</details>

<details>
<summary><strong>47. [C] 안티드론 시스템 프레임워크 (TTAK.KO-10.1460)</strong></summary>

- **1. 정의 3어절**: `목적: 국가 중요시설과 사생활을 보호하기` · `수단: 탐지·추적·식별·대응` · `유형: 표준`
- **2. 구성도 (네모 3개)**: `[불법·위협 드론]  →  [탐지·추적·식별·C2]  →  [재밍·포획·무력화]`
- **3. 키워드 (3개)**: `UAV` · `TTA표준` · `레이다/RF/열화상`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/anti-drone-system" >}})

</details>

<details>
<summary><strong>48. [C] 영지식 증명 (ZKP, Zero-Knowledge Proof)</strong></summary>

- **1. 정의 3어절**: `목적: 완전성·건전성·영지식성` · `수단: 영지식 증명·zk-SNARK` · `유형: 프로토콜`
- **2. 구성도 (네모 3개)**: `[증명자·비밀 Witness]  →  [상호작용·Commit/Challenge]  →  [완전성·건전성·영지식성]`
- **3. 키워드 (3개)**: `영지식 증명(ZKP)` · `완전성·건전성·영지식성` · `zk-SNARK`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/zero-knowledge-proof-zkp" >}})

</details>

<details>
<summary><strong>49. [C] 전송계층 보안 프로토콜: SSL/TLS·IPSec·VPN</strong></summary>

- **1. 정의 3어절**: `목적: 네트워크계층에서 AH 보장` · `수단: 네트워크계층에서 AH·ESP` · `유형: 프로토콜`
- **2. 구성도 (네모 3개)**: `[보호 대상·계층]  →  [TLS / IPSec·VPN 터널]  →  [기밀성·무결성·인증]`
- **3. 키워드 (3개)**: `TLS Handshake(2-RTT/1-RTT)` · `Pre-Master/Master Secret` · `AH/ESP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/transport-layer-security-ssl-ipsec-vpn" >}})

</details>

<details>
<summary><strong>50. [C] 크리덴셜 스터핑(Credential Stuffing)과 큐싱(Qshing)</strong></summary>

- **1. 정의 3어절**: `목적: 자동 대입해 계정 탈취` · `수단: 크리덴셜 스터핑·비밀번호 재사용` · `유형: 공격`
- **2. 구성도 (네모 3개)**: `[브루트포스]  ↔  [크리덴셜 스터핑]  →  [비교축: 방식]`
- **3. 키워드 (3개)**: `크리덴셜 스터핑` · `비밀번호 재사용` · `브루트포스 비교`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/credential-stuffing-qshing" >}})

</details>

<details>
<summary><strong>51. [C] 해시 자료구조 — 해시함수 종류 및 충돌·오버플로우 해결기법</strong></summary>

- **1. 정의 3어절**: `목적: 충돌·오버플로우 해결` · `수단: 탐색키를 해시함수` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[Key·Hash 함수]  →  [Chaining·Open Addressing]  →  [충돌·오버플로우 해결]`
- **3. 키워드 (3개)**: `해시함수(나머지/제곱/폴딩법)` · `버킷/슬롯/동거자` · `체이닝`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/06_InfoSecurity/hash-collision-resolution" >}})

</details>
