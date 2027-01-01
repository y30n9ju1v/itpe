---
title: "TTPs(MITRE ATT&CK)와 공격표면·측면이동"
date: 2026-07-11T11:38:05+09:00
tags: ["보안", "TTPs", "MITREATTCK", "공격표면", "측면이동", "위협인텔리전스", "서브노트"]
draft: false
past_exam_refs: ["PEIM 138회 (attack-surface-lateral-movement)", "PEIM 138회 (ttps)"]
core_topic_refs: ["security/topic24-7"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] TTPs(MITRE ATT&CK)와 공격표면·측면이동 서브노트

> **두음 머리에 박기 🧠**
> - **전·기·절 / 네·소·물·인·클** (TTPs: **전**술·**기**법·**절**차 / 공격표면: **네**트워크·**소**프트웨어·**물**리·**인**적·**클**라우드)
> - **초·탐·자·권·이·지·목 / 정·무·전·익·설·C2·목** (측면이동 7단계 / Cyber Kill Chain 7단계)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **TTPs(MITRE ATT&CK)와 공격표면·측면이동** |
| **정의** | 공격자 행동을 전술·기법·절차로 체계화한 TTPs(MITRE ATT&CK), 침입 진입점 총합인 공격표면, 초기 침투 후 내부망 권한을 넓히는 측면이동 분석 체계이다. |
| **키워드** | MITRE ATT&CK Enterprise(v20·15개 전술), Cyber Kill Chain, Pass-the-Hash/Ticket, Micro-segmentation, PAM/UEBA, Cyber Deception |
| **개념도** | `[ 초기접근 ] → [ 내부탐색(BloodHound) ] → [ 자격증명(Mimikatz) ] → [ 권한상승 ]`<br>`→ [ 측면이동(PtH/PtT·RDP/WMI) ] → [ 지속성 ] → [ 목표달성(유출·랜섬웨어) ]` |
| **구성요소** | 1. **TTPs 3계층**: Tactics(목적·Enterprise v20의 15개 전술)·Techniques(방법·PtH 등)·Procedures(구체 악성코드 행위)<br>2. **공격표면·측면이동**: 5대 표면(네·소·물·인·클) 관리 + 측면이동(Pass-the-Hash/Ticket, RDP/WMI)<br>3. **Kill Chain vs ATT&CK**: 7단계(정·무·전·익·설·C2·목, 흐름 파악) ↔ ATT&CK(정밀 탐지룰 설계)<br>4. **Cyber Deception**: 허니팟·허니넷·허니토큰(Decoy) 배치 → 극저 오탐률로 측면이동 조기탐지·TTPs 수집 |
| **비교** | **공격 표면**: 침입 가능 진입점의 정적 총합 → 불필요 포트·서비스 축소(ASR)·정기스캐닝<br>**측면 이동**: 침투 후 동적 공격 시퀀스 → 마이크로세분화·PAM·EDR/UEBA 실시간 행위탐지 |
| **차별화** | 1. **[실무 패턴] ATT&CK SIEM+마이크로세분화**: 행동기반 Threat Hunting + 내부망 세분화로 확산 경로 차단<br>2. **[답안 제언] BAS 검증+Cyber Deception**: TTPs 기반 BAS로 PAM·EDR 검증, 허니토큰으로 침투 즉시 경보 |
