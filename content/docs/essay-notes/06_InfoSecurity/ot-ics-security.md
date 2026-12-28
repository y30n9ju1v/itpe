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

## 1. 개요 및 3페이지 목차

- **정의**: 제어시스템(SCADA·DCS·PLC)에 **가용성·안전성(Safety)** 최우선 하에 Purdue·데이터 다이오드·Passive DPI·ISA/IEC 62443을 적용하는 융합보안 체계.
- **핵심 논지**: IT 방식(능동스캔·잦은패치) 직적용 시 설비 정지·인명사고 위험이 크므로 `Purdue+IDMZ → 62443 Zone/Conduit·SL 1~4 → 데이터 다이오드·Passive DPI` 설계가 필수다.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | IT-OT 융합과 IT vs OT(CIA vs AIC+Safety) 차이 | 0.4p |
| II. Purdue·경계 통제 | L0~L5, IDMZ(L3.5), 데이터 다이오드, Passive DPI | 0.8p |
| III. ISA/IEC 62443·SL | 1~4부, Zone & Conduit, 7대 FR, SL 1~4(T/C/A) | 0.9p |
| IV. 쟁점과 개선방안 | 무패치 레거시, 원격 벤더, Active 스캔·평탄화 | 0.7p |
| V. 결론 | 안전(Safety)-보안(Security) 통합 거버넌스 제언 | 0.2p |

## 2. 핵심 도식

```text
[IT] L5 기업·L4 사업 ══[방화벽]══► L3.5 IDMZ(점프호스트·MFA·Historian 복제)
 ══[데이터 다이오드(광 단방향)/OT 방화벽]══► [OT] L3 MES ─(SPAN/TAP)─► Passive DPI/IDS
  ─► L2 SCADA/HMI ─► L1 PLC/RTU(Modbus/OPC UA) ─► L0 물리공정(센서·액추에이터)
```

## 3. 핵심 전개

### 3.1 IT vs OT 보안 비교 & 경계 기술

| 구분 | IT 시스템 | OT / ICS 시스템 |
| :--- | :--- | :--- |
| **우선순위/수명** | **C → I → A** / 3~5년(즉시 패치) | **A → I → C + Safety** / 15~25년(계획정비 외 패치 불가) |
| **탐지/파급** | Active 스캔·EDR / 데이터·재무손실 | **Passive DPI(미러링)**·Allowlist / 설비 파손·인명피해 |

- **데이터 다이오드**: LED↔포토다이오드 물리 광 단방향 전송으로 IT→OT 역류 원천 차단.
- **Passive DPI**: SPAN/TAP 미러링으로 부하 없이 자산 식별·비정상 Modbus/OPC UA 쓰기 탐지.

### 3.2 ISA/IEC 62443 4부 구조 및 SL 1~4

| 파트 / 등급 | 대상 / 위협자 | 핵심 내용 |
| :--- | :--- | :--- |
| **62443-1 / 2** | 공통 / 자산소유자 | 용어·Zone & Conduit / **2-1(CSMS)**·2-4(벤더 요구사항) |
| **62443-3 / 4** | SI / 제조사 | **3-2(위험평가)**·**3-3(7대 FR·SL 1~4)** / **4-1(SDLC)**·4-2 |
| **SL 1~2 / 3~4** | 우연·단순 / **ICS·국가 APT** | 일반 공정(SL1~2) vs 플랜트(SL3)·원전/전력(SL4); `SL-A ≥ SL-T` |

*(7대 FR: IAC·UC·SI·DC·RDF·TRE·RA)*

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **무패치 레거시 설비** | EOS·다운타임 부담으로 구형 PLC 패치 불가 | **보상통제**(Zone 격리 + **Virtual Patching IPS** + 화이트리스팅) |
| **벤더 원격 유지보수** | 상시 VPN·공용계정으로 IT 침해 확산 | **IDMZ 점프호스트**(JIT 임시계정·MFA·세션녹화·승인 오픈) |
| **Active 스캔·평탄화** | 스캔 패킷 PLC 장애, IIoT 클라우드 직결 | Active 스캔 금지(**Passive DPI**) + IIoT 게이트웨이 IDMZ/OPC UA 경유 |

## 5. 차별화 및 결론

- **차별화**: ① **SL-T→SL-C→SL-A≥SL-T** 검증 ② Modbus Zone 격리·경계 **OPC UA(Sign&Encrypt)** ③ **Security-for-Safety** 공동 거버넌스.
- **결론**: 가용성·안전성 최우선 아래 Purdue+IDMZ·데이터 다이오드·Passive DPI와 IEC 62443 SL 1~4 보안을 구현해야 한다.

## 연계 서브노트

- [OT/ICS 보안 — 파듀(Purdue) 모델과 ISA/IEC 62443]({{< relref "/docs/subnotes/06_InfoSecurity/ot-ics-security-purdue-62443" >}})
- [OPC UA 산업용 통신 표준]({{< relref "/docs/subnotes/08_EmergingTech/opc-ua-industrial-protocol" >}})
