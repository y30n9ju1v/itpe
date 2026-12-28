---
title: "컴퓨터시스템 앵커노트"
weight: 4
tags: ["앵커노트", "컴퓨터시스템", "백지훈련", "1교시"]
draft: false
---

# 컴퓨터시스템 — 3줄 앵커노트 (49개)

> **분포**: **A급 14개** · B급 18개 · C급 17개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 1줄 ② 구성도(네모 3개) ③ 키워드 3개**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요.

## A급 — 매일 2분 착화 (최우선) (14개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] AI 데이터센터·슈퍼컴퓨팅 인프라 구축 기술</strong></summary>

- **1. 정의 (1줄)**: GPU·NPU AI 가속기를 대규모 집적한 AI 데이터센터를 마이크로초급 저지연 인터커넥트와 사이트 간 고대역폭 DCI로 구성하며, 「AIDC 특별법」(2026.6.9 공포, 2027.3.10 시행 예정)이 국가적 구축·지원 체계를 뒷받침한다.
- **2. 구성도 (네모 3개)**: `[GPU·NPU 클러스터]  →  [고속 패브릭·DCI·냉각]  →  [대규모 AI 학습·추론]`
- **3. 키워드 (3개)**: `RDMA/InfiniBand/RoCE/NVLink` · `Spine-Leaf/Fat-Tree` · `액침 냉각`
- **두음 힌트**: 알·인·로·엔·스 (AI 데이터센터 저지연 5대 기술: RDMA, InfiniBand, RoCE, NVLink/NVSwitch, SmartNIC/DPU)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/ai-datacenter-infra" >}})

</details>

<details>
<summary><strong>02. [A] CPU 주소지정방식(Addressing Mode)</strong></summary>

