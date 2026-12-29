---
title: "MODBUS 산업용 통신 프로토콜"
date: 2026-07-11T11:38:00+09:00
tags: ["네트워크", "MODBUS", "산업통신", "OT보안", "ICS", "서브노트"]
draft: false
past_exam_refs: ["PEIM 137회 (modbus-protocol)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] MODBUS 산업용 통신 프로토콜 서브노트

> **두음 머리에 박기 🧠**
> - **R·A·T** (MODBUS 전송 변형: 직렬 바이너리 **R**TU, 텍스트 **A**SCII, 이더넷 502포트 **T**CP/IP)
> - **코·디·홀·인** (4대 레지스터: 1b R/W **코**일, 1b R **디**스크리트 인풋, 16b R/W **홀**딩, 16b R **인**풋)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **MODBUS 프로토콜 (산업 제어 통신 표준)** |
| **정의** | 1979년 Modicon이 개발한 산업용 오픈 표준 통신 프로토콜로, PLC·센서·액추에이터 등 ICS·SCADA 장치 간 데이터를 마스터-슬레이브 폴링 방식으로 교환한다. |
| **키워드** | 마스터-슬레이브, RTU/ASCII/TCP(502), 4대 레지스터, Function Code, OT 보안 |
| **개념도** | `[마스터 (SCADA/HMI)] ── 요청(Function Code+주소) ──▶ [슬레이브 1~247 (PLC·센서)]`<br>`◀── RS-232/485(RTU/ASCII) 또는 이더넷 TCP 502(TCP/IP) 응답 회신 ──┘` |
| **구성요소** | 1. **마스터-슬레이브**: 마스터 1대가 폴링 요청 개시 → 최대 247개 슬레이브 응답<br>2. **전송 변형**: RTU(RS-232/485 바이너리, 최다) / ASCII(가독 인코딩) / TCP/IP(이더넷 502포트, 현대 주류)<br>3. **4대 레지스터**: Coil(1b R/W), Discrete Input(1b R), Holding Register(16b R/W), Input Register(16b R)<br>4. **Function Code**: `0x01`(Coil 읽기), `0x03`(Holding 읽기), `0x06`(단일 쓰기), `0x10`(다중 쓰기) |
| **비교** | **MODBUS RTU/ASCII (직렬)**<br>- RS-232/485 폐쇄망·저비용 단순구조 / 거리·속도 제약, 다중마스터 불가<br><br>**MODBUS TCP/IP (이더넷)**<br>- TCP 502 기반 인터넷·게이트웨이 연동 / IT망 연결 확대로 외부 공격표면 증가 |
| **차별화** | 1. **[표준 권고] OT/IT 망분리·화이트리스트**: 평문·무인증 설계로 스푸핑·도청 취약 → 산업망·사무망 분리, DMZ 경계 MODBUS 트래픽 화이트리스트 통제<br>2. **[표준 권고] 산업용 IDS·명령어 필터링**: Function Code·레지스터 단위 정상 프로파일 학습 → 비정상 쓰기(`0x06`/`0x10`) 즉시 차단·경보 |
