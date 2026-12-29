---
title: "컴퓨터시스템 앵커노트"
weight: 4
tags: ["앵커노트", "컴퓨터시스템", "백지훈련", "1교시"]
draft: false
---

# 컴퓨터시스템 — 3줄 앵커노트 (58개)

> **분포**: **A급 18개** · B급 23개 · C급 17개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 (1줄) ② 구성도 (네모 3개) ③ 키워드 (3개)**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(두음과 상세 답안은 링노트·서브노트 참고)*

## A급 — 매일 2분 착화 (최우선) (18개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] AI 데이터센터·슈퍼컴퓨팅 인프라 구축 기술</strong></summary>

- **1. 정의 (1줄)**: GPU·NPU를 대규모 집적한 AI 데이터센터를 저지연 인터커넥트·고대역 DCI·액체냉각으로 구성하며, 「AIDC 특별법」(2026.6.9 공포, 2027.3.10 시행 예정)이 국가 지원 체계를 뒷받침한다.
- **2. 구성도 (네모 3개)**: `[GPU·NPU 클러스터]  →  [고속 패브릭·DCI·냉각]  →  [대규모 AI 학습·추론]`
- **3. 키워드 (3개)**: `RDMA/IB/RoCE/NVLink` · `Spine-Leaf/Fat-Tree` · `DLC·액침`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/ai-datacenter-infra" >}})

</details>

<details>
<summary><strong>02. [A] AVL 트리 (자가 균형 이진탐색트리)</strong></summary>

- **1. 정의 (1줄)**: 모든 노드에서 왼쪽과 오른쪽 서브트리의 높이 차이인 균형인수(BF)를 -1, 0, +1 범위로 유지하는 자가 균형 이진탐색트리이다.
- **2. 구성도 (네모 3개)**: `[균형인수(BF: -1·0·+1)]  →  [LL·RR·LR·RL 회전복원]  →  [편향 방지·O(log N) 보장]`
- **3. 키워드 (3개)**: `균형인수(BF = 좌높이-우높이)` · `LL/RR/LR/RL 회전` · `O(log N) 보장`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/tree-algorithms-btree-avl" >}})

</details>

<details>
<summary><strong>03. [A] B-트리 (B-Tree / B+Tree)</strong></summary>

- **1. 정의 (1줄)**: 한 노드에 다수의 키를 저장하고 모든 리프 노드의 깊이를 동일하게 유지하는 다진 균형 탐색 트리이다.
- **2. 구성도 (네모 3개)**: `[다진 균형·동일 리프깊이]  →  [노드 분할·병합·리프연결]  →  [디스크 I/O 최소화·DB인덱스]`
- **3. 키워드 (3개)**: `다진 균형 트리` · `노드 분할/병합` · `O(log N) 탐색`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/tree-algorithms-btree-avl" >}})

</details>

<details>
<summary><strong>04. [A] CPU 스케줄링 (선점·비선점·실시간)</strong></summary>

- **1. 정의 (1줄)**: 한정된 CPU 코어를 준비 큐의 프로세스·스레드에 배분하는 커널 정책이다.
- **2. 구성도 (네모 3개)**: `[준비 큐 프로세스]  →  [FCFS·SJF·RR·MLFQ·EDF]  →  [대기시간·응답·마감 최적화]`
- **3. 키워드 (3개)**: `FCFS` · `SJF/SRTF` · `Round Robin`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/os-scheduling" >}})

</details>

<details>
<summary><strong>05. [A] CPU 주소지정방식(Addressing Mode)</strong></summary>

- **1. 정의 (1줄)**: 명령어 피연산자(Operand) 필드를 해석해 실제 데이터의 유효주소(EA)를 결정하는 규칙으로, 선택 방식에 따라 메모리 접근 횟수와 표현 주소 범위가 달라진다.
- **2. 구성도 (네모 3개)**: `[명령어·Operand]  →  [직접·간접·인덱스 주소지정]  →  [유효주소·데이터 접근]`
- **3. 키워드 (3개)**: `유효주소(EA)` · `Immediate/Direct/Indirect` · `PC Relative`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/cpu-addressing-mode" >}})

</details>

<details>
<summary><strong>06. [A] GPU 및 GPGPU (CUDA Core·SM·Warp·Tensor Core)</strong></summary>

- **1. 정의 (1줄)**: 수천 개의 경량 연산 코어(CUDA Core)를 SIMT 구조로 묶어 대규모 행렬·벡터 병렬 연산을 처리하는 프로세서이다.
- **2. 구성도 (네모 3개)**: `[대규모 행렬·벡터 연산]  →  [SIMT·SM·Warp·Tensor]  →  [고대역폭 AI·과학 병렬처리]`
- **3. 키워드 (3개)**: `SIMT` · `CUDA Core` · `SM`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/parallel-computing-npu" >}})

</details>

<details>
<summary><strong>07. [A] NAND 플래시 · SSD (FTL · 수명관리)</strong></summary>