- **1. 정의 (1줄)**: 명령어 내 피연산자(Operand) 필드를 해석해 실제 데이터가 저장된 유효주소(EA)를 결정하는 규칙 집합이다.
- **2. 구성도 (네모 3개)**: `[명령어·Operand]  →  [직접·간접·인덱스 주소지정]  →  [유효주소·데이터 접근]`
- **3. 키워드 (3개)**: `유효주소(EA)` · `Immediate/Direct/Indirect` · `PC Relative`
- **두음 힌트**: 즉·레·직·간·상·베·인 (7대 주소지정방식: 즉시(Immediate), 레지스터(Register), 직접(Direct), 간접(Indirect/레지스터간접)…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/cpu-addressing-mode" >}})

</details>

<details>
<summary><strong>03. [A] 메모리 계층구조와 메모리 벽 (Memory Hierarchy & Memory Wall)</strong></summary>

- **1. 정의 (1줄)**: 저장장치를 레지스터부터 보조기억장치까지 계층 배치해 평균 접근 시간을 줄이는 메모리 계층구조와, 연산·메모리 속도 격차인 메모리 벽을 CXL 3.0 풀링·공유로 완화하는 개념이다.
- **2. 구성도 (네모 3개)**: `[Register·Cache·DRAM·Storage]  →  [CPU-메모리 성능격차]  →  [HBM·CXL·PIM 완화]`
- **3. 키워드 (3개)**: `지역성(시·공)` · `Roofline 모델/메모리바운드` · `폰노이만 병목`
- **두음 힌트**: 레·캐·주·보 (메모리 계층 4단계: 레지스터, 캐시, 주기억장치, 보조기억장치)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/memory-hierarchy-wall" >}})

</details>

<details>
<summary><strong>04. [A] 메모리 인터리빙(Memory Interleaving)</strong></summary>

- **1. 정의 (1줄)**: 주기억장치를 k개의 독립 뱅크(Bank)로 나누고 연속 주소를 분산 배치해 동시 접근하는 대역폭 향상 기법이다.
- **2. 구성도 (네모 3개)**: `[저위 인터리빙]  →  [고위 인터리빙]  →  [파이프라인 연계접근]`
- **3. 키워드 (3개)**: `저위/고위 인터리빙` · `뱅크(Bank)` · `대역폭 향상`
- **두음 힌트**: 저·고 (인터리빙 2대 유형: 저위 인터리빙 Low-Order — 하위 비트로 뱅크 결정·연속접근 최적, 고위 인터리빙 High-Order…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/memory-interleaving" >}})

</details>

<details>
<summary><strong>05. [A] 병렬 컴퓨팅 및 NPU AI 가속기</strong></summary>

- **1. 정의 (1줄)**: 다수 코어가 문제를 동시 분할 처리하는 병렬 컴퓨팅과, 대규모 병렬 연산용 GPU(GPGPU) 및 딥러닝 행렬곱·컨볼루션에 특화되어 전력 효율(TOPS/W)이 높은 NPU를 아우르는 개념이다.
- **2. 구성도 (네모 3개)**: `[병렬 워크로드]  →  [SIMD·GPU·NPU MAC Array]  →  [처리량·전력효율]`
- **3. 키워드 (3개)**: `Flynn 분류` · `암달의 법칙` · `MAC 어레이`
- **두음 힌트**: SISD·SIMD·MISD·MIMD (Flynn 분류 4종: 명령어/데이터 스트림 단일·다중 조합 - Single/Multiple Instruction…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/parallel-computing-npu" >}})

</details>

<details>
<summary><strong>06. [A] 비휘발성 메모리·저장장치 기술 (ROM/FRAM/SSD)</strong></summary>

- **1. 정의 (1줄)**: 전원이 꺼져도 데이터를 유지하는 비휘발성 저장 기술로, 펌웨어용 ROM 계열, 강유전체 분극을 이용한 고속·고내구 비휘발성 RAM인 FRAM(ROM 아님), NAND 플래시 기반 대용량 SSD로 구분한다.
- **2. 구성도 (네모 3개)**: `[ROM·Flash]  ↔  [FRAM·차세대 NVM]  ↔  [SSD·FTL]`
- **3. 키워드 (3개)**: `Mask ROM/PROM/EPROM/EEPROM/Flash` · `NOR/NAND Flash` · `XIP`
- **두음 힌트**: 마·프·이·이·플 (ROM 발전 5단계: 마스크 ROM ➔ PROM ➔ EPROM ➔ EEPROM ➔ 플래시; FRAM은 강유전체 기반 비휘발성 RAM으로 별도 구분)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/nonvolatile-memory-rom-fram-ssd" >}})

</details>

<details>
<summary><strong>07. [A] 서버·네트워크 이중화 실무 (L4/SW/공공망 사례)</strong></summary>

- **1. 정의 (1줄)**: 단일 서버 장애를 막기 위해 L4 스위치나 소프트웨어 기반으로 구성하는 서버 이중화와, 배터리 화재 등 공공망 장애에 대비한 인프라 관리·백업 복구·이중화 3대 대응 체계이다.
- **2. 구성도 (네모 3개)**: `[장애 감지]  →  [L4·HA·네트워크 이중화]  →  [Failover·서비스 연속성]`
- **3. 키워드 (3개)**: `VIP/Health Check` · `HAProxy/Keepalived(VRRP)` · `로드밸런싱 알고리즘`
- **두음 힌트**: RR·LC·IP·WRR (L4 로드밸런싱 4대 알고리즘: Round Robin, Least Connection, IP Hash, Weighted Round Robin)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/server-network-redundancy" >}})

</details>

<details>
<summary><strong>08. [A] 서버리스 컴퓨팅 (Serverless / FaaS)</strong></summary>

- **1. 정의 (1줄)**: 개발자가 서버 인프라를 직접 관리하지 않고 함수(Function) 단위로 코드를 실행하는 클라우드 모델이다.
- **2. 구성도 (네모 3개)**: `[이벤트 트리거]  →  [함수 실행]  →  [외부 저장소]`
- **3. 키워드 (3개)**: `FaaS` · `IaaS/PaaS/CaaS 비교` · `콜드 스타트`
- **두음 힌트**: I·P·C·F (클라우드 서비스 모델 4단계: IaaS, PaaS, CaaS, FaaS(서버리스))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/serverless-faas" >}})

</details>

<details>
<summary><strong>09. [A] 운영체제 스케줄링 (CPU·디스크)</strong></summary>

- **1. 정의 (1줄)**: 한정된 CPU·디스크 자원을 프로세스와 I/O 요청에 배분하는 정책이다.
- **2. 구성도 (네모 3개)**: `[CPU 스케줄링]  ↔  [디스크 스케줄링]  ↔  [실시간 스케줄링]`
- **3. 키워드 (3개)**: `SJF/SRT` · `FCFS` · `Round Robin`
- **두음 힌트**: 에프·에스·라·엠 (주요 CPU 스케줄링 4종: FCFS, SJF/SRT, Round Robin, MLQ/MLFQ)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/os-scheduling" >}})

</details>

<details>
<summary><strong>10. [A] 유전 알고리즘</strong></summary>

- **1. 정의 (1줄)**: 다윈 진화론의 자연선택·유전·돌연변이를 모방한 메타휴리스틱 최적화 알고리즘이다.
- **2. 구성도 (네모 3개)**: `[초기 개체군 생성]  →  [교차]  →  [새 개체군 생성]`
- **3. 키워드 (3개)**: `염색체/유전자/적합도/개체군` · `선택/교차/돌연변이` · `엘리트주의`
- **두음 힌트**: 초·적·선·교·돌 (유전 알고리즘 5단계 절차: 초기 개체군 생성 → 적합도 평가 → 선택 → 교차 → 돌연변이)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/genetic-algorithm" >}})

</details>

<details>
<summary><strong>11. [A] 이중 모드(Dual Mode)와 보호 링(Protection Ring)</strong></summary>

- **1. 정의 (1줄)**: CPU가 PSW 1비트 Mode Bit로 사용자 모드와 커널 모드를 구분해 특권 명령어 직접 실행을 차단하는 보호 메커니즘이다.
- **2. 구성도 (네모 3개)**: `[User·Kernel Mode]  →  [Protection Ring·권한검사]  →  [격리·시스템 보호]`
- **3. 키워드 (3개)**: `Mode Bit` · `특권 명령어` · `시스템 콜`
- **두음 힌트**: 유·커 (이중 모드 2종: 유저 모드 User Mode(Mode Bit=1), 커널 모드 Kernel Mode(Mode Bit=0))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/dual-mode-privilege-ring" >}})

</details>

<details>
<summary><strong>12. [A] 재해복구 전략과 고가용성 목표지표 (DR Strategy, RTO/RPO, Five Nines)</strong></summary>

- **1. 정의 (1줄)**: 복구 시간(RTO)·손실(RPO) 기준으로 Pilot Light·Warm Standby·Active-Active를 선택하는 DR 전략, 무중단 FTS·HA, 그리고 연 5.26분 이내(99.999%) Five Nines 멀티리전 고가용성 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[RTO·RPO·업무등급]  →  [Pilot·Warm·Active-Active]  →  [가용성·비용 최적화]`
- **3. 키워드 (3개)**: `RTO/RPO` · `Pilot Light/Warm Standby/Active-Active` · `FTS/HA`
- **두음 힌트**: P·W·A (DR 3대 전략: Pilot Light, Warm Standby(Active-Passive), Active-Active)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/dr-strategy-availability" >}})

</details>

<details>
<summary><strong>13. [A] 트리 자료구조 알고리즘 (B트리/이진트리 순회/AVL트리)</strong></summary>

- **1. 정의 (1줄)**: 모든 리프 깊이를 같게 유지하는 다진 탐색 트리 B트리, 노드를 정해진 순서로 방문하는 이진트리 순회(전위·중위·후위), 균형인수(BF)를 -1~1로 유지하는 AVL 트리의 총칭이다.
- **2. 구성도 (네모 3개)**: `[탐색·정렬 요구]  →  [B-Tree·이진순회·AVL]  →  [균형·접근성능]`
- **3. 키워드 (3개)**: `균형(Balance)` · `분할/병합` · `회전(Rotation)`
- **두음 힌트**: 전·중·후 (이진트리 3대 순회 방식: 전위순회 N→L→R, 중위순회 L→N→R, 후위순회 L→R→N)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/tree-algorithms-btree-avl" >}})

</details>

<details>
<summary><strong>14. [A] 프로세스 생명주기와 문맥교환(Context Switch)</strong></summary>

- **1. 정의 (1줄)**: 실행 중인 프로그램인 프로세스의 New·Ready·Running·Waiting·Terminated 상태 전이를 PCB로 관리하며, CPU가 현재 문맥을 저장하고 다른 프로세스를 복원하는 문맥교환 체계이다.
- **2. 구성도 (네모 3개)**: `[프로세스 문맥교환]  ↔  [스레드 문맥교환]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `PCB` · `fork/exec/wait/exit` · `좀비/고아 프로세스`
- **두음 힌트**: 뉴·레·런·웨·터 (프로세스 5대 상태: New 생성, Ready 준비, Running 실행, Waiting 대기, Terminated 종료)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/process-lifecycle-context-switch" >}})

</details>

## B급 — 주 2~3회 확장 (18개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>15. [B] ASIC (주문형 반도체)</strong></summary>

- **1. 정의 (1줄)**: 특정 용도와 연산에 최적화해 처음부터 전용으로 설계·제작하는 반도체이다.
- **2. 구성도 (네모 3개)**: `[요구사항정의]  →  [검증]  →  [성능/전력효율]`
- **3. 키워드 (3개)**: `NRE 비용` · `RTL/합성/P&R` · `파운드리`
- **두음 힌트**: C·G·F·A (유연성↓·성능/전력효율↑ 스펙트럼: CPU, GPU, FPGA, ASIC)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/asic" >}})

</details>

<details>
<summary><strong>16. [B] CPU 내부 레지스터 및 상태 플래그</strong></summary>

- **1. 정의 (1줄)**: Fetch-Decode-Execute 과정에서 쓰는 초고속 내부 저장소가 레지스터이며, ALU 연산 결과와 CPU 상태를 기록해 조건 분기의 근거가 되는 것이 상태레지스터(SR·PSW) 조건플래그이다.
- **2. 구성도 (네모 3개)**: `[PC]  →  [ALU]  →  [조건 분기 명령 판단]`
- **3. 키워드 (3개)**: `PC/IR/MAR/MBR/AC` · `GPR` · `SP/FP`
- **두음 힌트**: PC·IR·MAR·MBR·AC (명령어 사이클 5대 핵심 레지스터: Program Counter, Instruction Register…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/cpu-registers-status-flags" >}})

</details>

<details>
<summary><strong>17. [B] DMA 및 인터럽트</strong></summary>

- **1. 정의 (1줄)**: CPU 개입 없이 I/O 장치와 메모리가 데이터를 직접 전송하는 DMA 기술과, 예외나 이벤트 발생 시 실행 제어권을 ISR로 전환하는 인터럽트 하드웨어 메커니즘이다.
- **2. 구성도 (네모 3개)**: `[CPU]  →  [시스템 버스]  →  [메인 메모리]`
- **3. 키워드 (3개)**: `사이클 스틸링` · `버스트 모드` · `Polling·Daisy-Chain·Vector`
- **두음 힌트**: 폴·데·벡 (인터럽트 식별 3방식: SW 순차 폴링, HW 직렬 데이지체인, 직접분기 벡터 인터럽트)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/dma-interrupt" >}})

</details>

<details>
<summary><strong>18. [B] IPC(프로세스 간 통신) 및 시스템 콜</strong></summary>

- **1. 정의 (1줄)**: 독립된 메모리 공간을 가진 프로세스들이 데이터를 교환·동기화하는 OS 메커니즘이 IPC이며, 사용자 프로그램이 커널 서비스를 요청하기 위해 커널 모드로 전환하는 유일한 경로가 시스템 콜이다.
- **2. 구성도 (네모 3개)**: `[사용자 프로세스]  →  [IPC·System Call·Kernel]  →  [통신·자원서비스]`
- **3. 키워드 (3개)**: `공유메모리/메시지패싱/파이프/소켓/시그널` · `뮤텍스/세마포어/모니터` · `소프트웨어 인터럽트`
- **두음 힌트**: 공·메·파 (IPC 3대 주요 기법: 공유 메모리 Shared Memory, 메시지 패싱 Message Passing, 파이프 Pipe)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/ipc-system-call" >}})

</details>

<details>
<summary><strong>19. [B] MMU 및 가상메모리</strong></summary>

- **1. 정의 (1줄)**: 물리 메모리의 용량 한계를 극복하기 위해 보조기억장치를 확장 활용하는 가상 메모리 기술과, 가상·물리 주소를 하드웨어로 고속 변환하고 불법 접근을 막는 MMU 장치이다.
- **2. 구성도 (네모 3개)**: `[CPU]  →  [Page Table]  →  [스왑디스크]`
- **3. 키워드 (3개)**: `Paging/Segmentation` · `내부/외부 단편화` · `TLB 캐시`
- **두음 힌트**: 페·세·티 (가상 메모리 변환 축: 페이징 Paging, 세그멘테이션 Segmentation, 고속 변환 캐시 TLB)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/mmu-virtual-memory" >}})

</details>

<details>
<summary><strong>20. [B] OS 동기화 기법</strong></summary>

- **1. 정의 (1줄)**: 다중 스레드 환경에서 데이터 정합성을 지키기 위해 공유 자원 동시 접근을 제어하는 동기화 기술이다.
- **2. 구성도 (네모 3개)**: `[공유자원·임계영역]  →  [Mutex·Semaphore·Monitor]  →  [경쟁·교착 방지]`
- **3. 키워드 (3개)**: `임계 영역` · `상·진·한` · `Mutex`
- **두음 힌트**: 상·진·한 (임계 영역 해결 3대 충족 조건: 상호 배제 Mutual Exclusion, 진행 Progress, 한계 대기 Bounded Waiting)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/os-synchronization" >}})

</details>

<details>
<summary><strong>21. [B] PNM(Processing Near Memory)과 PIM(Processing In Memory)</strong></summary>

- **1. 정의 (1줄)**: CPU와 메모리 간 데이터 이동으로 생기는 폰노이만 병목(Memory Wall)을 해소하기 위해, 연산 유닛을 메모리 근처(PNM)나 메모리 다이 내부(PIM)에 배치하는 차세대 컴퓨팅 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[PNM]  ↔  [PIM]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `PNM` · `PIM` · `폰 노이만 병목(Memory Wall)`
- **두음 힌트**: 근·내 (연산 위치 대비: PNM=메모리 근처(컨트롤러·인터포저), PIM=메모리 내부(셀·뱅크))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/pnm-pim-memory-centric" >}})

</details>

<details>
<summary><strong>22. [B] 교착상태 및 은행가 알고리즘</strong></summary>

- **1. 정의 (1줄)**: 프로세스들이 자원을 무한 대기하는 교착상태(발생 조건: 상·점·비·환)를 다루며, 시스템이 안전 상태(Safe State)를 유지하도록 자원 할당을 동적 검증하는 기법이 은행가 알고리즘이다.
- **2. 구성도 (네모 3개)**: `[상호배제·점유대기·비선점·환형대기]  →  [은행가 안전성 검사]  →  [교착 예방·회피]`
- **3. 키워드 (3개)**: `상·점·비·환` · `예·회·발·복` · `자원 할당 그래프`
- **두음 힌트**: 상·점·비·환 (교착상태 발생 4대 필요조건: 상호배제 Mutual Exclusion, 점유와 대기 Hold & Wait, 비선점 No Preemption…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/deadlock-banker" >}})

</details>

<details>
<summary><strong>23. [B] 스토리지 가상화</strong></summary>

- **1. 정의 (1줄)**: 물리적으로 분산된 이기종 스토리지를 하나의 논리적 풀(Pool)로 통합해 관리하는 기술이다.
- **2. 구성도 (네모 3개)**: `[이기종 물리 스토리지]  →  [가상화 계층]  →  [논리적 스토리지 풀]`
- **3. 키워드 (3개)**: `블록/파일/오브젝트/클라우드 가상화` · `SAN/NAS` · `LUN`
- **두음 힌트**: 블·파·오·클 (스토리지 가상화 4대 유형: 블록 레벨, 파일 레벨, 오브젝트 스토리지, 클라우드 가상화)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/storage-virtualization" >}})

</details>

<details>
<summary><strong>24. [B] 알고리즘 복잡도와 O-Notation</strong></summary>

- **1. 정의 (1줄)**: 입력 크기 n에 따른 연산 횟수(시간복잡도)와 메모리 사용량(공간복잡도)을 수학적으로 표현하고, 최악 성능의 상한을 O-Notation(Big-O)으로 표기하는 분석 기법이다.
- **2. 구성도 (네모 3개)**: `[퀵 정렬]  ↔  [병합 정렬]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `O/Ω/Θ` · `시간복잡도/공간복잡도` · `정렬 알고리즘 복잡도`
- **두음 힌트**: 오·오메가·세타 (점근 표기법 3종: O(Big-O, 점근 상한), Ω(Big-Omega, 점근 하한), Θ(Big-Theta, 엄밀한 점근 한계…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/algorithm-complexity-big-o" >}})

</details>

<details>
<summary><strong>25. [B] 알고리즘 설계기법(분할정복/DP/탐욕법/백트래킹)과 그래프 순회</strong></summary>

- **1. 정의 (1줄)**: 문제를 부분 문제로 나누어 푸는 분할정복·DP·탐욕법·백트래킹 설계 전략과, 그래프의 모든 정점이나 목표 정점을 방문하는 그래프 순회(DFS·BFS)를 아우르는 개념이다.
- **2. 구성도 (네모 3개)**: `[문제 구조]  →  [분할정복·DP·탐욕·백트래킹]  →  [DFS·BFS·해 선택]`
- **3. 키워드 (3개)**: `부분문제 중복` · `메모이제이션` · `최적 부분구조`
- **두음 힌트**: 분·동·탐·백 (4대 알고리즘 설계 기법: 분할정복, 동적계획법, 탐욕법, 백트래킹)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/algorithm-design-paradigms" >}})

</details>

<details>
<summary><strong>26. [B] 엣지 컴퓨팅과 클라우드 컴퓨팅 비교</strong></summary>

- **1. 정의 (1줄)**: 데이터가 생성되는 말단 디바이스(엣지) 근처에서 연산을 수행해 지연 시간과 대역폭 소비를 줄이는 분산 컴퓨팅 패러다임이다.
- **2. 구성도 (네모 3개)**: `[클라우드 컴퓨팅]  ↔  [엣지 컴퓨팅]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `Cloud-Edge Continuum` · `MEC` · `레이턴시`
- **두음 힌트**: 디·로·리 (Cloud-Edge Continuum 3계층: 디바이스 엣지(온디바이스), 로컬 엣지(공장게이트웨이·기지국 MEC), 리전 엣지(AWS Outposts))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/edge-computing" >}})

</details>

<details>
<summary><strong>27. [B] 인터미턴트 컴퓨팅</strong></summary>

- **1. 정의 (1줄)**: 태양광·RF·진동 등 주변 에너지를 수확(Energy Harvesting)해 간헐적으로 동작하는 컴퓨팅 패러다임이다.
- **2. 구성도 (네모 3개)**: `[에너지 하베스팅]  →  [간헐적 실행 시작]  →  [체크포인트에서 복원·재개]`
- **3. 키워드 (3개)**: `에너지 하베스팅` · `비휘발성 메모리(FRAM/MRAM)` · `체크포인팅`
- **두음 힌트**: 상·체·예 (인터미턴트 컴퓨팅 3대 기술 과제: 상태 일관성 State Consistency, 체크포인팅 Checkpointing…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/intermittent-computing" >}})

</details>

<details>
<summary><strong>28. [B] 정렬 알고리즘 (선택정렬/삽입정렬/퀵정렬)</strong></summary>

- **1. 정의 (1줄)**: 미정렬 데이터를 특정 기준에 따라 순서대로 재배치하는 비교 기반 정렬 기법이다.
- **2. 구성도 (네모 3개)**: `[정렬 대상·규모]  →  [선택·삽입·퀵 정렬]  →  [시간·공간 복잡도 비교]`
- **3. 키워드 (3개)**: `비교 기반 정렬` · `분할정복` · `피벗(Pivot)`
- **두음 힌트**: 선·삽·퀵 (3대 비교 기반 정렬: 선택정렬, 삽입정렬, 퀵정렬)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/sorting-algorithms" >}})

</details>

<details>
<summary><strong>29. [B] 최단경로 알고리즘과 최소신장트리(MST)</strong></summary>

- **1. 정의 (1줄)**: 두 정점 간 간선 가중치 합이 최소인 경로를 찾는 최단경로 알고리즘(Dijkstra·Bellman-Ford·Floyd-Warshall·A*)과, 모든 정점을 최소 비용으로 연결하는 MST(Kruskal·Prim)이다.
- **2. 구성도 (네모 3개)**: `[가중 그래프]  →  [Dijkstra·Bellman-Ford / Kruskal·Prim]  →  [최단경로·MST]`
- **3. 키워드 (3개)**: `단일출발/전체쌍` · `Greedy/DP` · `우선순위 큐`
- **두음 힌트**: 다·벨·플·에이 (단일출발/전체쌍 최단경로 4대 알고리즘: 다익스트라, 벨만포드, 플로이드워셜, 에이스타(A*))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/shortest-path-mst" >}})

</details>

<details>
<summary><strong>30. [B] 컨테이너 가상화 및 쿠버네티스</strong></summary>

- **1. 정의 (1줄)**: 호스트 OS 커널을 공유하며 프로세스 수준 격리(네·컨)를 구현하는 기술이 컨테이너 가상화이며, 컨테이너의 배포·스케일링·모니터링을 자동화하는 오픈소스 플랫폼이 쿠버네티스이다.
- **2. 구성도 (네모 3개)**: `[컨테이너 이미지]  →  [K8s Control Plane·Worker]  →  [배포·확장·복구]`
- **3. 키워드 (3개)**: `Namespace/cgroups` · `하이퍼바이저 가상화 비교` · `Control Plane(에·이·컨·스)`
- **두음 힌트**: 에·이·컨·스 (K8s 마스터 노드(Control Plane) 4대 구성요소: etcd, API Server, Controller Manager, Scheduler)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/k8s-virtualization" >}})

</details>

<details>
<summary><strong>31. [B] 파이프라인 및 해저드</strong></summary>

- **1. 정의 (1줄)**: CPU 명령어 처리 과정을 여러 단계(IF-ID-EX-MEM-WB)로 분할해 중첩 실행하는 파이프라이닝과, 명령어 간 의존성으로 실행이 지연되는 해저드(구·데·제)를 통제하는 기술이다.
- **2. 구성도 (네모 3개)**: `[명령어 파이프라인]  →  [구조·데이터·제어 Hazard]  →  [Forwarding·Stall·예측]`
- **3. 키워드 (3개)**: `5단계 파이프라인` · `구조적/데이터/제어 해저드` · `포워딩 (Forwarding)`
- **두음 힌트**: 구·데·제 (파이프라인 3대 해저드: 구조적 해저드 Structural, 데이터 해저드 Data, 제어 해저드 Control)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/pipeline-hazard" >}})

</details>

<details>
<summary><strong>32. [B] 프로그램 메모리 영역 및 동적 메모리 관리</strong></summary>

- **1. 정의 (1줄)**: OS가 프로세스 메모리를 코드·데이터·힙·스택으로 나누는 메모리 레이아웃과, 런타임 힙 할당·해제인 동적 메모리 할당 및 해제 누락 시 생기는 메모리 누수(Memory Leak)이다.
- **2. 구성도 (네모 3개)**: `[Code·Data·Heap·Stack]  →  [malloc/new·GC]  →  [누수·단편화 관리]`
- **3. 키워드 (3개)**: `Code/Data/Heap/Stack` · `스택 프레임` · `malloc/free`
- **두음 힌트**: 코·데·힙·스 (프로그램 메모리 4대 영역: 코드(Text), 데이터(Data/BSS), 힙(Heap), 스택(Stack))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/memory-areas-dynamic-allocation" >}})

</details>

## C급 — 시험 직전 확인 (17개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>33. [C] DRAM과 SRAM 비교</strong></summary>

- **1. 정의 (1줄)**: 임의 주소에 동일 속도로 읽고 쓰는 휘발성 RAM으로, 커패시터 전하를 저장해 주기적 리프레시가 필요한 DRAM(1T1C)과 플립플롭 래치로 리프레시가 불필요한 SRAM(6T)으로 나뉜다.
- **2. 구성도 (네모 3개)**: `[DRAM]  ↔  [SRAM]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `1T1C/6T 셀 구조` · `리프레시(Refresh)` · `접근시간`
- **두음 힌트**: 1T1C·6T (셀 구조: DRAM은 트랜지스터1개+커패시터1개(1T1C), SRAM은 트랜지스터6개 교차결합 인버터(6T))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/dram-sram-comparison" >}})

</details>

<details>
<summary><strong>34. [C] RISC-V 오픈소스 명령어 집합 구조</strong></summary>

- **1. 정의 (1줄)**: UC Berkeley가 2010년 공개한 오픈소스 명령어 집합 구조(ISA)이다.
- **2. 구성도 (네모 3개)**: `[Base ISA]  →  [모듈형 Extension]  →  [개방형 CPU 생태계]`
- **3. 키워드 (3개)**: `오픈소스 ISA` · `모듈식 확장(I/M/A/F/D)` · `RV32/RV64/RV128`
- **두음 힌트**: I·M·A·F·D (RISC-V 기본/확장 모듈 5종: I 기본 정수 연산, M 곱셈/나눗셈, A Atomic, F 단정도 부동소수점, D 배정도 부동소수점)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/risc-v-isa" >}})

</details>

<details>
<summary><strong>35. [C] TCAM (Ternary Content Addressable Memory)</strong></summary>

- **1. 정의 (1줄)**: 주소가 아닌 저장된 데이터 내용으로 전체 메모리를 단일 클럭 사이클에 병렬 탐색하는 특수 연상 메모리이다.
- **2. 구성도 (네모 3개)**: `[검색 Key]  →  [TCAM 0·1·X 병렬매칭]  →  [최장일치·고속 라우팅]`
- **3. 키워드 (3개)**: `TCAM` · `CAM(연상메모리)` · `Don't Care(X)`
- **두음 힌트**: 0·1·X (TCAM 3가지 상태: 0, 1, Don't Care(X) → 마스크 기반 최장접두사일치 LPM)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/tcam-content-addressable-memory" >}})

</details>

<details>
<summary><strong>36. [C] 블록·파일·오브젝트 스토리지 비교</strong></summary>

- **1. 정의 (1줄)**: 데이터 저장 단위와 접근 방식이 근본적으로 다른 블록·파일·오브젝트 3대 스토리지 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[Block: 볼륨]  ↔  [File: 계층경로]  ↔  [Object: 메타데이터]`
- **3. 키워드 (3개)**: `iSCSI/FC` · `NFS/SMB` · `S3 REST API`
- **두음 힌트**: 블·파·오 (스토리지 3대 저장단위 유형: 블록, 파일, 오브젝트)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/storage-types-block-file-object" >}})

</details>

<details>
<summary><strong>37. [C] 블록체인 네트워크 유형 (퍼블릭/프라이빗/컨소시엄)</strong></summary>

- **1. 정의 (1줄)**: 참여 범위와 권한 제어 방식에 따라 누구나 참여하는 퍼블릭, 허가된 주체만 참여하는 프라이빗, 다수 기관이 공동 운영하는 컨소시엄으로 구분하는 블록체인 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[탈중앙화 ↑, 성능 ↓, 익명성 ↑]  →  [중간]  →  [중앙화 ↑, 성능 ↑, 투명성 ↓]`
- **3. 키워드 (3개)**: `탈중앙화 수준` · `PoW/PoS/PBFT/PoA` · `트랜잭션 속도(TPS)`
- **두음 힌트**: 퍼·프·컨 (블록체인 네트워크 3대 유형: 퍼블릭 Public, 프라이빗 Private, 컨소시엄 Consortium)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/blockchain-network-types" >}})

</details>

<details>
<summary><strong>38. [C] 세그멘테이션 오류와 메모리 보호 메커니즘</strong></summary>

- **1. 정의 (1줄)**: 권한이 없거나 잘못된 메모리 영역에 접근할 때 MMU가 이를 감지해 OS가 SIGSEGV 시그널을 발생시키는 메모리 보호 오류이다.
- **2. 구성도 (네모 3개)**: `[일반 논리 오류]  ↔  [세그멘테이션 오류]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `SIGSEGV` · `NULL 포인터` · `댕글링 포인터`
- **두음 힌트**: 널·댕·버·스·읽 (세그폴트 5대 발생 원인: 널포인터 역참조, 댕글링 포인터, 버퍼 오버플로우, 스택 오버플로우, 읽기전용 영역 쓰기)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/segmentation-fault-memory-protection" >}})

</details>

<details>
<summary><strong>39. [C] 시스템 버스와 버스 중재</strong></summary>

- **1. 정의 (1줄)**: CPU·메모리·I/O 장치 간 주소·데이터·제어 신호를 전달하는 공유 통신 경로가 시스템 버스이며, 여러 장치가 동시에 버스를 점유하려 할 때 충돌을 방지하는 절차가 버스 중재이다.
- **2. 구성도 (네모 3개)**: `[데이지 체인]  ↔  [독립 요청]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `주소/데이터/제어 버스` · `집중식/분산식 중재` · `데이지 체인`
- **두음 힌트**: 주·데·제 (시스템 버스 3대 구성: 주소 버스(단방향), 데이터 버스(양방향), 제어 버스(양방향))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/system-bus-arbitration" >}})

</details>

<details>
<summary><strong>40. [C] 영상압축기법 (무손실·손실·혼합)</strong></summary>

- **1. 정의 (1줄)**: 멀티미디어의 저장·전송 효율을 높이기 위해 데이터 크기를 줄이는 기법이다.
- **2. 구성도 (네모 3개)**: `[원본 영상]  →  [P프레임]  →  [B프레임]`
- **3. 키워드 (3개)**: `RLE/허프만/LZW` · `DCT/웨이블릿 변환` · `모션 보상`
- **두음 힌트**: 무·손·혼 (영상압축 3대 분류: 무손실 Lossless, 손실 Lossy, 혼합 Hybrid)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/video-compression" >}})

</details>

<details>
<summary><strong>41. [C] 저장장치 다중화 및 신뢰성 RAID</strong></summary>

- **1. 정의 (1줄)**: 복수의 독립된 물리 디스크를 논리적으로 통합하는 저장장치 다중화 기술이다.
- **2. 구성도 (네모 3개)**: `[Disk·데이터]  →  [Striping·Mirroring·Parity]  →  [성능·가용성·용량]`
- **3. 키워드 (3개)**: `Striping / Mirroring / Parity` · `RAID 0/1/5/6` · `RAID 10`
- **두음 힌트**: 영·일·오·육 (핵심 RAID 레벨 유형: 0 스트라이핑, 1 미러링, 5 분산 패리티, 6 이중 분산 패리티)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/raid-storage" >}})

</details>

<details>
<summary><strong>42. [C] 정보시스템 하드웨어 규모산정 방법</strong></summary>

- **1. 정의 (1줄)**: 공공기관 정보시스템 구축 시 CPU·메모리·스토리지 등 하드웨어 적정 규모를 산정하는 TTA 단체표준이다.
- **2. 구성도 (네모 3개)**: `[업무량·사용자·TPS]  →  [CPU·메모리·디스크 산정]  →  [보정·최종 사양]`
- **3. 키워드 (3개)**: `TPC-C/SPEC CPU 벤치마크` · `유사 시스템 보정 계수` · `피크 부하`
- **두음 힌트**: 기·유·용 (HW 규모산정 3대 방법: 기준 성능법 Benchmark, 유사 시스템 기준법 Reference, 용량 계획법 Capacity Planning)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/hw-sizing-guideline" >}})

</details>

<details>
<summary><strong>43. [C] 좀비 프로세스와 고아 프로세스</strong></summary>

- **1. 정의 (1줄)**: 자식이 종료됐는데 부모가 wait()로 상태를 회수하지 않아 프로세스 테이블에 남은 좀비 프로세스와, 부모가 먼저 종료되어 init(PID 1)이 자동 입양하는 고아 프로세스를 아우르는 개념이다.
- **2. 구성도 (네모 3개)**: `[좀비 프로세스]  ↔  [고아 프로세스]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `wait()/waitpid()` · `SIGCHLD` · `PID 고갈`
- **두음 힌트**: W·S·부·더 (좀비 해소 4기법: Wait()/waitpid() 호출, SIGCHLD 핸들러, 부모 프로세스 재시작, 더블 fork)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/zombie-orphan-process" >}})

</details>

<details>
<summary><strong>44. [C] 중앙은행 디지털 화폐 (CBDC)</strong></summary>

- **1. 정의 (1줄)**: 중앙은행이 직접 발행하는 법정화폐(Fiat Currency)의 디지털 형태이다.
- **2. 구성도 (네모 3개)**: `[직접형]  →  [간접형]  →  [혼합형]`
- **3. 키워드 (3개)**: `법정화폐` · `아키텍처 유형(직·간·혼)` · `분산원장(DLT)`
- **두음 힌트**: 직·간·혼 (아키텍처 유형: 직접형, 간접형, 혼합형)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/cbdc" >}})

</details>

<details>
<summary><strong>45. [C] 차세대 초고속 메모리 기술 HBM/CXL/PIM</strong></summary>

- **1. 정의 (1줄)**: CPU·GPU와 메모리 간 데이터 전송 병목(Memory Wall)을 해소하기 위해 고안된 수직 적층형 HBM, 초고속 인터커넥트 CXL, 메모리 칩 내부 연산 기술 PIM을 아우르는 기술이다.
- **2. 구성도 (네모 3개)**: `[HBM: 대역폭]  ↔  [CXL: 메모리 공유]  ↔  [PIM: 연산 이동]`
- **3. 키워드 (3개)**: `TSV` · `Silicon Interposer` · `CXL 3대 프로토콜`
- **두음 힌트**: 에이치·씨·피 (AI 가속용 3대 차세대 메모리 기술: 수직적층 HBM, 메모리풀링 CXL, 메모리내부연산 PIM)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/hbm-cxl-pim" >}})

</details>

<details>
<summary><strong>46. [C] 칩렛(Chiplet) 아키텍처와 어드밴스드 패키징</strong></summary>

- **1. 정의 (1줄)**: 단일 대형 반도체(모놀리식 다이)를 기능별 소형 칩(칩렛)으로 분할 제조한 뒤, 어드밴스드 패키징과 고속 인터커넥트로 결합해 수율·비용·성능 한계를 돌파하는 반도체 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[모놀리식 SoC]  ↔  [칩렛]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `칩렛(Chiplet)` · `모놀리식(Monolithic)` · `2.5D 실리콘 인터포저`
- **두음 힌트**: 수·이·비·모 (칩렛 4대 장점: 수율 극대화, 이기종 공정 결합, 개발 비용 절감, 모듈 재사용)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/chiplet-advanced-packaging" >}})

</details>

<details>
<summary><strong>47. [C] 캐시메모리 및 일관성</strong></summary>

- **1. 정의 (1줄)**: CPU와 메모리 간 속도 차이를 줄이는 고속 임시 저장소가 캐시이며, 멀티코어 환경에서 각 코어의 로컬 캐시 사본을 동일하게 유지하는 기술이 캐시 일관성 제어(MESI)이다.
- **2. 구성도 (네모 3개)**: `[멀티코어 사설 Cache]  →  [Snooping·Directory·MESI]  →  [공유데이터 일관성]`
- **3. 키워드 (3개)**: `국한성(시·공)` · `매핑(직·완·세)` · `Write-Back/Through`
- **두음 힌트**: 직·완·세 (캐시 주소 매핑 3대 기법: 직접 매핑 Direct, 완전 연관 Fully, 세트 연관 Set)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/cache-coherence" >}})

</details>

<details>
<summary><strong>48. [C] 컴퓨터 기본구조와 폰노이만·하버드 아키텍처</strong></summary>

- **1. 정의 (1줄)**: 5대 장치를 버스로 연결해 명령어·데이터를 메모리에 함께 저장·실행하는 폰노이만(Stored-program)과, 메모리·버스를 물리 분리해 동시 접근하는 하버드 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[폰노이만 아키텍처]  ↔  [하버드 아키텍처]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `5대 구성요소` · `Stored-program` · `Fetch-Decode-Execute`
- **두음 힌트**: 입·출·기·연·제 (컴퓨터시스템 5대 구성요소: 입력장치, 출력장치, 기억장치, 연산장치(ALU), 제어장치(CU))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/computer-architecture-von-neumann-harvard" >}})

</details>

<details>
<summary><strong>49. [C] 폴락의 법칙 (Pollack's Rule)</strong></summary>

- **1. 정의 (1줄)**: 단일 프로세서 코어의 복잡도(면적·트랜지스터 수)를 2배로 늘려도 연산 성능은 제곱근(√2, 약 40%) 수준만 증가한다는 경험 법칙이다.
- **2. 구성도 (네모 3개)**: `[단일 코어 면적 2배]  →  [소형 코어 2개 병렬]  →  [핵심 공식]`
- **3. 키워드 (3개)**: `폴락의 법칙` · `성능∝√면적` · `멀티코어`
- **두음 힌트**: 면·제·멀 (폴락의 법칙 핵심: 코어 면적 2배 ➔ 성능 제곱근(√2≈1.4배) 증가 ➔ 멀티코어 전환 근거)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/04_ComputerSystems/pollacks-rule-multicore" >}})

</details>
