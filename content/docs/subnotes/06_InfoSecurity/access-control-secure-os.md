---
title: "접근통제 정책(MAC/DAC/RBAC/ABAC)과 보안운영체제(Secure OS)"
date: 2026-07-11T11:38:05+09:00
tags: ["보안", "접근통제", "MAC", "DAC", "RBAC", "ABAC", "SecureOS", "SELinux", "서브노트"]
draft: false
past_exam_refs: ["PECS 137회 (secure-os)", "PECS 135회 (access-control-policy)"]
core_topic_refs: ["security/topic9-1"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 접근통제 정책(MAC/DAC/RBAC/ABAC)과 보안운영체제(Secure OS) 서브노트

> **두음 머리에 박기 🧠**
> - **M·D·R·A / 식·인·인** (4대 정책: **M**AC·**D**AC·**R**BAC·**A**BAC / 절차: **식**별→**인**증→**인**가)
> - **T·보·참·정** (Secure OS 4요소: **T**CB·**보**안커널·**참**조모니터·**정**책DB)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **접근통제 정책(MAC/DAC/RBAC/ABAC)과 보안운영체제(Secure OS)** |
| **정의** | 인가된 주체만 자원에 접근하도록 제한하는 4대 접근통제 정책과, 커널 수준의 참조모니터로 이를 강제해 내부자 위협·권한 탈취를 막는 보안운영체제(Secure OS)이다. |
| **키워드** | MAC/DAC/RBAC/ABAC, Bell-LaPadula/Biba, TCB/참조모니터, SELinux/AppArmor, MLS |
| **개념도** | `[ 주체(Subject) ] ─요청→ [ 참조모니터(TCB 보안커널·우회불가) ] ─정책DB 대조→ [ 객체(Object) ]`<br>`Bell-LaPadula(기밀성): No Read Up / No Write Down ｜ Biba(무결성): No Read Down / No Write Up` |
| **구성요소** | 1. **MAC·MLS**: 보안레이블 강제통제(Bell-LaPadula·Biba), 군사·기밀등급(TS-S-C-U/I~III급) 동시처리<br>2. **DAC·RBAC**: 소유자 권한부여(chmod, 유연/관리복잡) vs 역할(Role)·직무분리(SoD) 기반(ERP)<br>3. **ABAC**: 주체·객체·환경 속성 조합 동적 판단(XACML), 클라우드·제로트러스트 적합<br>4. **Secure OS 4요소**: TCB·보안커널·참조모니터(중재·우회불가)·정책DB (구현: SELinux, AppArmor) |
| **비교** | **DAC (임의접근통제)**<br>- 소유자 개인 판단 부여 → 유연하나 과도 권한 위험<br><br>**MAC (강제접근통제, Secure OS)**<br>- 시스템 레이블 강제(소유자 변경불가) → 참조모니터 우회불가 중재 |
| **차별화** | 1. **[실무 패턴] MAC+ABAC 이중게이트**: 정적 등급(MAC) + 위치·단말·행동 동적맥락(ABAC) 결합 → 제로트러스트 구현<br>2. **[답안 제언] 참조모니터↔SIEM 연동**: 커널 접근결정 감사로그를 SIEM 연계해 MAC 위반·권한상승 실시간 탐지 |
