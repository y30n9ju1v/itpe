---
title: "OT·ICS 보안·IEC 62443"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "Purdue모델", "IEC62443", "SL1_4", "데이터다이오드"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/ot-ics-security-purdue-62443", "/docs/subnotes/08_EmergingTech/opc-ua-industrial-protocol"]
---

# OT·ICS 보안·IEC 62443

> **출제 포인트**: IT와 OT의 보안 우선순위 차이(AIC vs CIA)를 분석하고, Purdue 참조 모델(L0~L5)·IDMZ·데이터 다이오드·Passive DPI와 국제표준 ISA/IEC 62443(1/2/3/4부, Zone & Conduit, SL 1~4)을 적용한 산업제어시스템 심층방어 아키텍처를 설계하라.

## 1. 답안 개요

**정의**: OT·ICS 보안은 발전·제조·수처리·교통 등 물리 설비를 제어하는 운영기술(OT) 및 산업제어시스템(SCADA·DCS·PLC)을 대상으로, **가용성과 안전성(Safety)**을 최우선으로 하면서 네트워크 계층 분리(Purdue L0~L5), 물리적 일방향 전송(데이터 다이오드), 비침입 감시(Passive DPI), 국제표준(ISA/IEC 62443)으로 보호하는 융합보안 체계다.

**핵심 논지**: IT 보안(기밀성 우선·능동 스캔·잦은 패치)의 방식을 OT에 그대로 적용하면 **설비 멈춤·인명 사고**를 유발할 수 있으므로, **① Purdue L0~L5 + IDMZ(L3.5) 분리, ② ISA/IEC 62443 기반 Zone/Conduit 및 목표 보안수준(SL-T 1~4) 차등화, ③ 데이터 다이오드·Passive DPI·보상통제(Virtual Patching)** 중심의 OT 맞춤 보안 설계가 필수다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | IT-OT 융합(스마트팩토리·원격유지보수) 확대와 IT vs OT(CIA vs AIC+Safety) 차이 | 0.4p |
| II. Purdue 참조 모델(L0~L5) 및 경계 통제 | L0~L5 역할, IDMZ(L3.5), 데이터 다이오드, Passive DPI 아키텍처 | 0.8p |
| III. ISA/IEC 62443 표준 체계 및 SL 1~4 | 1/2/3/4부 역할 분담, Zone & Conduit, 7대 FR, SL-C/SL-T/SL-A | 0.9p |
| IV. OT 실무 쟁점 및 개선방안 | 레거시 무패치·원격 벤더 접속·OPC UA/Modbus 혼재 대응 | 0.7p |
| V. 결론 | 안전(Safety)-보안(Security) 통합 OT 거버넌스 제언 | 0.2p |

## 3. 핵심 도식

```text
[Purdue 참조 모델(L0~L5) · IDMZ · 데이터 다이오드 · Passive DPI 아키텍처]

  [IT 영역]   L5: Enterprise Network (ERP, 메일, 인터넷)
              L4: Site Business Planning (비즈니스 BI, 물류)
  ─────────── ══════════════════ 경계 방화벽 ══════════════════ ───────────
              L3.5: IDMZ (산업용 DMZ) — 점프호스트(MFA), 패치/AV 중계, Historian 복제
              ▲  (IT↔OT 직접 통신 절대 차단! 반드시 IDMZ 종단)
  ─────────── ═══════ [데이터 다이오드(단방향) / OT 방화벽] ══════ ───────────
  [OT 영역]   L3: Site Operations (MES, 운영 Historian, 엔지니어링 서버)
                  ├── [SPAN/TAP] ──► [Passive DPI / OT IDS] (무간섭 자산·이상명령 탐지)
              L2: Control / Supervisory (SCADA, HMI, DCS 워크스테이션)
              L1: Basic Control (PLC, RTU — Modbus TCP / OPC UA / EtherNet/IP)
              L0: Physical Process (센서, 밸브, 모터, 액추에이터)
  ★ Zone(동일 보안등급 자산군) ↔ Conduit(허용 프로토콜·방향이 통제된 통신 통로)
```

## 4. 상세 전개

### 4.1 IT 보안 vs OT/ICS 보안 비교

| 비교 항목 | IT 시스템 | OT / ICS 시스템 |
| :--- | :--- | :--- |
| **보안 우선순위** | **C → I → A** (기밀성 최우선) | **A(가용성) → I(무결성) → C(기밀성) + Safety** |
| **수명 주기 / 패치** | 3~5년 / 정기·즉시 보안 패치 | **15~25년** / 계획정비(OH) 외 패치·재부팅 불가 |
| **위협 탐지 방식** | Active 스캔, EDR/백신 에이전트 | **Passive DPI(미러링)**, 허용목록(Allowlist) |
| **사고 파급 영향** | 데이터 유출·재무 손실 | **물리 설비 파손·생산 중단·인명 피해** |

### 4.2 ISA/IEC 62443 시리즈 구조 (1/2/3/4부)

| 파트 | 명칭 | 주요 대상자 | 핵심 내용 |
| :--- | :--- | :--- | :--- |
| **62443-1** | General | 공통 | 용어·개념·기본 모델(Zone & Conduit) |
| **62443-2** | Policies & Procedures | 자산 소유자 (Asset Owner) | **2-1(CSMS 구축)**, 2-4(서비스 제공자 보안요구) |
| **62443-3** | System | 시스템 통합자 (SI) | **3-2(위험평가·Zone 분할)**, **3-3(시스템 보안요구·SL 1~4)** |
| **62443-4** | Component | 제품 제조사 (Vendor) | **4-1(보안 개발수명주기 SDLC)**, **4-2(컴포넌트 기술요구)** |