- **1. 정의 (1줄)**: NAND 플래시 셀을 기반으로 블록·페이지 단위 읽기와 블록 단위 소거 특성을 갖는 대용량 저장장치이다.
- **2. 구성도 (네모 3개)**: `[페이지읽기·블록소거]  →  [FTL·웨어레벨링·TRIM]  →  [쓰기증폭(WA) 완화·수명]`
- **3. 키워드 (3개)**: `SLC/MLC/TLC/QLC` · `Write Amplification` · `FTL`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/nonvolatile-memory-rom-fram-ssd" >}})

</details>

<details>
<summary><strong>08. [A] 메모리 계층구조와 메모리 벽 (Memory Hierarchy & Memory Wall)</strong></summary>

- **1. 정의 (1줄)**: 지역성을 활용해 저장장치를 계층 배치하는 메모리 계층구조와, 연산·메모리 속도 격차(메모리 벽)를 HBM 대역폭 확장·CXL 3.0 풀링으로 완화하는 구조이다.
- **2. 구성도 (네모 3개)**: `[Register·Cache·DRAM·Storage]  →  [CPU-메모리 성능격차]  →  [HBM·CXL·PIM 완화]`
- **3. 키워드 (3개)**: `지역성(시·공)` · `Roofline/메모리바운드` · `폰노이만 병목`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/memory-hierarchy-wall" >}})

</details>

<details>
<summary><strong>09. [A] 메모리 인터리빙(Memory Interleaving)</strong></summary>

- **1. 정의 (1줄)**: 주기억장치를 k개 독립 뱅크(Bank)로 분할하고 연속 주소를 분산 배치해 동시 접근하는 대역폭 향상 기법으로, k-way 구성 시 이론상 k배 대역폭을 얻는다.
- **2. 구성도 (네모 3개)**: `[저위 인터리빙]  →  [고위 인터리빙]  →  [파이프라인 연계]`
- **3. 키워드 (3개)**: `저위/고위 인터리빙` · `뱅크(Bank)` · `뱅크 충돌`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/memory-interleaving" >}})

</details>

<details>
<summary><strong>10. [A] 문맥교환 (Context Switch)</strong></summary>

- **1. 정의 (1줄)**: 멀티태스킹 환경에서 CPU 제어권을 다른 프로세스로 넘길 때, 실행 중이던 프로세스의 레지스터·PC·PSW 등 문맥을 PCB에 저장하고 다음 프로세스의 문맥을 복원하는 과정이다.
- **2. 구성도 (네모 3개)**: `[인터럽트·타임슬라이스]  →  [PCB 문맥 저장·복원]  →  [TLB플러시 오버헤드·ASID]`
- **3. 키워드 (3개)**: `PCB 저장/복원` · `타임슬라이스 만료/인터럽트` · `TLB 플러시`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/process-lifecycle-context-switch" >}})

</details>

<details>
<summary><strong>11. [A] 서버·네트워크 이중화 실무 (L4/SW/공공망 사례)</strong></summary>

- **1. 정의 (1줄)**: 단일 서버 장애를 차단하는 L4 스위치·SW 기반 서버 이중화와, 화재·정전 등 공공망 장애에 대비한 인프라·백업복구·이중화 대응 체계이다.
- **2. 구성도 (네모 3개)**: `[장애 감지]  →  [L4·HA·네트워크 이중화]  →  [Failover·서비스 연속성]`
- **3. 키워드 (3개)**: `VIP/Health Check` · `HAProxy/Keepalived(VRRP)` · `로드밸런싱`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/server-network-redundancy" >}})

</details>

<details>
<summary><strong>12. [A] 서버리스 컴퓨팅 (Serverless / FaaS)</strong></summary>

- **1. 정의 (1줄)**: 서버 인프라를 직접 관리하지 않고 함수(Function) 단위로 코드를 실행하는 클라우드 모델로, 제공자가 프로비저닝·스케일링을 자동 처리하고 실행량만큼 과금(Pay-per-use)한다.
- **2. 구성도 (네모 3개)**: `[이벤트 트리거]  →  [함수 실행]  →  [외부 저장소]`
- **3. 키워드 (3개)**: `FaaS` · `IaaS/PaaS/CaaS` · `콜드 스타트`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/serverless-faas" >}})

</details>

<details>
<summary><strong>13. [A] 신경망 처리장치 (NPU, Neural Processing Unit)</strong></summary>

- **1. 정의 (1줄)**: 딥러닝의 핵심인 행렬 곱셈·누적(MAC)과 컨볼루션 연산에 하드웨어 회로를 특화해 GPU 대비 전력 효율(TOPS/W)과 추론 지연 성능을 극대화한 AI 전용 프로세서이다.
- **2. 구성도 (네모 3개)**: `[딥러닝 MAC·컨볼루션]  →  [온칩SRAM·INT8/4 양자화]  →  [고전력효율(TOPS/W)·저지연]`
- **3. 키워드 (3개)**: `MAC 어레이` · `온칩 SRAM` · `TOPS/W 전력효율`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/parallel-computing-npu" >}})

</details>

<details>
<summary><strong>14. [A] 유전 알고리즘</strong></summary>

