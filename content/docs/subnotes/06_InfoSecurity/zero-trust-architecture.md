---
title: "제로 트러스트 보안 모델 및 ZTNA"
date: 2026-07-11T11:19:35+09:00
tags: ["보안", "제로트러스트", "SDP", "ZTNA", "NIST800-207", "SPA", "서브노트"]
draft: false
past_exam_refs: ["PEIM 135회·PECS 134회·PECS 135회·PECS 140회 (zero-trust-maturity-model)"]
core_topic_refs: ["security/topic24-1", "security/topic24-2"]
source_status: "기출+핵토 통합"
priority: "B"
verified_at: "2026-12-13"
weight: 2
---

# [B] 제로 트러스트 보안 모델 및 ZTNA 서브노트

> **두음 머리에 박기 🧠**
> - **PE·PA·PEP** (NIST SP 800-207 컴포넌트: 정책결정 **PE**, 연결통제 **PA**, 실행게이트웨이 **PEP**)
> - **ID·디·네·앱·데** (CISA ZT 성숙도 2.0 5대 기둥: **ID**(신원), **디**바이스, **네**트워크, **앱**워크로드, **데**이터)
> - **전·초·고·최** (ZT 성숙도 4단계: **전**통 → **초**기 → **고**급 → **최**적)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **제로 트러스트 (Zero Trust) 보안 모델 및 소프트웨어 정의 경계 (SDP, Software Defined Perimeter)** |
| **정의** | "절대 신뢰하지 말고 항상 검증하라"는 원칙 아래 **NIST SP 800-207(PE·PA·PEP)**과 **SDP/ZTNA**로 모든 접근을 상시 검증하고, **CISA 성숙도 모델 2.0(5기둥·4단계)**으로 단계적 전환을 추진하는 보안 아키텍처이다. |
| **키워드** | NIST SP 800-207(PE/PA/PEP), CISA 성숙도 2.0(5기둥·4단계), SDP/ZTNA, SPA, 마이크로 세그멘테이션, MFA |
| **개념도** | **[ NIST SP 800-207 제로 트러스트 논리 아키텍처 ]**<br>`[ 사용자 / 단말 ] ──────────────────➔ [ PEP (Policy Enforcement Point) ] ──➔ [ 기업 핵심 리소스 ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▲ (동적 데이터 플레인 통제)`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`│ (제어 평면 Control Plane)`<br>&nbsp;&nbsp;&nbsp;&nbsp;`[ 정책 엔진 (PE) ] ➔ [ 정책 관리자 (PA) ] ───┘`<br>&nbsp;&nbsp;&nbsp;&nbsp;` (상태 평가)            (세션 형성/종료 명령)` |
| **구성요소** | 1. **NIST SP 800-207 3컴포넌트**: **PE**(정책엔진, 신뢰점수·접근결정) · **PA**(정책관리자, 세션 생성/차단) · **PEP**(정책실행지점, 트래픽 관문)<br>2. **SDP & SPA**: 클라이언트·컨트롤러·게이트웨이(클·컨·게), 최초 연결 시 암호화 노크 패킷(SPA) 검증 후 포트 오픈(Black Cloud)<br>3. **CISA 성숙도 모델 2.0 (5기둥·4단계)**: ID·디바이스·네트워크·앱워크로드·데이터 5기둥별 전통→초기→고급→최적 4단계 평가<br>4. **국내 가이드라인 2.0**: 과기정통부 「제로트러스트 가이드라인 2.0」 — 참조아키텍처·성숙도 자가진단·IAM/CDM/UEBA 연계 |
| **비교** | **경계기반 보안 (전통적 VPN)**<br>- 신뢰기준: 내부망IP 진입 시 전체신뢰<br>- 위험전파: 내부망침투 → 횡적이동(Lateral Movement) → 전사DB 유실위험<br><br>**제로트러스트 보안 (SDP/ZTNA)**<br>- 신뢰기준: 전폭신뢰 없음, 요청 시마다 실시간개별검증<br>- 위험전파: 미세세그멘테이션 격리 → 해킹 시 특정VM 범위내 국한 |
| **차별화** | **기존 인프라 제로트러스트 전환 3대 실무 로드맵**<br>1. **[일반적 실무 패턴] 단계적 ZTNA 도입**: 레거시VPN 급격제거 오버헤드 완화 → (1)재택근무부서 1차시범 (2)클라우드·온프레미스 점진확장<br>2. **[표준·공식 권고] MFA+지속적 컨텍스트분석**: ID/PW유출 도용방지 → FIDO2결합 MFA의무화, IP급변·이상트래픽 시 세션즉시해제 실시간모니터링<br>3. **[표준·공식 권고] 네트워크 마이크로세그멘테이션**: 가상화수준 세분화 → Pod/VM간 불필요TCP포트 기본 차단(Deny-by-default), 침투해도 옆서버 이동통제 |
