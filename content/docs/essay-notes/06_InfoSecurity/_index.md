---
bookCollapseSection: true
title: "정보보안"
---

| 중요도 | 논술 주제 | 핵심 질문 |
| :---: | :--- | :--- |
| A | [AI·LLM 보안·적대적 공격]({{< relref "/docs/essay-notes/06_InfoSecurity/ai-llm-security" >}}) | OWASP LLM Top 10 2023 vs 2025 버전 변화를 비교하고, 프롬프트 인젝션·Unbounded Consumption(Model DoS)·적대적 공격에 대응하는 Prompt/Data 분리, 다층 Guardrails 및 AI Red Teaming 아키텍처를 설계하라. |
| B | [AI 프라이버시·프론티어 모델 보안]({{< relref "/docs/essay-notes/06_InfoSecurity/ai-privacy-frontier-model-security" >}}) | AI 모델 자체의 기억(Memorization)을 악용한 모델 전도·멤버십 추론 공격과 머신 언러닝(Machine Unlearning), 고성능 프론티어 모델의 오용 위협(CBRN·사이버공격), 그리고 AI 생명주기별 프라이버시·딥페이크·생체정보(안면인식) 보호 방안을 논하라. |
| B | [API·AIoT 보안]({{< relref "/docs/essay-notes/06_InfoSecurity/api-aiot-security" >}}) | OWASP API Security Top 10:2023(BOLA/Broken Auth/BOPLA/BFLA/SSRF)을 웹 보안(OWASP Top 10:2025)과 구분해 정리하고, 자원 제약 AIoT 단말의 경량암호(ASCON·LEA) 및 비인간 신원(NHI) 수명주기 통제 전략을 논하라. |
| A | [클라우드 네이티브·공급망 보안]({{< relref "/docs/essay-notes/06_InfoSecurity/cloudnative-supply-chain-security" >}}) | 소프트웨어 공급망 무결성 체계(SLSA v1.0, SBOM SPDX/CycloneDX/VEX, Sigstore)와 컨테이너·쿠버네티스 런타임 보안(OPA/Kyverno, eBPF/Cilium/Falco, CNAPP)을 통합 설계하고, 일반 DevSecOps 파이프라인과의 경계를 논하라. |
| B | [DDoS 대응·서비스 회복탄력성]({{< relref "/docs/essay-notes/06_InfoSecurity/ddos-resilience" >}}) | L3/L4(볼륨·프로토콜) 및 L7(애플리케이션) DDoS 공격 유형을 분류하고, ISP 상위 차단(RTBH·BGP Flowspec), KISA 사이버대피소, Anycast CDN 스크러빙, 장비 수준 방어(SYN Cookie·Rate Limiting)를 결합한 다층 회복탄력성 아키텍처를 설계하라. |
| B | [디지털 포렌식·증거보전]({{< relref "/docs/essay-notes/06_InfoSecurity/digital-forensics-evidence" >}}) | 디지털 포렌식 5대 원칙, RFC 3227 휘발성 수집 순서, 형사소송법 제308조의2·제313조 및 ISO/IEC 27037 기준의 증거능력 확보 요건을 체계화하고, Windows 아티팩트·Volatility 메모리 분석·클라우드 포렌식 전략을 논하라. |
| B | [FIDO 패스워드리스·지속 인증]({{< relref "/docs/essay-notes/06_InfoSecurity/fido-passwordless-continuous-auth" >}}) | FIDO2(WebAuthn·CTAP2) 및 Passkeys(동기화 vs 기기귀속), OAuth 2.1(PKCE·DPoP), 지속 인증(CAEP/SSF), 그리고 NIST SP 800-63-4 최신 인증 보증등급을 통합한 피싱 저항형(Phishing-Resistant) 통합 인증 아키텍처를 설계하라. |
| A | [ISMS-P·보안인증 거버넌스]({{< relref "/docs/essay-notes/06_InfoSecurity/isms-p-security-certification-governance" >}}) | 국내 정보보호·개인정보 인증 및 평가 체계인 ISMS-P(101개 항목·간편인증·2026 현장 실증형 심사 개편), CC(공통평가기준·EAL 1~7), 국가정보원 보안성 검토 제도를 비교·통합하여 중복 부담 없는 보안 인증 거버넌스를 설계하라. |
| A | [N²SF·망분리 완화·전환 전략]({{< relref "/docs/essay-notes/06_InfoSecurity/n2sf-network-separation-transition" >}}) | 국가 망 보안체계 N²SF(2025.9.30 정식판, C/S/O 중요도 등급)의 배경과 적용 절차를 설명하고, 기존 물리적 망분리의 한계를 극복하는 망분리 완화·전환 로드맵, 제로트러스트(ZTNA) 및 국정원 보안성 검토 연계 전략을 설계하라. |
| A | [OT·ICS 보안·IEC 62443]({{< relref "/docs/essay-notes/06_InfoSecurity/ot-ics-security" >}}) | IT와 OT의 보안 우선순위 차이(AIC vs CIA)를 분석하고, Purdue 참조 모델(L0~L5)·IDMZ·데이터 다이오드·Passive DPI와 국제표준 ISA/IEC 62443(1/2/3/4부, Zone & Conduit, SL 1~4)을 적용한 산업제어시스템 심층방어 아키텍처를 설계하라. |
| A | [개인정보 거버넌스·PIA·PET]({{< relref "/docs/essay-notes/06_InfoSecurity/privacy-governance-pia-pet" >}}) | 개인정보보호법(제33조 영향평가·가명정보 특례·전송요구권), ISO/IEC 27701:2025 독립표준화 및 ISMS-P(101개 항목) 거버넌스, 익명화 모델(k·l·t)과 PET(FHE·SMPC·ZKP·차분프라이버시), 데이터안심구역·결합전문기관을 통합 설계하라. |
| A | [양자안전 암호 전환 전략]({{< relref "/docs/essay-notes/06_InfoSecurity/quantum-safe-crypto-migration" >}}) | 양자컴퓨터 위협(Shor vs Grover)과 HNDL 공격에 대응하여, NIST PQC 표준(FIPS 203·204·205), FIPS 140-3, KpqC 국내 표준, 하이브리드 암호 적용 및 암호 민첩성(Crypto Agility) 기반 전환 전략과 키·인증서 크기 증가 쟁점을 논하라. |
| A | [랜섬웨어·제로데이 통합 사고대응]({{< relref "/docs/essay-notes/06_InfoSecurity/ransomware-zeroday-incident-response" >}}) | RaaS 기반 다중협박 랜섬웨어와 리눅스 은닉 백도어 BPFdoor(매직패킷·BPF 소켓)의 공격 특성을 분석하고, eBPF/Falco 탐지, 3-2-1-1-0 불변 백업, KISA 118 신고, NIST SP 800-61 기반 통합 사고대응 체계를 설계하라. |
| B | [SOC·SIEM·SOAR·CTEM]({{< relref "/docs/essay-notes/06_InfoSecurity/soc-siem-soar-ctem" >}}) | 전통적 SOC(SIEM·SOAR)와 확장 탐지·대응(XDR/MDR), MITRE ATT&CK 기반 TTP 탐지, Gartner CTEM(지속적 위협노출관리) 5단계, 핵심 KPI(MTTD/MTTR/MTTC)를 통합하고, FDS 이상행위 탐지 연계 원리를 논하라. |
| A | [제로트러스트·통합인증 아키텍처]({{< relref "/docs/essay-notes/06_InfoSecurity/zero-trust-integrated-identity" >}}) | NIST SP 800-207 논리 아키텍처(PE·PA·PEP 및 XACML PDP/PIP 매핑), 국내 제로트러스트 가이드라인 2.0(6대 핵심요소), 국가 망 보안체계 N²SF(C/S/O) 연계, 그리고 워크로드 신원(SPIFFE/SPIRE)·OAuth 2.1 통합인증 체계를 설계하라. |