- **1. 정의 (1줄)**: 다윈 진화론의 자연선택·유전·돌연변이를 모방한 메타휴리스틱 최적화 알고리즘이다.
- **2. 구성도 (네모 3개)**: `[초기 개체군 생성]  →  [교차]  →  [새 개체군 생성]`
- **3. 키워드 (3개)**: `염색체/유전자/적합도/개체군` · `선택/교차/돌연변이` · `엘리트주의`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/genetic-algorithm" >}})

</details>

<details>
<summary><strong>15. [A] 이중 모드(Dual Mode)와 보호 링(Protection Ring)</strong></summary>

- **1. 정의 (1줄)**: CPU가 PSW Mode Bit로 사용자·커널 모드를 구분해 특권 명령어 직접 실행을 차단하고(위반 시 Trap), x86 보호 링(Ring 0~3·Ring -1)으로 권한을 계층화하는 보호 기법이다.
- **2. 구성도 (네모 3개)**: `[User·Kernel Mode]  →  [Protection Ring·권한검사]  →  [격리·시스템 보호]`
- **3. 키워드 (3개)**: `Mode Bit` · `특권 명령어` · `시스템 콜(SYSCALL)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/dual-mode-privilege-ring" >}})

</details>

<details>
<summary><strong>16. [A] 이진트리 순회 (전위·중위·후위)</strong></summary>

- **1. 정의 (1줄)**: 이진트리의 모든 노드를 중복 없이 방문하는 체계적 탐색 방법으로, 루트(N) 방문 시점에 따라 전위(N→L→R)·중위(L→N→R)·후위(L→R→N) 순회로 나뉜다.
- **2. 구성도 (네모 3개)**: `[전위(NLR)·중위(LNR)]  →  [후위(LRN)·DFS 스택/재귀]  →  [BST정렬·수식트리 계산]`
- **3. 키워드 (3개)**: `전위(NLR)` · `중위(LNR/정렬)` · `후위(LRN/수식트리)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/tree-algorithms-btree-avl" >}})

</details>

<details>
<summary><strong>17. [A] 재해복구 전략과 고가용성 목표지표 (DR Strategy, RTO/RPO, Five Nines)</strong></summary>

- **1. 정의 (1줄)**: RTO/RPO 기준 DR 전략(Pilot·Warm·Active-Active), FTS·HA, 연 5.26분(99.999%) Five Nines 고가용성 체계이다.
- **2. 구성도 (네모 3개)**: `[RTO·RPO·업무등급]  →  [Pilot·Warm·Active-Active]  →  [가용성·비용 최적화]`
- **3. 키워드 (3개)**: `RTO/RPO` · `Pilot/Warm/Active-Active` · `FTS/HA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/dr-strategy-availability" >}})

</details>

<details>
<summary><strong>18. [A] 프로세스 상태 전이 및 PCB (Process Control Block)</strong></summary>

- **1. 정의 (1줄)**: 실행 중인 프로그램인 프로세스는 New → Ready → Running → Waiting → Terminated 5대 상태를 거치며, OS는 각 프로세스의 PID·상태·PC·레지스터·메모리 정보를 커널 자료구조인 PCB에 저장·관리한다.
- **2. 구성도 (네모 3개)**: `[New→Ready→Run→Wait]  →  [PCB(PID·PC·레지스터)]  →  [커널 프로세스 수명관리]`
- **3. 키워드 (3개)**: `5대 상태 전이` · `PCB` · `fork/exec/wait/exit`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/process-lifecycle-context-switch" >}})

</details>

## B급 — 주 2~3회 확장 (23개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>19. [B] ASIC (주문형 반도체)</strong></summary>

- **1. 정의 (1줄)**: 특정 용도와 연산에 최적화해 처음부터 전용으로 설계·제작하는 반도체이다.
- **2. 구성도 (네모 3개)**: `[요구사항정의]  →  [검증]  →  [성능/전력효율]`
- **3. 키워드 (3개)**: `NRE 비용` · `RTL/합성/P&R` · `파운드리`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/asic" >}})

</details>

<details>
<summary><strong>20. [B] CPU 내부 레지스터 및 상태 플래그</strong></summary>

- **1. 정의 (1줄)**: Fetch-Decode-Execute 과정에서 쓰는 초고속 내부 저장소가 레지스터이며, ALU 연산 결과와 CPU 상태를 기록해 조건 분기의 근거가 되는 것이 상태레지스터(SR·PSW) 조건플래그이다.
- **2. 구성도 (네모 3개)**: `[PC]  →  [ALU]  →  [조건 분기 명령 판단]`
- **3. 키워드 (3개)**: `PC/IR/MAR/MBR/AC` · `GPR` · `SP/FP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/cpu-registers-status-flags" >}})

</details>

<details>
<summary><strong>21. [B] DMA 및 인터럽트</strong></summary>

- **1. 정의 (1줄)**: CPU 개입 없이 I/O 장치와 메모리가 데이터를 직접 전송하는 DMA 기술과, 예외나 이벤트 발생 시 실행 제어권을 ISR로 전환하는 인터럽트 하드웨어 메커니즘이다.
- **2. 구성도 (네모 3개)**: `[CPU]  →  [시스템 버스]  →  [메인 메모리]`
- **3. 키워드 (3개)**: `사이클 스틸링` · `버스트 모드` · `Polling·Daisy-Chain·Vector`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/dma-interrupt" >}})

