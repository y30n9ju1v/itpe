---
title: "프로세스 생명주기와 문맥교환(Context Switch)"
date: 2026-07-12T13:24:19+09:00
tags: ["컴퓨터시스템", "운영체제", "프로세스", "PCB", "ContextSwitch", "문맥교환", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: ["caos/topic12-1", "caos/topic10-1"]
source_status: "핵토 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 프로세스 생명주기와 문맥교환(Context Switch) 서브노트

> **두음 머리에 박기 🧠**
> - **뉴·레·런·웨·터 / 포·엑·웨·엑** (5상태: **New**·**Re**ady·**Run**ning·**Wa**iting·**Ter**minated / 콜: **fo**rk·**ex**ec·**w**ait·**ex**it)
> - **피·에스·알·피** (문맥: **P**C·**S**P·범용 **R**eg·**P**SW + CR3)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **프로세스 생명주기·PCB·생성/종료 및 문맥교환(Context Switch)** |
| **정의** | 실행 중인 프로그램(**프로세스**)의 5대 상태 전이를 **PCB**로 관리하며, CPU가 현재 문맥을 저장하고 다음 문맥을 복원하는 **문맥교환** 체계이다. |
| **키워드** | PCB, fork/exec/wait/exit, 좀비/고아 프로세스, 문맥교환, TLB 플러시, ASID |
| **개념도** | `New ─▶ Ready ◀─Dispatch/Timeout─▶ Running ─exit─▶ Terminated` (`Running ─I/O→ Waiting ─완료→ Ready`)<br>`[문맥교환] PCB-A 저장(PC·SP·Reg·PSW) → 스케줄러 선택 → PCB-B 복원 → CR3 변경(TLB 플러시)` |
| **구성요소** | 1. **상태 전이**: Admitted(New→Ready), Dispatch(Ready→Run), 선점/타임아웃(Run→Ready), I/O대기(Run→Wait→Ready)<br>2. **PCB**: PID, 상태, PC·레지스터·PSW, 우선순위, 페이지테이블(CR3), CPU 사용시간, FD<br>3. **생성·종료**: `fork()`(CoW)·`exec()`(교체)·`wait()`(회수)·`exit()` — `wait()` 누락=**좀비**, 부모 조기종료=**고아**(init 입양)<br>4. **문맥교환 조건**: 타임퀀텀 만료, I/O 요청, 인터럽트, 고우선순위 선점, 종료, 동기화 대기 |
| **비교** | **프로세스 문맥교환**: CR3 변경·TLB 플러시 필요 / 캐시 오염·비용 높음(수십~수백μs)<br><br>**스레드 문맥교환**: 동일 주소공간 공유(변경 불필요) / 레지스터만 교체·비용 낮음(수~수십μs) |
| **차별화** | 1. **[실무 패턴] ASID·경량 전환**: ASID로 TLB 플러시 생략, Go 고루틴(M:N)으로 사용자공간 전환 비용 절감<br>2. **[실무 패턴] 컨테이너 좀비 방지**: PID 1 init 역할 보완을 위해 `docker run --init` 또는 `tini` 적용 |
