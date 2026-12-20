---
title: "OS 프로세스·스케줄링·동기화"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "OS스케줄링", "동기화", "교착상태", "우선순위역전"]
draft: false
priority: "C"
source_subnotes: ["/docs/subnotes/04_ComputerSystems/process-lifecycle-context-switch", "/docs/subnotes/04_ComputerSystems/os-scheduling", "/docs/subnotes/04_ComputerSystems/os-synchronization", "/docs/subnotes/04_ComputerSystems/deadlock-banker"]
---

# OS 프로세스·스케줄링·동기화

> **출제 포인트**: 프로세스 vs 스레드 및 문맥교환 비용, 현대 스케줄러(MLFQ·SRTF·CFS·EEVDF), 동기화 기법(Spinlock·Mutex·Semaphore)과 우선순위 역전·상속, 그리고 교착상태 4대 조건 및 대응(은행가 알고리즘 포함)을 통합 설명하라.

## 1. 답안 개요

**정의**: 운영체제(OS) 커널의 프로세스·스케줄링·동기화 관리는 다수의 실행 단위에 CPU 시간을 공정·효율적으로 배분하고, 공유 자원 접근 시 경쟁상태(Race Condition)와 교착상태(Deadlock)를 차단해 시스템 안정성과 응답성을 보증하는 핵심 메커니즘이다.

**핵심 논지**: 멀티코어·고동시성 환경에서는 단순 선점/락 사용이 문맥교환 오버헤드·기아(Starvation)·우선순위 역전·교착상태를 유발하므로 `경량 스레드·비동기 I/O 최소화 → 워크로드별 스케줄링(EEVDF/CFS·MLFQ) → 대기 특성에 맞춘 락 선택(Spinlock vs Mutex) 및 우선순위 상속 → 교착상태 4조건 차단`을 정교하게 조합해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 프로세스 vs 스레드(공유/독립 자원), 문맥교환(Context Switch) 오버헤드 | 0.4p |
| II. CPU 스케줄링 알고리즘 비교 | SRTF vs RR vs **MLFQ vs CFS vs EEVDF** 비교표 | 0.8p |
| III. 동기화·우선순위 역전·교착상태 | Spinlock/Mutex/Semaphore, **우선순위 역전 & 상속**, 교착상태 4조건·대응 | 0.9p |
| IV. 쟁점·개선방안 | Thundering Herd, Lock Contention, 실시간성 보장(PREEMPT_RT), Lock-Free | 0.7p |
| V. 결론 | 커널 오버헤드 최소화와 공정·예측 가능한 동시성 제어 제언 | 0.2p |

## 3. 핵심 도식

```text
[프로세스 상태 전이]
  New ──▶ Ready ◄────────(선점 / 타임슬라이스 만료)────────┐
            │ (Dispatch: Context Switch·PCB/TLB 갱신)      │
            ▼                                              │
         Running ──(I/O 요청·Mutex 대기)──▶ Waiting ──(완료)┘
            │ (Exit)
            ▼
        Terminated

[우선순위 역전(Priority Inversion) & 상속(Inheritance)]
  High(H): [── Mutex 대기(블록) ──────────────▶]  ← Mid(M)가 Low(L) 선점!
  Mid (M):         [▓▓▓▓ 실행 독점 ▓▓▓▓]          ※ 해결: 우선순위 상속(PIP)
  Low (L): [Mutex 획득]                 [해제]      (L을 임시로 H 우선순위로 승격)
```

## 4. 상세 전개

### 4.1 프로세스 vs 스레드 및 주요 CPU 스케줄링 비교

- **프로세스 vs 스레드**: 프로세스는 독립 주소공간(Code·Data·Heap·Stack) 및 PCB 소유(강한 격리, 문맥교환 시 **TLB Flush·캐시 오염 비용↑**). 스레드는 Code·Data·Heap 공유·**Stack/레지스터만 독립**(생성·전환 빠름, 동기화 오류 전파 위험).

| 스케줄러 | 핵심 원리 | 장점 | 단점 / 적용 |
| :--- | :--- | :--- | :--- |
| **SRTF** | 잔여 실행시간 최소 작업 선점 | 평균 대기시간 이론상 최적 | 실행시간 사전 예측 불가·긴 작업 기아 |
| **MLFQ** | 다단계 우선순위 큐(CPU 집중↓·I/O 집중↑) | 대화형 응답 우수·사전정보 불필요 | 튜닝 복잡·기아 방지 Aging 필수 |
| **CFS** *(구 Linux 기본)* | Red-Black Tree 기반 **가상 실행시간(`vruntime`)** 최소 선택 | 공정성(Fairness)·가중치(`nice`) 반영 | 지연 민감(Latency) 태스크 제어 한계 |
| **EEVDF** *(Linux 6.6+ 기본)* | **가상 마감시한(`deadline`) + 적합성(`eligible`)** 기반 선택 | 공정성 유지 + **저지연 응답성 대폭 개선** | 전통 CFS 대비 스케줄링 파라미터 세분화 |

