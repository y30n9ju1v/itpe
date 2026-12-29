---
title: "비휘발성 메모리·저장장치 기술 (ROM/FRAM/SSD)"
date: 2026-07-11T11:37:56+09:00
tags: ["컴퓨터시스템", "컴퓨터구조", "ROM", "FRAM", "SSD", "비휘발성메모리", "서브노트"]
draft: false
past_exam_refs: ["PECS 138회 (fram-ferroelectric-ram)", "PECS 138회 (rom-types)", "PECS 138회 (ssd-solid-state-drive)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 비휘발성 메모리·저장장치 기술 (ROM/FRAM/SSD) 서브노트

> **두음 머리에 박기 🧠**
> - **마·프·이·이·플** (ROM 5단계: **마**스크·**P**ROM·**E**PROM·**E**EPROM·**플**래시; FRAM은 비휘발성 **RAM**)
> - **S·M·T·Q / 웨·트·오** (NAND: **S**LC·**M**LC·**T**LC·**Q**LC / SSD 유지: **웨**어레벨링·**T**RIM·**오**버프로비저닝)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **비휘발성 메모리·저장장치 (ROM, FRAM, SSD) 비교** |
| **정의** | 전원 차단 후에도 데이터를 유지하는 기술로, 펌웨어용 **ROM 계열**, 강유전체 분극 기반 고속·고내구 비휘발성 RAM인 **FRAM**, NAND 기반 대용량 **SSD**로 구분한다. |
| **키워드** | Mask ROM~Flash, NOR(XIP)/NAND, FRAM(PZT), SLC~QLC, Write Amplification |
| **개념도** | `전원 → NOR Flash(BIOS/UEFI, XIP) → POST → SSD OS 로드`<br>`[FRAM] 강유전체 분극(↑/↓) 고속저장 · [SSD] NAND(SLC~QLC) + Wear Leveling·TRIM` |
| **구성요소** | 1. **ROM 계열**: Mask ROM(고정) → PROM(1회) → EPROM(UV) → EEPROM(바이트) → Flash(블록소거)<br>2. **NOR vs NAND**: NOR(XIP 지원, 부트로더) / NAND(고용량·저가, SSD 주매체)<br>3. **FRAM(비휘발성 RAM)**: 강유전체(PZT) 분극 저장 → DRAM급 속도+비휘발성(ROM 아님)<br>4. **SSD 유지 3기법(웨·트·오)**: Wear Leveling(균등마모), TRIM(사전정리), Over-Provisioning(7~28%) |
| **비교** | **FRAM(비휘발성 RAM)**: Flash 대비 1,000배↑ 속도·약 10¹³회 내구 / 저집적·고단가(IoT·ECU)<br><br>**SSD(NAND Flash)**: TLC ~1,000~3,000회·QLC ~500~1,000회+ / 고집적·저가·대용량(PC·서버·DC) |
| **차별화** | 1. **[표준·권고] Write Amplification 완화**: TRIM 사전정리 + Over-Provisioning GC 여유공간 확보로 수명 보호<br>2. **[실무 패턴] 적재적소 계층 배치**: 대용량=TLC/QLC SSD, 저전력 빈번로그=FRAM, 부팅코드=NOR Flash |