</details>

<details>
<summary><strong>22. [B] IPC(프로세스 간 통신) 및 시스템 콜</strong></summary>

- **1. 정의 (1줄)**: 독립된 메모리 공간을 가진 프로세스들이 데이터를 교환·동기화하는 OS 메커니즘이 IPC이며, 사용자 프로그램이 커널 서비스를 요청하기 위해 커널 모드로 전환하는 유일한 경로가 시스템 콜이다.
- **2. 구성도 (네모 3개)**: `[사용자 프로세스]  →  [IPC·System Call·Kernel]  →  [통신·자원서비스]`
- **3. 키워드 (3개)**: `공유메모리/메시지패싱/파이프/소켓/시그널` · `뮤텍스/세마포어/모니터` · `소프트웨어 인터럽트`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/ipc-system-call" >}})

</details>

<details>
<summary><strong>23. [B] MMU 및 가상메모리</strong></summary>

- **1. 정의 (1줄)**: 물리 메모리의 용량 한계를 극복하기 위해 보조기억장치를 확장 활용하는 가상 메모리 기술과, 가상·물리 주소를 하드웨어로 고속 변환하고 불법 접근을 막는 MMU 장치이다.
- **2. 구성도 (네모 3개)**: `[CPU]  →  [Page Table]  →  [스왑디스크]`
- **3. 키워드 (3개)**: `Paging/Segmentation` · `내부/외부 단편화` · `TLB 캐시`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/mmu-virtual-memory" >}})

</details>

<details>
<summary><strong>24. [B] PNM(Processing Near Memory)과 PIM(Processing In Memory)</strong></summary>

- **1. 정의 (1줄)**: CPU와 메모리 간 데이터 이동으로 생기는 폰노이만 병목(Memory Wall)을 해소하기 위해, 연산 유닛을 메모리 근처(PNM)나 메모리 다이 내부(PIM)에 배치하는 차세대 컴퓨팅 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[PNM]  ↔  [PIM]  →  [비교축: 연산위치]`
- **3. 키워드 (3개)**: `PNM` · `PIM` · `폰 노이만 병목(Memory Wall)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/pnm-pim-memory-centric" >}})

</details>

<details>
<summary><strong>25. [B] 교착상태 및 은행가 알고리즘</strong></summary>

- **1. 정의 (1줄)**: 프로세스들이 자원을 무한 대기하는 교착상태(발생 조건: 상·점·비·환)를 다루며, 시스템이 안전 상태(Safe State)를 유지하도록 자원 할당을 동적 검증하는 기법이 은행가 알고리즘이다.
- **2. 구성도 (네모 3개)**: `[상호배제·점유대기·비선점·환형대기]  →  [은행가 안전성 검사]  →  [교착 예방·회피]`
- **3. 키워드 (3개)**: `상·점·비·환` · `예·회·발·복` · `자원 할당 그래프`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/deadlock-banker" >}})

</details>

<details>
<summary><strong>26. [B] 그래프 순회 (DFS vs BFS)</strong></summary>