- **7대 기본 요구사항 (FR)**: FR1 식별·인증(IAC), FR2 사용통제(UC), FR3 시스템 무결성(SI), FR4 데이터 기밀성(DC), FR5 데이터 흐름 제한(RDF), FR6 적시 대응(TRE), FR7 자원 가용성(RA).

### 4.3 보안 수준(SL: Security Level) 1~4

| 등급 | 방어 대상 위협자 | 동기·역량 특성 | 대표 적용 예시 |
| :---: | :--- | :--- | :--- |
| **SL 1** | 우연·실수 (Accidental) | 비의도적 오조작, 단순 과실 | 일반 보조 공정, 비핵심 센서망 |
| **SL 2** | 단순 의도 (Simple Means) | 낮은 자원·일반 스킬·낮은 동기 | 표준 제조 라인 L2/L3 |
| **SL 3** | 정교한 수단 (Sophisticated) | **ICS 특화 지식·보통 자원** | 핵심 플랜트·중요 산업시설 |
| **SL 4** | 국가 지원형 APT (State-level) | **최고 자원·ICS 특화·고도 동기** | 원전·전력망·국가핵심기반시설 |

*(참고: **SL-T**=목표등급, **SL-C**=제품/시스템 역량등급, **SL-A**=운영 후 달성등급)*

### 4.4 핵심 OT 경계 보안 기술

- **데이터 다이오드 (Data Diode)**: LED(송신) ↔ 포토다이오드(수신)의 **물리적 광 단방향 전송**으로 OT→IT 모니터링 데이터는 보내되 IT→OT 역류·원격침투를 하드웨어 수준에서 원천 차단.
- **Passive DPI (Deep Packet Inspection)**: 스위치 SPAN/광 TAP에서 트래픽을 복제 수신하여 설비 부하 없이 ① OT 자산 인벤토리 자동 식별, ② 비정상 Modbus/OPC UA 쓰기 명령 탐지, ③ 네트워크 토폴로지 변화 경보 수행.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **무패치 레거시 설비(WinXP/구형 PLC)** | 제조사 EOS, 인증 재심사·다운타임 부담으로 패치 불가 | **보상통제**(Zone 격리 + Virtual Patching IPS + 애플리케이션 화이트리스팅) |
| **외주 벤더 원격 유지보수 침투** | 상시 VPN·공용 계정으로 IT 침해가 OT로 직접 확산 | **IDMZ 점프호스트**(JIT 임시 계정 + MFA + 세션 녹화 + 작업 승인 시에만 오픈) |
| **IT 보안도구 오적용에 따른 설비 정지** | Active 취약점 스캐너(Nmap 등) 패킷으로 PLC 버퍼오버플로우 | OT 망 Active 스캔 금지, **Passive DPI·오프라인 펌웨어 검증** 표준화 |
| **Purdue 평탄화(IIoT·클라우드 직결)** | Edge 센서에서 클라우드로 직접 전송 시 경계 모델 붕괴 | 클라우드 게이트웨이를 **IDMZ/Conduit 경유**로 재배치, OPC UA 암호화 적용 |

## 6. 답안 차별화 포인트

- **SL-T · SL-C · SL-A 구분 활용**: ISA/IEC 62443 실무에서 "위험평가로 **SL-T** 설정 → 역량 갖춘 장비(**SL-C**) 조달 → 구축·운영 검증으로 **SL-A ≥ SL-T** 달성"의 생애주기 흐름을 명확히 제시한다.
- **OPC UA 보안과 Purdue 모델 연계**: 레거시 평문 프로토콜(Modbus 등)은 반드시 Zone 내부에 가두고, Zone/Conduit 경계 통신은 **OPC UA(Sign&Encrypt) 또는 데이터 다이오드**를 적용해 가용성과 무결성을 동시에 확보한다.
- **국가 기반시설·제조 현장의 "보안-안전 통합(Security-for-Safety)"**: 보안 장애가 곧 물리 안전(Safety) 사고로 이어지므로 CISO와 공장장(안전관리자) 공동 거버넌스를 제언한다.

## 7. 결론

OT·ICS 보안은 IT의 통제 방식을 복제하는 것이 아니라, **가용성과 안전성**을 최상위에 둔 맞춤형 심층방어 설계다. Purdue L0~L5와 IDMZ·데이터 다이오드·Passive DPI로 물리·논리 경계를 다지고, ISA/IEC 62443(1~4부)에 기반한 Zone/Conduit 및 SL 1~4 차등 보안을 구현해야 디지털 전환 시대에도 안전한 산업 인프라를 유지할 수 있다.

## 연계 서브노트

- [OT/ICS 보안 — 파듀(Purdue) 모델과 ISA/IEC 62443]({{< relref "/docs/subnotes/06_InfoSecurity/ot-ics-security-purdue-62443" >}})
- [OPC UA 산업용 통신 표준]({{< relref "/docs/subnotes/08_EmergingTech/opc-ua-industrial-protocol" >}})
