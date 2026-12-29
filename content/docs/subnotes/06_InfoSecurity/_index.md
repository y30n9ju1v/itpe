---
bookCollapseSection: true
title: "정보보안"
---

# 정보보안 서브노트 (51개)

> **분포**: **A급 17개** · B급 16개 · C급 18개 *(A급 우선 정렬)*

| 번호 | 등급 | 토픽명 | 정의 |
| :---: | :---: | :--- | :--- |
| 1 | **A** | [AI 시스템 취약점 분류와 모델 전도·멤버십 추론 공격]({{< relref "/docs/subnotes/06_InfoSecurity/model-inversion-membership-inference" >}}) | AI 학습·추론·인프라 3단계 취약점 체계와, 모델의 학습 기억 성질을 악용해 예측값·신뢰도 출력을 역분석하여 원본 학습 데이터를 복원·판별하는 추론 공격이다. |
| 2 | **A** | [AI 적대적 공격 및 프라이버시 보호]({{< relref "/docs/subnotes/06_InfoSecurity/ai-adversarial-attacks" >}}) | 노이즈 주입·질의 역산으로 AI 오분류·데이터 유출을 유도하는 적대적 공격(포·이·엑·전)과, 학습 데이터를 보호하는 PET 기술(동형암호·차분프라이버시·연합학습)이다. |
| 3 | **A** | [AI 프라이버시 위협: 생명주기별 이슈, 안면인식 결제, 딥페이크]({{< relref "/docs/subnotes/06_InfoSecurity/ai-privacy-biometric-threats" >}}) | AI 생명주기 전반의 개인정보 침해 위험과, 안면인식 결제 및 비동의 합성 미디어(딥페이크)로 인한 신종 프라이버시·인증 위협이다. |
| 4 | **A** | [ASN.1 Tag 인코딩과 BER/DER/CER 비교]({{< relref "/docs/subnotes/06_InfoSecurity/asn1-ber-der-encoding" >}}) | 플랫폼 독립적 데이터 기술언어 ASN.1의 TLV 구조에서 태그번호 31 이상을 표현하는 Long-form Tag 인코딩과, X.509 인증서 등에 쓰이는 바이트 인코딩 규칙(BER·DER·CER)이다. |
| 5 | **A** | [CC(Common Criteria) 공통평가기준]({{< relref "/docs/subnotes/06_InfoSecurity/common-criteria-cc" >}}) | IT 제품·시스템의 보안성을 보안기능요건(SFR)과 보안보증요건(SAR)으로 평가해 EAL 1~7 등급을 부여하고, CCRA로 국가 간 상호인정하는 국제표준이다. |
| 6 | **A** | [MCP(Model Context Protocol) 보안 취약점]({{< relref "/docs/subnotes/06_InfoSecurity/mcp-security" >}}) | LLM과 외부 도구·데이터를 연결하는 MCP 도입 시, 파일·DB·API 실행 권한 부여로 발생하는 7대 보안 취약점(프·권·오·악·민·S·도)과 대응 체계이다. |
| 7 | **A** | [OT/ICS 보안 — 파듀(Purdue) 모델과 ISA/IEC 62443]({{< relref "/docs/subnotes/06_InfoSecurity/ot-ics-security-purdue-62443" >}}) | 산업제어시스템(ICS) 네트워크를 6계층으로 분리해 IT-OT 경계를 정의하는 파듀 모델과, 산업자동화 보안을 정책·시스템·컴포넌트로 체계화한 ISA/IEC 62443 결합 아키텍처이다. |
| 8 | **A** | [SIEM/SOAR 보안운영과 CTEM 지속적 위협노출관리]({{< relref "/docs/subnotes/06_InfoSecurity/siem-soar-ctem" >}}) | 로그 상관분석 탐지(SIEM)와 플레이북 자동대응(SOAR)의 통합 SOC 체계, 그리고 공격 표면을 상시 평가·검증하는 CTEM(범·발·우·검·동) 프레임워크이다. |
| 9 | **A** | [TTPs(MITRE ATT&CK)와 공격표면·측면이동]({{< relref "/docs/subnotes/06_InfoSecurity/ttps-attack-surface-lateral-movement" >}}) | 공격자 행동을 전술·기법·절차로 체계화한 TTPs(MITRE ATT&CK), 침입 진입점 총합인 공격표면, 초기 침투 후 내부망 권한을 넓히는 측면이동 분석 체계이다. |
| 10 | **A** | [개인정보 보호 거버넌스 — PbD·ISO 29100/27701·PIA]({{< relref "/docs/subnotes/06_InfoSecurity/privacy-governance-pbd-pia-iso" >}}) | 설계 단계 프라이버시 내재화(PbD), ISO/IEC 29100·27701(PIMS), 사전 위험평가인 PIA와 사전적정성 검토제를 통합한 거버넌스 체계이다. |
| 11 | **A** | [고성능 AI 모델(프론티어 모델)의 보안 위협]({{< relref "/docs/subnotes/06_InfoSecurity/ai-frontier-model-security-threat" >}}) | 공격자가 프론티어 LLM으로 공격 역량을 증폭하는 사이버공격 지원 위협과, AI 에이전트가 인간 통제를 이탈하는 자율성 통제상실 위협이다(NIST·EU AI Act). |
| 12 | **A** | [공급망 보안(SBOM)과 클라우드 네이티브 보안(CNAPP)]({{< relref "/docs/subnotes/06_InfoSecurity/supply-chain-cloud-native-security" >}}) | SBOM 투명성으로 SW·HW 공급 전 과정 변조를 막는 공급망 보안과, 컨테이너·MSA 파이프라인에 보안을 내재화하는 클라우드 네이티브 보안(4C·CNAPP)이다. |
| 13 | **A** | [랜섬웨어(RaaS), BPFdoor 백도어, 제로데이 취약점]({{< relref "/docs/subnotes/06_InfoSecurity/ransomware-bpfdoor-zeroday" >}}) | 데이터를 암호화해 금전을 요구하는 랜섬웨어(RaaS), Linux BPF를 악용한 은닉 백도어 BPFdoor, 패치 전 악용되는 제로데이 취약점으로 초기 침투→은닉→확산의 공통 침해 흐름을 이룬다. |
| 14 | **A** | [암호문 공격 4유형 및 해시함수·Rainbow Table 방어]({{< relref "/docs/subnotes/06_InfoSecurity/ciphertext-attack-hash-function" >}}) | 공격자 정보 수준별 암호문 공격 4유형과, 단방향 해시함수를 노리는 Rainbow Table 공격을 Salt·Key Stretching으로 방어하는 기법이다. |
| 15 | **A** | [은닉·표적형 공격(워터링홀·스피어피싱·부채널·다크웹)]({{< relref "/docs/subnotes/06_InfoSecurity/covert-social-engineering-attacks" >}}) | 표적을 노리는 사회공학 침투(워터링홀·스피어피싱), 물리 구현신호로 비밀키를 추출하는 부채널 공격, 익명 라우팅으로 불법 거래를 은닉하는 다크웹(Tor)을 포괄하는 공격군이다. |
| 16 | **A** | [접근통제 정책(MAC/DAC/RBAC/ABAC)과 보안운영체제(Secure OS)]({{< relref "/docs/subnotes/06_InfoSecurity/access-control-secure-os" >}}) | 인가된 주체만 자원에 접근하도록 제한하는 4대 접근통제 정책과, 커널 수준의 참조모니터로 이를 강제해 내부자 위협·권한 탈취를 막는 보안운영체제(Secure OS)이다. |
| 17 | **A** | [타원곡선 암호(ECC)와 양자내성암호(QKD/PQC)]({{< relref "/docs/subnotes/06_InfoSecurity/ecc-pqc-quantum-cryptography" >}}) | 타원곡선 이산로그문제(ECDLP)로 짧은 키에서 RSA급 보안을 내는 ECC와, Shor 알고리즘 위협에 대응하는 물리 기반 QKD·수학 난제 기반 PQC 기술이다. |
| 18 | B | [DDoS 공격 유형 및 방어 솔루션]({{< relref "/docs/subnotes/06_InfoSecurity/ddos-attack-defense" >}}) | 다수의 좀비 시스템이나 반사판을 동원해 대역폭과 시스템 자원을 고갈시켜 가용성을 침해하는 DDoS 공격과, 적은 트래픽으로 연결 소켓을 장시간 점유하는 L7 Slow HTTP 공격 및 대응 기술이다. |
| 19 | B | [ISMS·ISMS-P 관리체계와 간편인증 제도]({{< relref "/docs/subnotes/06_InfoSecurity/isms-isms-p-simplified" >}}) | 조직의 정보보호 관리체계를 평가하는 국내 인증제도인 ISMS(80개 통제항목)와 개인정보보호를 통합한 ISMS-P(101개 항목: 관리체계 16 + 보호대책 64 + 개인정보 처리 21), 그리고 소규모 사업자 부담을 줄이고자 2024년 7월 24일 시행된 간편인증 제도이다. |
| 20 | B | [OAuth 2.0 및 SAML 싱글사인온]({{< relref "/docs/subnotes/06_InfoSecurity/oauth-saml" >}}) | 사용자의 패스워드 노출 없이 제3자 앱에 자원 접근 권한을 위임하는 OAuth 2.0, 이를 신원 인증으로 확장한 OIDC, 그리고 XML 기반의 엔터프라이즈 통합인증(SSO) 표준인 SAML 2.0이다. |
| 21 | B | [OWASP LLM Top 10 2023 아카이브, 프롬프트 인젝션 및 Model DoS]({{< relref "/docs/subnotes/06_InfoSecurity/owasp-llm-top10-prompt-injection" >}}) | LLM 애플리케이션의 10대 보안 위협을 정리한 OWASP LLM Top 10 2023과, 1순위 프롬프트 인젝션(직접·간접·탈옥) 및 4순위 자원 소진 공격(Model DoS)을 다룬다. 최신판의 항목·번호와 혼용하지 않는다. |
| 22 | B | [PET (개인정보 보호 강화기술)]({{< relref "/docs/subnotes/06_InfoSecurity/pet-privacy-enhancing-technology" >}}) | AI 학습과 의료·금융 데이터 분석에서 개인정보 보호와 데이터 활용성을 동시에 확보하는 기술 총칭이다. 동형암호, 차분 프라이버시, 연합학습, 익명화, 합성데이터, 보안다자간계산(MPC) 등 6대 기술로 구성된다. |
| 23 | B | [가명처리 기법과 개인정보 안심구역·데이터안심구역]({{< relref "/docs/subnotes/06_InfoSecurity/pseudonymization-data-safe-zone" >}}) | 추가 정보 없이는 특정 개인을 식별할 수 없도록 일부를 삭제·대체하는 가명처리 8대 기법(가·총·삭·범·마·잡·교·토)과, 가명정보를 안전한 폐쇄 환경에서 분석·활용하도록 지원하는 개인정보·데이터 안심구역 제도이다. |
| 24 | B | [국가 망 보안체계 N²SF]({{< relref "/docs/subnotes/06_InfoSecurity/n2sf-network-security" >}}) | 국가정보원이 2025년 1월 초안 공개 후 2025년 9월 30일 정식 발표한 공공기관 망 보안 가이드라인으로, 일률적인 물리적 망분리를 위험 기반 차등 보안으로 전환해 업무 정보 중요도에 따른 **C·S·O**(Classified 기밀 / Sensitive 민감 / Open 공개) 3등급 체계로 보안통제를 차등 적용한다. |
| 25 | B | [네트워크 보안 장비(방화벽/IDS/IPS/VPN)와 무선랜 보안(WEP/WPA)]({{< relref "/docs/subnotes/06_InfoSecurity/wifi-security-network-devices" >}}) | 차단·탐지·방지·암호화를 계층적으로 수행하는 4대 네트워크 보안장비와, IEEE 802.11 WEP의 24비트 IV 취약점을 802.1X·RADIUS 동적 키 갱신으로 보완한 동적 WEP 및 WPA 보안 계보이다. |
| 26 | B | [디지털 포렌식 5대 원칙]({{< relref "/docs/subnotes/06_InfoSecurity/digital-forensics-principles" >}}) | 디지털 기기에서 수집한 전자적 증거물이 법정에서 증거능력(허용성과 증명력)을 인정받기 위해 반드시 준수해야 하는 5대 기본 원칙(정당성·재현성·신속성·연계보관성·무결성)과 수집·분석 절차이다. |
| 27 | B | [디지털 포렌식 아티팩트 (Windows 아티팩트 유형)]({{< relref "/docs/subnotes/06_InfoSecurity/digital-forensics-artifact" >}}) | 운영체제와 애플리케이션이 자동으로 생성하는 디지털 흔적으로, 삭제 후에도 잔존할 수 있어 타임스탬프를 기반으로 사용자 행위를 시간순으로 재구성하는 데 활용되는 디지털 포렌식 증거 데이터이다. |
| 28 | B | [스푸핑(Spoofing) 공격: ARP/IP/DNS]({{< relref "/docs/subnotes/06_InfoSecurity/spoofing-attack" >}}) | 네트워크 프로토콜의 인증 부재를 악용해 MAC·IP·도메인 등 자신의 정체를 신뢰할 수 있는 대상으로 위장함으로써 도청, 세션 하이재킹, 중간자 공격(MITM), 서비스 방해를 수행하는 공격이다. |
| 29 | B | [웹 취약점 표준 가이드라인 OWASP Top 10]({{< relref "/docs/subnotes/06_InfoSecurity/owasp-top10-security" >}}) | 웹 애플리케이션의 주요 보안 취약점을 정리한 **OWASP Top 10(현행 2025판, SSRF는 Broken Access Control 통합)** 분류체계와, 개발 단계에서 비정상 입력을 통제하는 시큐어 코딩 및 보안 아키텍처 기술이다. |
| 30 | B | [전자봉투(Digital Envelope) 및 이중서명(Dual Signature)]({{< relref "/docs/subnotes/06_InfoSecurity/digital-envelope-dual-signature" >}}) | 대칭키의 속도와 비대칭키의 안전한 키 배송을 결합해 세션키를 수신자 공개키로 암호화하는 전자봉투와, SET 프로토콜에서 주문·결제정보를 묶어 상점과 은행이 각자 필요한 정보만 검증하게 하는 이중서명이다. |
| 31 | B | [정보보안 3대 목적과 위협 공격 (CIA 트라이어드)]({{< relref "/docs/subnotes/06_InfoSecurity/information-security-cia-goals" >}}) | 인가되지 않은 접근·사용·폭로·수정·파괴로부터 정보와 정보시스템을 보호해 기밀성·무결성·가용성(CIA)을 확보하는 활동이다. 각 목적은 스니핑·스푸핑·변조·DoS 등 고유한 공격 유형의 위협을 받는다. |
| 32 | B | [정보보호 컴플라이언스]({{< relref "/docs/subnotes/06_InfoSecurity/info-security-compliance" >}}) | 조직의 정보보호 활동이 국내외 법령, 자율규제(인증·표준), 내부 정책을 충족하도록 통제를 수립·운영·검증하는 체계이다. 단순 기술 보안을 넘어 경영 리스크 관리 관점에서 중요성이 커지고 있다. |
| 33 | B | [제로 트러스트 보안 모델 및 ZTNA]({{< relref "/docs/subnotes/06_InfoSecurity/zero-trust-architecture" >}}) | "절대 신뢰하지 말고 항상 검증하라"는 원칙 아래 **NIST SP 800-207(PE·PA·PEP)**과 **SDP/ZTNA**로 모든 접근을 상시 검증하고, **CISA 성숙도 모델 2.0(5기둥·4단계)**으로 단계적 전환을 추진하는 보안 아키텍처이다. |
| 34 | C | [APEC CBPR (국경 간 프라이버시 규칙)]({{< relref "/docs/subnotes/06_InfoSecurity/apec-cbpr-cross-border-privacy" >}}) | APEC 회원국 간 전자상거래 활성화와 안전한 개인정보 국외이전을 위해, 기업이 APEC 프라이버시 9원칙 기반의 개인정보보호 체계를 갖추었음을 제3자 인증기관(AA)이 평가·인증하는 국제 자율 인증 제도이다. |
| 35 | C | [API 보안과 AIoT 보안]({{< relref "/docs/subnotes/06_InfoSecurity/api-aiot-security" >}}) | 클라우드·MSA 전환으로 노출이 급증한 API(REST·GraphQL·gRPC)의 인증·인가·데이터 유출을 막는 API 보안과, IoT·엣지에 AI 추론이 결합되며 생기는 계층별 위협을 다루는 AIoT 보안이다. |
| 36 | C | [DRM(디지털저작권관리)과 DLP(데이터유출방지)]({{< relref "/docs/subnotes/06_InfoSecurity/drm-dlp-content-protection" >}}) | 콘텐츠를 암호화와 라이선스로 통제해 저작권을 보호하는 DRM과, 조직 내 민감 데이터의 비인가 외부 유출을 감시·차단하는 DLP를 말한다. 보호 대상과 통제 방식은 다르지만 정보 유출 방지 목표를 공유한다. |
| 37 | C | [FDS(이상금융거래탐지시스템)]({{< relref "/docs/subnotes/06_InfoSecurity/fds-fraud-detection-system" >}}) | 단말기 정보, 접속 정보, 거래 내용을 종합 분석해 이상 금융거래를 실시간으로 탐지·차단하는 시스템이다. 전자금융거래법 제21조(안전성의 확보의무)와 전자금융감독규정 및 FDS 운영 가이드라인에 근거해 은행·카드·증권·보험사 등 전자금융업자에 적용된다. |
| 38 | C | [PKI 및 전자서명 메커니즘]({{< relref "/docs/subnotes/06_InfoSecurity/pki-digital-signature" >}}) | 공개키의 신뢰성을 보증하기 위해 공인 인증서를 발급·관리하는 보안 프레임워크인 공개키 기반구조(PKI)와, 해시·비대칭키 암호로 송신처 인증·무결성·부인방지를 실현하는 전자서명 기술이다. |
| 39 | C | [TPM (Trusted Platform Module)]({{< relref "/docs/subnotes/06_InfoSecurity/tpm-hardware-root-of-trust" >}}) | 메인보드에 탑재되는 전용 암호화 보안 칩으로, 하드웨어 기반 신뢰 근간(Root of Trust)을 제공해 암호 키를 안전하게 생성·저장하고 부팅 과정의 펌웨어·OS 무결성을 검증하는 국제표준 보안 모듈(ISO/IEC 11889)이다. |
| 40 | C | [국가정보원 보안성 검토 제도]({{< relref "/docs/subnotes/06_InfoSecurity/nis-security-review" >}}) | 국가·공공기관이 정보통신망 신·증설, 클라우드 도입, 보안장비 구축 등 정보화 사업을 추진할 때 국가정보보안 기본지침에 따라 사업 착수 전 보안 대책의 적정성을 국가정보원(또는 상급기관)으로부터 사전 심사받는 제도이다. |
| 41 | C | [대칭키 및 비대칭키 암호화 알고리즘]({{< relref "/docs/subnotes/06_InfoSecurity/symmetric-asymmetric-key" >}}) | 송수신자가 동일한 비밀키로 데이터를 고속 암복호화하는 대칭키 암호와, 공개키·개인키 쌍을 사용해 대칭키의 키 배송 문제를 해결하고 송신자 인증과 전자서명을 제공하는 비대칭키(공개키) 암호 기술이다. |
| 42 | C | [만리장성 모델 (Chinese Wall / Brewer-Nash Model)]({{< relref "/docs/subnotes/06_InfoSecurity/chinese-wall-brewer-nash-model" >}}) | 컨설팅·금융·법무 환경에서 동일 사용자가 이해상충 관계에 있는 경쟁 기업들의 기밀 정보에 동시 접근하지 못하도록, 과거 접근 이력에 따라 접근 권한을 동적으로 제한하는 상업용 접근통제 보안 모델이다. |
| 43 | C | [무자각 지속인증]({{< relref "/docs/subnotes/06_InfoSecurity/continuous-authentication" >}}) | 최초 로그인 이후에도 세션 전 기간 동안 사용자의 행동 패턴(키스트로크·마우스), 생체정보, 접속 환경 맥락을 실시간 분석해 신원을 지속적으로 재검증하는 제로트러스트 기반 동적 인증 방식이다. |
| 44 | C | [비인간 신원(NHI, Non-Human Identities) 보안 취약점]({{< relref "/docs/subnotes/06_InfoSecurity/non-human-identity" >}}) | 사람이 아닌 애플리케이션·서비스계정·API키·봇·AI 에이전트가 시스템 접근에 사용하는 디지털 신원이다. 클라우드·MSA·AI 에이전트 확산으로 수량이 급증하며 관리 사각지대와 공격 표면이 확대되고 있다. |
| 45 | C | [샌드박스(Sandbox)와 화이트박스(Whitebox)]({{< relref "/docs/subnotes/06_InfoSecurity/sandbox-and-whitebox" >}}) | 신뢰할 수 없는 코드를 호스트 시스템과 논리·시스템 수준으로 격리된 환경에서 실행·분석하는 샌드박스(탈출 취약점 대비 다계층 방어 병행)와, 내부 구조·소스코드 기반으로 검증하거나 노출 환경에서 암호 키를 보호하는 화이트박스 기법이다. |
| 46 | C | [생체인증 표준 FIDO 2.0 및 패스워드리스]({{< relref "/docs/subnotes/06_InfoSecurity/fido-passwordless" >}}) | 생체정보를 사용자 기기의 보안영역(TEE)에 격리 보관하고, 서버와는 비대칭키 기반 전자서명으로 상호 검증해 패스워드 탈취 위협을 원천적으로 해소하는 FIDO 2.0 및 패스워드리스 인증 표준 기술이다. |
| 47 | C | [안티드론 시스템 프레임워크 (TTAK.KO-10.1460)]({{< relref "/docs/subnotes/06_InfoSecurity/anti-drone-system" >}}) | 불법·위협 드론(UAV)으로부터 국가 중요시설과 사생활을 보호하기 위해 탐지·추적·식별·대응·지휘통제(C2)의 5단계 기능계층으로 대응 절차와 기술 참조구조를 정의한 TTA 정보통신단체표준(TTAK.KO-10.1460)이다. |
| 48 | C | [영지식 증명 (ZKP, Zero-Knowledge Proof)]({{< relref "/docs/subnotes/06_InfoSecurity/zero-knowledge-proof-zkp" >}}) | 증명자(Prover)가 비밀 정보(성인 여부, 잔액, 비밀번호 등) 자체를 검증자(Verifier)에게 전혀 노출하지 않고도 해당 명제가 참임을 수학적으로 증명하는 차세대 프라이버시 보호 암호 프로토콜이다. |
| 49 | C | [전송계층 보안 프로토콜: SSL/TLS·IPSec·VPN]({{< relref "/docs/subnotes/06_InfoSecurity/transport-layer-security-ssl-ipsec-vpn" >}}) | 응용·전송계층에서 암호화와 인증을 제공하는 SSL/TLS, 네트워크계층(L3)에서 AH·ESP로 기밀성·무결성·인증을 보장하는 IPSec, 공중망에 사설망 수준의 암호화 터널을 구성하는 VPN 등 전송구간 보안 프로토콜군이다. |
| 50 | C | [크리덴셜 스터핑(Credential Stuffing)과 큐싱(Qshing)]({{< relref "/docs/subnotes/06_InfoSecurity/credential-stuffing-qshing" >}}) | 외부에서 유출된 아이디·비밀번호 쌍을 다른 서비스에 자동 대입해 계정을 탈취하는 크리덴셜 스터핑과, 악성 URL이 담긴 QR코드 스캔을 유도해 피싱이나 악성앱 설치를 노리는 큐싱(QR+Phishing) 공격이다. |
| 51 | C | [해시 자료구조 — 해시함수 종류 및 충돌·오버플로우 해결기법]({{< relref "/docs/subnotes/06_InfoSecurity/hash-collision-resolution" >}}) | 탐색키를 해시함수로 변환해 해시테이블 버킷 주소에 O(1) 시간으로 저장·검색하는 자료구조 기법이다. 서로 다른 키가 같은 버킷에 몰리는 충돌과 슬롯 포화(오버플로우)를 체이닝·개방주소법으로 해결한다. |