- **1. 정의 (1줄)**: 그래프의 모든 정점을 중복 없이 방문하는 기본 탐색 기법이다.
- **2. 구성도 (네모 3개)**: `[DFS: 스택·재귀·깊이]  ↔  [BFS: 큐·너비·최단경로]  →  [비교축: 자료구조·활용·O(V+E)]`
- **3. 키워드 (3개)**: `DFS(스택/재귀)` · `BFS(큐)` · `시간복잡도 O(V+E)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/algorithm-design-paradigms" >}})

</details>

<details>
<summary><strong>27. [B] 디스크 스케줄링 (탐색·회전지연)</strong></summary>

- **1. 정의 (1줄)**: 기계식 디스크(HDD)의 헤드 이동거리(탐색시간)와 회전지연을 최소화하도록 I/O 요청 순서를 재배열하는 기법이다.
- **2. 구성도 (네모 3개)**: `[디스크 I/O 요청 큐]  →  [SSTF·SCAN·C-SCAN·SLTF]  →  [탐색·회전지연·기아 최소화]`
- **3. 키워드 (3개)**: `SSTF` · `SCAN(엘리베이터)` · `C-SCAN`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/os-scheduling" >}})

</details>

<details>
<summary><strong>28. [B] 병렬 컴퓨팅 및 Flynn 분류 (SISD·SIMD·MISD·MIMD)</strong></summary>

- **1. 정의 (1줄)**: 큰 문제를 분할해 다수 프로세서가 동시 연산하는 컴퓨팅 기법으로, 명령어와 데이터 스트림의 단일·다중 조합에 따라 SISD·SIMD·MISD·MIMD 4종으로 분류한다.
- **2. 구성도 (네모 3개)**: `[명령어·데이터 스트림]  →  [SISD·SIMD·MISD·MIMD]  →  [병렬성·암달의 법칙 한계]`
- **3. 키워드 (3개)**: `Flynn 분류` · `SISD/SIMD/MISD/MIMD` · `암달의 법칙`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/parallel-computing-npu" >}})

</details>

<details>
<summary><strong>29. [B] 비휘발성 메모리 (ROM · FRAM)</strong></summary>

- **1. 정의 (1줄)**: 전원 차단 시에도 데이터를 유지하는 반도체 메모리이다. 펌웨어용 ROM 계열(Mask·PROM·EPROM·EEPROM·Flash)과, 강유전체 분극으로 고속·고내구를 제공하는 비휘발성 RAM인 FRAM(ROM 아님)으로 구분한다.
- **2. 구성도 (네모 3개)**: `[ROM 계열: 펌웨어·XIP]  ↔  [FRAM: 강유전체·고속RAM]  →  [비교축: 쓰기성·내구성·용도]`
- **3. 키워드 (3개)**: `Mask ROM` · `PROM/EPROM/EEPROM` · `NOR/NAND Flash`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/nonvolatile-memory-rom-fram-ssd" >}})

</details>

<details>
<summary><strong>30. [B] 스토리지 가상화</strong></summary>

- **1. 정의 (1줄)**: 물리적으로 분산된 이기종 스토리지를 하나의 논리적 풀(Pool)로 통합해 관리하는 기술이다.
- **2. 구성도 (네모 3개)**: `[이기종 물리 스토리지]  →  [가상화 계층]  →  [논리적 스토리지 풀]`
- **3. 키워드 (3개)**: `블록/파일/오브젝트/클라우드 가상화` · `SAN/NAS` · `LUN`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/storage-virtualization" >}})

</details>

<details>
<summary><strong>31. [B] 알고리즘 복잡도와 O-Notation</strong></summary>

- **1. 정의 (1줄)**: 입력 크기 n에 따른 연산 횟수(시간복잡도)와 메모리 사용량(공간복잡도)을 수학적으로 표현하고, 최악 성능의 상한을 O-Notation(Big-O)으로 표기하는 분석 기법이다.
- **2. 구성도 (네모 3개)**: `[퀵 정렬]  ↔  [병합 정렬]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `O/Ω/Θ` · `시간복잡도/공간복잡도` · `정렬 알고리즘 복잡도`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/algorithm-complexity-big-o" >}})

</details>

<details>
<summary><strong>32. [B] 알고리즘 설계기법 (분·동·탐·백)</strong></summary>

- **1. 정의 (1줄)**: 복잡한 문제를 체계적으로 해결하는 4대 설계 전략이다. 분할정복(독립 분할), 동적계획법(중복 부분문제·메모이제이션), 탐욕법(지역 최적 선택), 백트래킹(상태공간 트리·가지치기)으로 구분한다.
- **2. 구성도 (네모 3개)**: `[분할정복·DP(메모이제이션)]  →  [탐욕법·백트래킹(가지치기)]  →  [문제특성별 최적해 도출]`
- **3. 키워드 (3개)**: `분할정복` · `DP(메모이제이션)` · `탐욕법(Greedy)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/algorithm-design-paradigms" >}})

</details>

<details>
<summary><strong>33. [B] 엣지 컴퓨팅과 클라우드 컴퓨팅 비교</strong></summary>

- **1. 정의 (1줄)**: 데이터가 생성되는 말단 디바이스(엣지) 근처에서 연산을 수행해 지연 시간과 대역폭 소비를 줄이는 분산 컴퓨팅 패러다임이다.
- **2. 구성도 (네모 3개)**: `[클라우드 컴퓨팅]  ↔  [엣지 컴퓨팅]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `Cloud-Edge Continuum` · `MEC` · `레이턴시`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/edge-computing" >}})

</details>

<details>
<summary><strong>34. [B] 우선순위 역전 (Priority Inversion) 및 해결 기법</strong></summary>

- **1. 정의 (1줄)**: 저우선순위 태스크가 공유 락을 점유한 상태에서 중우선순위 태스크에 선점되어, 고우선순위 태스크의 실행이 무한 지연되는 실시간 OS 장애 현상이다.
- **2. 구성도 (네모 3개)**: `[저우선 락점유·중우선 선점]  →  [고우선 태스크 무한지연]  →  [우선순위 상속(PIP)·올림(PCP)]`
- **3. 키워드 (3개)**: `실시간 OS(RTOS)` · `락 점유 지연` · `우선순위 상속(PIP)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/os-synchronization" >}})

</details>

<details>
<summary><strong>35. [B] 인터미턴트 컴퓨팅</strong></summary>

- **1. 정의 (1줄)**: 태양광·RF·진동 등 주변 에너지를 수확(Energy Harvesting)해 간헐적으로 동작하는 컴퓨팅 패러다임이다.
- **2. 구성도 (네모 3개)**: `[에너지 하베스팅]  →  [간헐적 실행 시작]  →  [체크포인트에서 복원·재개]`
- **3. 키워드 (3개)**: `에너지 하베스팅` · `비휘발성 메모리(FRAM/MRAM)` · `체크포인팅`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/intermittent-computing" >}})

</details>

<details>
<summary><strong>36. [B] 정렬 알고리즘 (선택정렬/삽입정렬/퀵정렬)</strong></summary>

- **1. 정의 (1줄)**: 미정렬 데이터를 특정 기준에 따라 순서대로 재배치하는 비교 기반 정렬 기법이다.
- **2. 구성도 (네모 3개)**: `[정렬 대상·규모]  →  [선택·삽입·퀵 정렬]  →  [시간·공간 복잡도 비교]`
- **3. 키워드 (3개)**: `비교 기반 정렬` · `분할정복` · `피벗(Pivot)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/sorting-algorithms" >}})

