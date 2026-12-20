---
title: "가상메모리·메모리 보호"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "가상메모리", "MMU", "EAT", "메모리보호"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/04_ComputerSystems/mmu-virtual-memory", "/docs/subnotes/04_ComputerSystems/segmentation-fault-memory-protection", "/docs/subnotes/04_ComputerSystems/memory-areas-dynamic-allocation"]
---

# 가상메모리·메모리 보호

> **출제 포인트**: MMU·TLB 기반 **유효접근시간(EAT) 공식**, 다단계/역 페이지 테이블·Huge Page·CoW·Belady's Anomaly 등 가상메모리 핵심 기법과 HW/OS 메모리 보호(Stack Canary·ASLR·NX·SMEP/SMAP) 및 CPU 부채널(Spectre/Meltdown) 대응을 통합 설명하라.

## 1. 답안 개요

**정의**: 가상메모리는 MMU(메모리 관리 장치)·TLB·페이지 테이블을 이용해 각 프로세스에 독립된 연속 주소공간을 제공해 물리 메모리 이상의 실행과 프로세스 간 격리를 실현하며, 메모리 보호 기법은 권한 비트·하드웨어 제어·난수화로 불법 접근 및 메모리 손상 공격을 차단하는 OS·CPU 협업 체계이다.

**핵심 논지**: 주소 변환 지연과 페이지 테이블 비대화가 성능을 잠식하고 커널/유저 경계 취약점이 시스템 장악으로 직결되므로 **`EAT` 공식 기반 TLB·Huge Page 최적화 + 다단계/역 페이지 테이블·CoW 효율화 + HW/SW 다층 방어(NX·ASLR·Canary·SMEP/SMAP) 및 Spectre/Meltdown 완화** 를 통합 설계해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 가상메모리 3대 목적(확장·독립·보호), **EAT 공식** 및 메모리 영역(Text/Data/Heap/Stack) | 0.4p |
| II. 주소 변환·페이지 테이블·최적화 | Multi-level vs Inverted Page Table, **Huge Page**, **CoW**, **Belady's Anomaly** | 0.8p |
| III. 메모리 보호·부채널 공격 방어 | Segfault/NX/ASLR/**Stack Canary·SMEP/SMAP**, **Spectre/Meltdown** 완화 | 0.9p |
| IV. 쟁점·개선방안 | Thrashing(Working Set), TLB Shootdown, 단편화, 메모리 안전 언어(Rust) | 0.7p |
| V. 결론 | 성능(TLB/Huge Page)과 보안(하드웨어 격리·메모리 안전성) 양립 제언 | 0.2p |

## 3. 핵심 도식

```text
[CPU: 가상주소(VPN | Offset)] ──▶ [MMU]
                                   ├──▶ [TLB 조회] ──(Hit: α)──▶ 물리 프레임(PFN) + Offset
                                   │
                                   └──(Miss: 1-α)──▶ [다단계 페이지 테이블 Walk]
                                                       • 권한검사 (R/W/X · U/S — 위반 시 SIGSEGV)
                                                       • Present=0 → Page Fault (디스크 스왑)
[유효접근시간 (EAT) 공식]
  EAT = α · (T_tlb + T_mem) + (1 - α) · (T_tlb + (k + 1) · T_mem)
  ※ k = 페이지 테이블 단계 수 (예: x86-64 4단계 → 미스 시 메모리 접근 5회!)

[메모리 다층 보호 경계]
  [App/Compiler]: Stack Canary · ASLR · Bounds Check / Rust
  [HW/CPU]      : NX/DEP(실행방지) · SMEP/SMAP(커널→유저 실행/접근 차단) · KPTI
```

## 4. 상세 전개

### 4.1 페이지 테이블 구조 및 가상메모리 핵심 기법 비교

| 기법 / 구조 | 동작 원리 | 핵심 효과 / 유의점 |
| :--- | :--- | :--- |
| **다단계(Multi-level) Page Table** | 페이지 디렉터리 계층(예: x86-64 4/5단계)으로 빈 구간 미할당 | **거대한 64비트 주소공간 테이블 절약** / TLB 미스 시 $k+1$회 메모리 접근 |
| **역(Inverted) Page Table** | 물리 프레임당 1개 엔트리(시스템 전체 1테이블) | 메모리 절약 극대화 / 가상주소 역탐색 시 **해시 테이블** 필수 |
| **Huge Page (2MB / 1GB)** | 기본 4KB 대신 대용량 페이지 사용 | **TLB 커버리지 512배↑ · TLB Miss 급감**(DB·JVM·AI) / 내부 단편화·THP 지연 주의 |
| **Copy-on-Write (CoW)** | `fork()` 시 물리 페이지 공유(Read-Only) → 쓰기 발생 시만 복제 | **프로세스 생성·스냅샷(Redis BGSAVE) 고속화** |
| **Belady's Anomaly** | **FIFO 교체** 시 프레임을 늘렸는데 오히려 Page Fault 증가 | **스택 알고리즘(LRU·Optimal)** 채택 시 발생하지 않음 |

### 4.2 메모리 보호 메커니즘 & 투기실행 부채널 취약점

| 보호 기법 / 위협 | 계층 | 방어 원리·특징 |
| :--- | :--- | :--- |
| **Stack Canary** | 컴파일러 | 스택 반환 주소 앞에 난수 값 배치 → 버퍼 오버플로 변조 탐지(종료) |
| **NX / DEP & ASLR** | CPU / OS | 데이터 영역 코드 실행 금지(NX) + 스택/힙/라이브러리 주소 무작위화(ASLR) |
| **SMEP / SMAP** | **CPU HW** | 커널 모드에서 **유저 영역 코드 실행(SMEP)**·**데이터 직접 접근(SMAP)** 차단 |
| **Spectre / Meltdown** | CPU 부채널 | 투기 실행·비순차 실행 시 권한 검사 전 **캐시 흔적(Side-channel)** 으로 커널/타 프로세스 기밀 유출 |

- **완화 대책**: **KPTI(Kernel Page Table Isolation)** 로 유저/커널 페이지 테이블 분리(Meltdown), **Retpoline·IBRS·LFENCE** 및 컴파일러 방어(Spectre) *(단, 시스템 콜·문맥교환 성능 오버헤드 수반)*.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **Thrashing(과도한 Page Fault로 CPU 급락)** | 프로세스 Working Set 합 > 물리 메모리 | **Working Set/PFF** 기반 다중프로그래밍 정도(DOM) 제어, 스왑 억제(`vm.swappiness`) |
| **대용량 메모리 환경에서 TLB 미스 폭증** | 4KB 페이지로 GB~TB 접근 시 TLB 부족 | DB·JVM에 **Explicit HugePage(2MB)** 할당, THP(`madvise`) 단편화 지연 제어 |
| **KPTI·Spectre 완화 패치의 성능 저하** | 시스템 콜마다 TLB/페이지테이블 전환 | 최신 CPU **HW 내장 완화(eIBRS·PCID)** 활용, 클라우드 신뢰 경계별 차등 적용 |
| **멀티코어 환경 TLB Shootdown 병목** | `munmap`/권한 변경 시 전 코어 IPI 동기화 | 배치 해제·페이지 재사용 풀(`jemalloc`/`tcmalloc`), **PCID** 태그로 Flush 최소화 |
| **C/C++ 메모리 안전성 취약점(UAF·BOF)** | 수동 `malloc/free`·포인터 경계 미검증 | **ASan/UBSan** 정적·동적 검증, **Rust 등 메모리 안전 언어**·MTE(HW 태깅) 도입 |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: **`EAT` 공식(Hit/Miss 및 다단계 Walk 반영)**, **Multi-level vs Inverted Page Table**, **Huge Page**, **CoW**, **Belady's Anomaly(FIFO vs LRU/Optimal 스택 특성)** 를 정확한 인과로 제시한다.
- **일반적 실무 패턴**: 단순 소프트웨어 권한 검사(`SIGSEGV`)를 넘어 **Stack Canary · NX · ASLR · SMEP/SMAP · KPTI** 의 다층 HW/OS 보안 스택과 **Spectre/Meltdown 부채널 공격** 까지 현대 시스템 관점으로 연결한다.
- **답안 제언**: 대규모 인메모리 DB·AI 서버에서는 **Huge Page + PCID + CoW** 튜닝과 함께, 신규 시스템 코어 모듈에 **메모리 안전 언어(Rust) 및 ARM MTE** 등 하드웨어 지원 보호 기능을 점진 도입할 것을 제언한다.

## 7. 결론

가상메모리와 메모리 보호는 프로그램의 격리·확장·안전성을 동시에 떠받치는 운영체제와 하드웨어의 정교한 합작품이다. EAT 공식을 중심으로 TLB·Huge Page·CoW 성능을 다듬고, 다층 보호(Canary·NX·ASLR·SMEP/SMAP)와 Spectre/Meltdown 완화 및 메모리 안전 프로그래밍을 결합해 빠르고 견고한 실행 환경을 구축해야 한다.

## 연계 서브노트

- [MMU 및 가상메모리]({{< relref "/docs/subnotes/04_ComputerSystems/mmu-virtual-memory" >}})
- [세그멘테이션 오류와 메모리 보호 메커니즘]({{< relref "/docs/subnotes/04_ComputerSystems/segmentation-fault-memory-protection" >}})
- [프로그램 메모리 영역 및 동적 메모리 관리]({{< relref "/docs/subnotes/04_ComputerSystems/memory-areas-dynamic-allocation" >}})