### 4.2 동기화 프리미티브 및 교착상태(Deadlock) 4조건·대응

| 기법 | 대기 방식 | 적합한 임계영역 | 주요 주의사항 |
| :--- | :--- | :--- | :--- |
| **Spinlock** | **Busy-waiting**(루프 회전) | **극히 짧은 임계영역**(커널·인터럽트)·멀티코어 | 단일코어 비효율·CPU 낭비 |
| **Mutex** | **Sleep / Block**(큐 대기) | 일반·중간 길이 임계영역(문맥교환 허용) | **소유권(Owner)** 개념·우선순위 역전 |
| **Semaphore** | 카운팅(N개 자원) / Binary | **다중 자원 풀 제한**·생산자-소비자 신호 | 소유권 없음(해제 실수 주의) |

- **교착상태(Deadlock) 4대 필요조건** *(모두 동시 성립 시 발생)*: ① **상호배제(Mutual Exclusion)**, ② **점유와 대기(Hold and Wait)**, ③ **비선점(No Preemption)**, ④ **환형 대기(Circular Wait)**.
- **4대 대응 전략**: **예방**(4조건 중 1개 차단 — 예: 락 획득 순서 강제로 환형 대기 제거) · **회피**(자원 할당 전 안전상태 검사 — **은행가 알고리즘**) · **탐지·회복**(자원할당 그래프 사이클 탐지→프로세스 중지/선점) · **무시**(Ostrich 알고리즘, 범용 OS 실무).

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **우선순위 역전(화성 탐사선 Pathfinder 사례)** | 저우선 태스크의 락을 고우선 태스크가 대기 중 중우선 태스크가 선점 | **우선순위 상속(PIP)** 또는 **우선순위 상한(PCP)** 프로토콜 적용 |
| **과도한 문맥교환·캐시 미스 폭증** | 코어 수 대비 스레드 과잉 생성 | 스레드 풀 적정화, **코루틴/가상스레드/비동기 I/O(`io_uring`·`epoll`)** 전환 |
| **Lock Contention(확장성 벽)** | 전역 Coarse-grained Mutex에 전 코어 직렬화 | **Fine-grained Lock·RCU(Read-Copy-Update)·Lock-Free(CAS/원자연산)** |
| **은행가 알고리즘의 실무 적용 한계** | 최대 자원 요구량 사전 신고 불가·오버헤드 | 범용 앱은 **락 순서 표준화(예방)·타임아웃·Deadlock Detector** 조합 |
| **다중 코어 간 작업 불균형·기아** | 특정 CPU Runqueue 편중·저우선 장기 대기 | **Work-Stealing**, NUMA 인지 스케줄링, Aging·`cgroups` CPU Quota 격리 |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: 전통 `MLFQ·SRTF·CFS`에서 그치지 않고 **Linux 6.6+ 기본 스케줄러인 `EEVDF(Earliest Eligible Virtual Deadline First)`** 까지 확장해 최신 커널 동향을 반영한다.
- **일반적 실무 패턴**: **Spinlock(Busy-wait, 초단기/멀티코어) vs Mutex(Sleep, 소유권 있음) vs Semaphore(다중 카운팅, 소유권 없음)** 의 선택 기준과 **우선순위 역전 → PIP(상속)/PCP(상한)** 을 명확히 대비한다.
- **답안 제언**: 고동시성 서버 환경에서는 OS 스레드 수만 늘리는 대신 **`epoll`/`io_uring` 비동기 I/O + Lock-Free/RCU + 락 획득 순서 규약** 으로 문맥교환과 교착상태를 구조적으로 줄일 것을 제언한다.

## 7. 결론

OS의 프로세스·스케줄링·동기화 설계는 모든 고성능 서버·클라우드·실시간 시스템의 보이지 않는 바닥 체력이다. 프로세스/스레드 비용과 현대 스케줄러(MLFQ·CFS·EEVDF), 대기 특성에 맞는 동기화 도구, 우선순위 상속 및 교착상태 예방 원칙을 정확히 조합해야 지연 없는 안전한 동시성을 구현할 수 있다.

## 연계 서브노트

- [프로세스 생명주기와 문맥교환(Context Switch)]({{< relref "/docs/subnotes/04_ComputerSystems/process-lifecycle-context-switch" >}})
- [운영체제 스케줄링 (CPU·디스크)]({{< relref "/docs/subnotes/04_ComputerSystems/os-scheduling" >}})
- [OS 동기화 기법]({{< relref "/docs/subnotes/04_ComputerSystems/os-synchronization" >}})
- [교착상태 및 은행가 알고리즘]({{< relref "/docs/subnotes/04_ComputerSystems/deadlock-banker" >}})