</details>

<details>
<summary><strong>37. [B] 최단경로 알고리즘과 최소신장트리(MST)</strong></summary>

- **1. 정의 (1줄)**: 두 정점 간 간선 가중치 합이 최소인 경로를 찾는 최단경로 알고리즘(Dijkstra·Bellman-Ford·Floyd-Warshall·A*)과, 모든 정점을 최소 비용으로 연결하는 MST(Kruskal·Prim)이다.
- **2. 구성도 (네모 3개)**: `[가중 그래프]  →  [Dijkstra·Bellman-Ford / Kruskal·Prim]  →  [최단경로·MST]`
- **3. 키워드 (3개)**: `단일출발/전체쌍` · `Greedy/DP` · `우선순위 큐`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/shortest-path-mst" >}})

</details>

<details>
<summary><strong>38. [B] 컨테이너 가상화 및 쿠버네티스</strong></summary>

- **1. 정의 (1줄)**: 호스트 OS 커널을 공유하며 프로세스 수준 격리(네·컨)를 구현하는 기술이 컨테이너 가상화이며, 컨테이너의 배포·스케일링·모니터링을 자동화하는 오픈소스 플랫폼이 쿠버네티스이다.
- **2. 구성도 (네모 3개)**: `[컨테이너 이미지]  →  [K8s Control Plane·Worker]  →  [배포·확장·복구]`
- **3. 키워드 (3개)**: `Namespace/cgroups` · `하이퍼바이저 가상화 비교` · `Control Plane(에·이·컨·스)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/k8s-virtualization" >}})

</details>

<details>
<summary><strong>39. [B] 파이프라인 및 해저드</strong></summary>

- **1. 정의 (1줄)**: CPU 명령어 처리 과정을 여러 단계(IF-ID-EX-MEM-WB)로 분할해 중첩 실행하는 파이프라이닝과, 명령어 간 의존성으로 실행이 지연되는 해저드(구·데·제)를 통제하는 기술이다.
- **2. 구성도 (네모 3개)**: `[명령어 파이프라인]  →  [구조·데이터·제어 Hazard]  →  [Forwarding·Stall·예측]`
- **3. 키워드 (3개)**: `5단계 파이프라인` · `구조적/데이터/제어 해저드` · `포워딩 (Forwarding)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/pipeline-hazard" >}})

</details>

<details>
<summary><strong>40. [B] 프로그램 메모리 영역 및 동적 메모리 관리</strong></summary>

- **1. 정의 (1줄)**: OS가 프로세스 메모리를 코드·데이터·힙·스택으로 나누는 메모리 레이아웃과, 런타임 힙 할당·해제인 동적 메모리 할당 및 해제 누락 시 생기는 메모리 누수(Memory Leak)이다.
- **2. 구성도 (네모 3개)**: `[Code·Data·Heap·Stack]  →  [malloc/new·GC]  →  [누수·단편화 관리]`
- **3. 키워드 (3개)**: `Code/Data/Heap/Stack` · `스택 프레임` · `malloc/free`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/memory-areas-dynamic-allocation" >}})

</details>

<details>
<summary><strong>41. [B] 프로세스 동기화 및 임계 영역 (Mutex·Semaphore)</strong></summary>

- **1. 정의 (1줄)**: 다중 프로세스·스레드가 공유 자원에 동시 접근해 발생하는 경쟁 상태(Race Condition)를 막기 위해 임계 영역의 3대 조건(상·진·한)을 보장하는 제어 기법이다.
- **2. 구성도 (네모 3개)**: `[공유자원 경쟁상태]  →  [Mutex·Semaphore·Monitor]  →  [임계영역 3대조건(상·진·한)]`
- **3. 키워드 (3개)**: `임계영역(상·진·한)` · `Race Condition` · `Mutex`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/os-synchronization" >}})

</details>

## C급 — 시험 직전 확인 (17개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>42. [C] DRAM과 SRAM 비교</strong></summary>

