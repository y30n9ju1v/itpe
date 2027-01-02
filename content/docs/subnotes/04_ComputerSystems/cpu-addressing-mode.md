---
title: "CPU 주소지정방식(Addressing Mode)"
date: 2026-07-12T13:24:19+09:00
tags: ["컴퓨터시스템", "컴퓨터구조", "주소지정방식", "AddressingMode", "RISC", "CISC", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: ["caos/topic2-1"]
source_status: "핵토 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] CPU 주소지정방식(Addressing Mode) 서브노트

> **두음 머리에 박기 🧠**
> - **즉·레·직·간·상·베·인** (7대 주소지정방식: **즉**시, **레**지스터, **직**접, **간**접/레지스터간접, **상**대(PC Relative), **베**이스, **인**덱스)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **CPU 주소지정방식 (Addressing Mode)** |
| **정의** | 명령어 피연산자(Operand) 필드를 해석해 실제 데이터의 유효주소(EA)를 결정하는 규칙으로, 선택 방식에 따라 메모리 접근 횟수와 표현 주소 범위가 달라진다. |
| **키워드** | 유효주소(EA), Immediate/Direct/Indirect, PC Relative, Base/Indexed, RISC vs CISC |
| **개념도** | `[Opcode ｜ Operand] → 주소지정방식 적용 → 유효주소(EA) → 데이터 획득`<br>`즉시(0회) · 직접(EA=Operand, 1회) · 간접(EA=M[Operand], 2회↑) · 변위(EA=Reg+Offset)` |
| **구성요소** | 1. **비메모리 접근**: Immediate(명령어 내 상수 내장), Register(레지스터 값 자체 사용, 메모리 접근 0회)<br>2. **직접/간접**: Direct(EA=Operand), Indirect(EA=M[Operand]), Register Indirect(EA=Reg, 데이터=M[Reg], C 포인터 `*ptr`)<br>3. **변위(Displacement)**: PC Relative(EA=PC+Offset, 분기·PIC), Base(EA=Base+Offset, 세그먼트), Indexed(EA=Index+Offset, 배열)<br>4. **RISC vs CISC 철학**: RISC(Load/Store만 메모리 접근, 고정길이) vs CISC(연산 명령어도 직접 접근, 가변길이) |
| **비교** | **RISC (ARM, RISC-V)**<br>- 방식 수·길이: 소수·고정길이 → 파이프라인 단순, I-캐시 효율↑<br>- 메모리 접근: Load/Store 전용, 컴파일러 의존도↑<br><br>**CISC (x86)**<br>- 방식 수·길이: 다양·가변길이 → 디코더 복잡, 코드 밀도↑<br>- 메모리 접근: 연산 명령어 직접 접근 허용, 컴파일러 의존도↓ |
| **차별화** | 1. **[실무 패턴] 간접주소 보안 방어**: 포인터·리턴주소 덮어쓰기(BOF) 대응 → ASLR·스택 카나리·NX/DEP 다층 방어 적용<br>2. **[실무 패턴] PIC(-fPIC) 활용**: 공유라이브러리(.so/.dll)에 PC 상대 주소지정을 적용해 재배치 없이 ASLR 환경에서 임의 주소 로드 |
