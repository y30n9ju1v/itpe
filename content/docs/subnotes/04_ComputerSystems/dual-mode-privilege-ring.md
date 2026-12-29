---
title: "이중 모드(Dual Mode)와 보호 링(Protection Ring)"
date: 2026-07-12T13:24:19+09:00
tags: ["컴퓨터시스템", "운영체제", "이중모드", "DualMode", "특권명령어", "ProtectionRing", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: ["caos/topic5-1"]
source_status: "핵토 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 이중 모드(Dual Mode)와 보호 링(Protection Ring) 서브노트

> **두음 머리에 박기 🧠**
> - **유·커 / R0~R3·R-1** (**유**저 Bit=1·**커**널 Bit=0 / x86 Ring 0 커널~Ring 3 앱, Ring -1 하이퍼바이저)
> - **아·인·메·타·모** (특권명령 5종: **아**이오(I/O)·**인**터럽트·**메**모리보호·**타**이머·**모**드전환)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **이중 모드(Dual Mode) 및 x86 보호 링(Protection Ring)** |
| **정의** | CPU가 PSW Mode Bit로 사용자·커널 모드를 구분해 특권 명령어 직접 실행을 차단하고(위반 시 Trap), x86 보호 링(Ring 0~3·Ring -1)으로 권한을 계층화하는 보호 기법이다. |
| **키워드** | Mode Bit, 특권 명령어, 시스템 콜(SYSCALL), x86 보호 링, Ring -1(하이퍼바이저) |
| **개념도** | `User(Bit=1, Ring 3) ──SYSCALL──▶ Kernel(Bit=0, Ring 0) ──▶ Ring -1(하이퍼바이저, VMX Root)` |
| **구성요소** | 1. **특권 명령어(아·인·메·타·모)**: I/O(IN/OUT), 인터럽트(STI/CLI), 페이지테이블 변경, 타이머, 모드전환<br>2. **시스템콜 흐름**: User(Bit=1) → SYSCALL → HW가 Bit=0 전환 → 커널 처리 → SYSRET(Bit=1 복귀)<br>3. **x86 보호 링**: Ring 0(OS 커널) ~ Ring 3(사용자 앱), 범용 OS는 주로 Ring 0·3 활용<br>4. **가상화 Ring -1**: VT-x/AMD-V 기반 하이퍼바이저(KVM/ESXi)가 VMX Root Mode로 게스트 격리 |
| **비교** | **이중 모드**: Mode Bit 1비트 / 2모드(커널·사용자) / 범용 OS 기본 보호<br><br>**x86 보호 링+가상화**: CPL 2비트+VMX / Ring 0~3+Ring -1 / 하드웨어 가상화 지원 |
| **차별화** | 1. **[실무 패턴] Escape 방어**: 커널 공유 컨테이너는 seccomp·AppArmor 제한, VM은 AMD SEV/Intel TDX 격리<br>2. **[실무 패턴] vDSO 최적화**: `gettimeofday` 등 고빈도 콜을 커널 전환 없이 사용자 공간에서 처리 |