- **1. 정의 (1줄)**: 임의 주소에 동일 속도로 읽고 쓰는 휘발성 RAM으로, 커패시터 전하를 저장해 주기적 리프레시가 필요한 DRAM(1T1C)과 플립플롭 래치로 리프레시가 불필요한 SRAM(6T)으로 나뉜다.
- **2. 구성도 (네모 3개)**: `[DRAM]  ↔  [SRAM]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `1T1C/6T 셀 구조` · `리프레시(Refresh)` · `접근시간`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/dram-sram-comparison" >}})

</details>

<details>
<summary><strong>43. [C] RISC-V 오픈소스 명령어 집합 구조</strong></summary>

- **1. 정의 (1줄)**: UC Berkeley가 2010년 공개한 오픈소스 명령어 집합 구조(ISA)이다.
- **2. 구성도 (네모 3개)**: `[Base ISA]  →  [모듈형 Extension]  →  [개방형 CPU 생태계]`
- **3. 키워드 (3개)**: `오픈소스 ISA` · `모듈식 확장(I/M/A/F/D)` · `RV32/RV64/RV128`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/risc-v-isa" >}})

</details>

<details>
<summary><strong>44. [C] TCAM (Ternary Content Addressable Memory)</strong></summary>

- **1. 정의 (1줄)**: 주소가 아닌 저장된 데이터 내용으로 전체 메모리를 단일 클럭 사이클에 병렬 탐색하는 특수 연상 메모리이다.
- **2. 구성도 (네모 3개)**: `[검색 Key]  →  [TCAM 0·1·X 병렬매칭]  →  [최장일치·고속 라우팅]`
- **3. 키워드 (3개)**: `TCAM` · `CAM(연상메모리)` · `Don't Care(X)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/tcam-content-addressable-memory" >}})

</details>

<details>
<summary><strong>45. [C] 블록·파일·오브젝트 스토리지 비교</strong></summary>

- **1. 정의 (1줄)**: 데이터 저장 단위와 접근 방식이 근본적으로 다른 블록·파일·오브젝트 3대 스토리지 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[Block: 볼륨]  ↔  [File: 계층경로]  ↔  [Object: 메타데이터]`
- **3. 키워드 (3개)**: `iSCSI/FC` · `NFS/SMB` · `S3 REST API`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/storage-types-block-file-object" >}})

</details>

<details>
<summary><strong>46. [C] 블록체인 네트워크 유형 (퍼블릭/프라이빗/컨소시엄)</strong></summary>

- **1. 정의 (1줄)**: 참여 범위와 권한 제어 방식에 따라 누구나 참여하는 퍼블릭, 허가된 주체만 참여하는 프라이빗, 다수 기관이 공동 운영하는 컨소시엄으로 구분하는 블록체인 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[탈중앙화 ↑, 성능 ↓, 익명성 ↑]  →  [중간]  →  [중앙화 ↑, 성능 ↑, 투명성 ↓]`
- **3. 키워드 (3개)**: `탈중앙화 수준` · `PoW/PoS/PBFT/PoA` · `트랜잭션 속도(TPS)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/blockchain-network-types" >}})

</details>

<details>
<summary><strong>47. [C] 세그멘테이션 오류와 메모리 보호 메커니즘</strong></summary>

- **1. 정의 (1줄)**: 권한이 없거나 잘못된 메모리 영역에 접근할 때 MMU가 이를 감지해 OS가 SIGSEGV 시그널을 발생시키는 메모리 보호 오류이다.
- **2. 구성도 (네모 3개)**: `[일반 논리 오류]  ↔  [세그멘테이션 오류]  →  [비교축: 감지주체·결과]`
- **3. 키워드 (3개)**: `SIGSEGV` · `NULL 포인터` · `댕글링 포인터`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/segmentation-fault-memory-protection" >}})

</details>

<details>
<summary><strong>48. [C] 시스템 버스와 버스 중재</strong></summary>

- **1. 정의 (1줄)**: CPU·메모리·I/O 장치 간 주소·데이터·제어 신호를 전달하는 공유 통신 경로가 시스템 버스이며, 여러 장치가 동시에 버스를 점유하려 할 때 충돌을 방지하는 절차가 버스 중재이다.
- **2. 구성도 (네모 3개)**: `[데이지 체인]  ↔  [독립 요청]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `주소/데이터/제어 버스` · `집중식/분산식 중재` · `데이지 체인`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/system-bus-arbitration" >}})

</details>

<details>
<summary><strong>49. [C] 영상압축기법 (무손실·손실·혼합)</strong></summary>

- **1. 정의 (1줄)**: 멀티미디어의 저장·전송 효율을 높이기 위해 데이터 크기를 줄이는 기법이다.
- **2. 구성도 (네모 3개)**: `[원본 영상]  →  [P프레임]  →  [B프레임]`
- **3. 키워드 (3개)**: `RLE/허프만/LZW` · `DCT/웨이블릿 변환` · `모션 보상`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/video-compression" >}})

</details>

<details>
<summary><strong>50. [C] 저장장치 다중화 및 신뢰성 RAID</strong></summary>

- **1. 정의 (1줄)**: 복수의 독립된 물리 디스크를 논리적으로 통합하는 저장장치 다중화 기술이다.
- **2. 구성도 (네모 3개)**: `[Disk·데이터]  →  [Striping·Mirroring·Parity]  →  [성능·가용성·용량]`
- **3. 키워드 (3개)**: `Striping / Mirroring / Parity` · `RAID 0/1/5/6` · `RAID 10`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/raid-storage" >}})

</details>

<details>
<summary><strong>51. [C] 정보시스템 하드웨어 규모산정 방법</strong></summary>

- **1. 정의 (1줄)**: 공공기관 정보시스템 구축 시 CPU·메모리·스토리지 등 하드웨어 적정 규모를 산정하는 TTA 단체표준이다.
- **2. 구성도 (네모 3개)**: `[업무량·사용자·TPS]  →  [CPU·메모리·디스크 산정]  →  [보정·최종 사양]`
- **3. 키워드 (3개)**: `TPC-C/SPEC CPU 벤치마크` · `유사 시스템 보정 계수` · `피크 부하`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/hw-sizing-guideline" >}})

</details>

<details>
<summary><strong>52. [C] 좀비 프로세스와 고아 프로세스</strong></summary>

- **1. 정의 (1줄)**: 자식이 종료됐는데 부모가 wait()로 상태를 회수하지 않아 프로세스 테이블에 남은 좀비 프로세스와, 부모가 먼저 종료되어 init(PID 1)이 자동 입양하는 고아 프로세스를 아우르는 개념이다.
- **2. 구성도 (네모 3개)**: `[좀비 프로세스]  ↔  [고아 프로세스]  →  [비교축: 자식상태·부모상태·문제점]`
- **3. 키워드 (3개)**: `wait()/waitpid()` · `SIGCHLD` · `PID 고갈`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/zombie-orphan-process" >}})

</details>

<details>
<summary><strong>53. [C] 중앙은행 디지털 화폐 (CBDC)</strong></summary>

- **1. 정의 (1줄)**: 중앙은행이 직접 발행하는 법정화폐(Fiat Currency)의 디지털 형태이다.
- **2. 구성도 (네모 3개)**: `[직접형]  →  [간접형]  →  [혼합형]`
- **3. 키워드 (3개)**: `법정화폐` · `아키텍처 유형(직·간·혼)` · `분산원장(DLT)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/cbdc" >}})

</details>

<details>
<summary><strong>54. [C] 차세대 초고속 메모리 기술 HBM/CXL/PIM</strong></summary>

- **1. 정의 (1줄)**: CPU·GPU와 메모리 간 데이터 전송 병목(Memory Wall)을 해소하기 위해 고안된 수직 적층형 HBM, 초고속 인터커넥트 CXL, 메모리 칩 내부 연산 기술 PIM을 아우르는 기술이다.
- **2. 구성도 (네모 3개)**: `[HBM: 대역폭]  ↔  [CXL: 메모리 공유]  ↔  [PIM: 연산 이동]`
- **3. 키워드 (3개)**: `TSV` · `Silicon Interposer` · `CXL 3대 프로토콜`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/hbm-cxl-pim" >}})

</details>

<details>
<summary><strong>55. [C] 칩렛(Chiplet) 아키텍처와 어드밴스드 패키징</strong></summary>

- **1. 정의 (1줄)**: 단일 대형 반도체(모놀리식 다이)를 기능별 소형 칩(칩렛)으로 분할 제조한 뒤, 어드밴스드 패키징과 고속 인터커넥트로 결합해 수율·비용·성능 한계를 돌파하는 반도체 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[모놀리식 SoC]  ↔  [칩렛]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `칩렛(Chiplet)` · `모놀리식(Monolithic)` · `2.5D 실리콘 인터포저`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/chiplet-advanced-packaging" >}})

</details>

<details>
<summary><strong>56. [C] 캐시메모리 및 일관성</strong></summary>

- **1. 정의 (1줄)**: CPU와 메모리 간 속도 차이를 줄이는 고속 임시 저장소가 캐시이며, 멀티코어 환경에서 각 코어의 로컬 캐시 사본을 동일하게 유지하는 기술이 캐시 일관성 제어(MESI)이다.
- **2. 구성도 (네모 3개)**: `[멀티코어 사설 Cache]  →  [Snooping·Directory·MESI]  →  [공유데이터 일관성]`
- **3. 키워드 (3개)**: `국한성(시·공)` · `매핑(직·완·세)` · `Write-Back/Through`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/cache-coherence" >}})

</details>

<details>
<summary><strong>57. [C] 컴퓨터 기본구조와 폰노이만·하버드 아키텍처</strong></summary>

- **1. 정의 (1줄)**: 5대 장치를 버스로 연결해 명령어·데이터를 메모리에 함께 저장·실행하는 폰노이만(Stored-program)과, 메모리·버스를 물리 분리해 동시 접근하는 하버드 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[폰노이만 아키텍처]  ↔  [하버드 아키텍처]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `5대 구성요소` · `Stored-program` · `Fetch-Decode-Execute`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/computer-architecture-von-neumann-harvard" >}})

</details>

<details>
<summary><strong>58. [C] 폴락의 법칙 (Pollack's Rule)</strong></summary>

- **1. 정의 (1줄)**: 단일 프로세서 코어의 복잡도(면적·트랜지스터 수)를 2배로 늘려도 연산 성능은 제곱근(√2, 약 40%) 수준만 증가한다는 경험 법칙이다.
- **2. 구성도 (네모 3개)**: `[단일 코어 면적 2배]  →  [소형 코어 2개 병렬]  →  [핵심 공식]`
- **3. 키워드 (3개)**: `폴락의 법칙` · `성능∝√면적` · `멀티코어`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/pollacks-rule-multicore" >}})

</details>
