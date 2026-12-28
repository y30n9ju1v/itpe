---
title: "컴퓨터시스템 앵커노트"
weight: 4
tags: ["앵커노트", "컴퓨터시스템", "백지훈련", "1교시"]
draft: false
---

# 컴퓨터시스템 — 3줄 앵커노트 (49개)

> **분포**: **A급 14개** · B급 18개 · C급 17개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 3어절(목적·수단·유형) ② 구성도(네모 3개) ③ 키워드 3개**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(완성형 정의 문장과 두음은 링노트에서 반복 암기)*

## A급 — 매일 2분 착화 (최우선) (14개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] AI 데이터센터·슈퍼컴퓨팅 인프라 구축 기술</strong></summary>

- **1. 정의 3어절**: `목적: 대규모 AI 학습·추론` · `수단: 고대역폭 DCI` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[GPU·NPU 클러스터]  →  [고속 패브릭·DCI·냉각]  →  [대규모 AI 학습·추론]`
- **3. 키워드 (3개)**: `RDMA/InfiniBand/RoCE/NVLink` · `Spine-Leaf/Fat-Tree` · `액침 냉각`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/ai-datacenter-infra" >}})

</details>

<details>
<summary><strong>02. [A] CPU 주소지정방식(Addressing Mode)</strong></summary>

- **1. 정의 3어절**: `목적: 피연산자 필드 해석` · `수단: 유효주소·Immediate` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[명령어·Operand]  →  [직접·간접·인덱스 주소지정]  →  [유효주소·데이터 접근]`
- **3. 키워드 (3개)**: `유효주소(EA)` · `Immediate/Direct/Indirect` · `PC Relative`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/cpu-addressing-mode" >}})

</details>

<details>
<summary><strong>03. [A] 메모리 계층구조와 메모리 벽 (Memory Hierarchy & Memory Wall)</strong></summary>

- **1. 정의 3어절**: `목적: HBM·CXL·PIM 완화` · `수단: 풀링·공유` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[Register·Cache·DRAM·Storage]  →  [CPU-메모리 성능격차]  →  [HBM·CXL·PIM 완화]`
- **3. 키워드 (3개)**: `지역성(시·공)` · `Roofline 모델/메모리바운드` · `폰노이만 병목`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/memory-hierarchy-wall" >}})

</details>

<details>
<summary><strong>04. [A] 메모리 인터리빙(Memory Interleaving)</strong></summary>

- **1. 정의 3어절**: `목적: 파이프라인 연계접근` · `수단: k개의 독립 뱅크` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[저위 인터리빙]  →  [고위 인터리빙]  →  [파이프라인 연계접근]`
- **3. 키워드 (3개)**: `저위/고위 인터리빙` · `뱅크(Bank)` · `대역폭 향상`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/memory-interleaving" >}})

</details>

<details>
<summary><strong>05. [A] 병렬 컴퓨팅 및 NPU AI 가속기</strong></summary>

- **1. 정의 3어절**: `목적: 처리량·전력효율` · `수단: Flynn 분류·암달의 법칙` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[병렬 워크로드]  →  [SIMD·GPU·NPU MAC Array]  →  [처리량·전력효율]`
- **3. 키워드 (3개)**: `Flynn 분류` · `암달의 법칙` · `MAC 어레이`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/parallel-computing-npu" >}})

</details>

<details>
<summary><strong>06. [A] 비휘발성 메모리·저장장치 기술 (ROM/FRAM/SSD)</strong></summary>

- **1. 정의 3어절**: `목적: 비휘발성 저장 기술로, 펌웨어용 ROM 계열` · `수단: 기반 대용량 SSD` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[ROM·Flash]  ↔  [FRAM·차세대 NVM]  ↔  [SSD·FTL]`
- **3. 키워드 (3개)**: `Mask ROM/PROM/EPROM/EEPROM/Flash` · `NOR/NAND Flash` · `XIP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/nonvolatile-memory-rom-fram-ssd" >}})

</details>

<details>
<summary><strong>07. [A] 서버·네트워크 이중화 실무 (L4/SW/공공망 사례)</strong></summary>

- **1. 정의 3어절**: `목적: 단일 서버 장애를 막기` · `수단: 위해 L4 스위치나 소프트웨어` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[장애 감지]  →  [L4·HA·네트워크 이중화]  →  [Failover·서비스 연속성]`
- **3. 키워드 (3개)**: `VIP/Health Check` · `HAProxy/Keepalived(VRRP)` · `로드밸런싱 알고리즘`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/server-network-redundancy" >}})

</details>

<details>
<summary><strong>08. [A] 서버리스 컴퓨팅 (Serverless / FaaS)</strong></summary>

- **1. 정의 3어절**: `목적: 함수 단위로 코드 실행` · `수단: 않고 함수 단위` · `유형: 모델`
- **2. 구성도 (네모 3개)**: `[이벤트 트리거]  →  [함수 실행]  →  [외부 저장소]`
- **3. 키워드 (3개)**: `FaaS` · `IaaS/PaaS/CaaS 비교` · `콜드 스타트`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/serverless-faas" >}})

</details>

<details>
<summary><strong>09. [A] 운영체제 스케줄링 (CPU·디스크)</strong></summary>

- **1. 정의 3어절**: `목적: 정책이다` · `수단: SJF/SRT·FCFS` · `유형: 프로세스`
- **2. 구성도 (네모 3개)**: `[CPU 스케줄링]  ↔  [디스크 스케줄링]  ↔  [실시간 스케줄링]`
- **3. 키워드 (3개)**: `SJF/SRT` · `FCFS` · `Round Robin`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/os-scheduling" >}})

</details>

<details>
<summary><strong>10. [A] 유전 알고리즘</strong></summary>

- **1. 정의 3어절**: `목적: 새 개체군 생성` · `수단: 염색체/유전자/적합도·선택/교차/돌연변이` · `유형: 알고리즘`
- **2. 구성도 (네모 3개)**: `[초기 개체군 생성]  →  [교차]  →  [새 개체군 생성]`
- **3. 키워드 (3개)**: `염색체/유전자/적합도/개체군` · `선택/교차/돌연변이` · `엘리트주의`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/genetic-algorithm" >}})

</details>

<details>
<summary><strong>11. [A] 이중 모드(Dual Mode)와 보호 링(Protection Ring)</strong></summary>

- **1. 정의 3어절**: `목적: 모드와 커널 모드 구분` · `수단: 1비트 Mode Bit` · `유형: 메커니즘`
- **2. 구성도 (네모 3개)**: `[User·Kernel Mode]  →  [Protection Ring·권한검사]  →  [격리·시스템 보호]`
- **3. 키워드 (3개)**: `Mode Bit` · `특권 명령어` · `시스템 콜`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/dual-mode-privilege-ring" >}})

</details>

<details>
<summary><strong>12. [A] 재해복구 전략과 고가용성 목표지표 (DR Strategy, RTO/RPO, Five Nines)</strong></summary>

- **1. 정의 3어절**: `목적: Pilot Light 선택` · `수단: RTO/RPO·FTS/HA` · `유형: 아키텍처`
- **2. 구성도 (네모 3개)**: `[RTO·RPO·업무등급]  →  [Pilot·Warm·Active-Active]  →  [가용성·비용 최적화]`
- **3. 키워드 (3개)**: `RTO/RPO` · `Pilot Light/Warm Standby/Active-Active` · `FTS/HA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/dr-strategy-availability" >}})

</details>

<details>
<summary><strong>13. [A] 트리 자료구조 알고리즘 (B트리/이진트리 순회/AVL트리)</strong></summary>

- **1. 정의 3어절**: `목적: 균형·접근성능` · `수단: 노드를 정해진 순서` · `유형: 알고리즘`
- **2. 구성도 (네모 3개)**: `[탐색·정렬 요구]  →  [B-Tree·이진순회·AVL]  →  [균형·접근성능]`
- **3. 키워드 (3개)**: `균형(Balance)` · `분할/병합` · `회전(Rotation)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/tree-algorithms-btree-avl" >}})

</details>

<details>
<summary><strong>14. [A] 프로세스 생명주기와 문맥교환(Context Switch)</strong></summary>

- **1. 정의 3어절**: `목적: CPU가 현재 문맥 저장` · `수단: 상태 전이를 PCB` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[프로세스 문맥교환]  ↔  [스레드 문맥교환]  →  [비교축: 주소공간전환·오버헤드·소요시간]`
- **3. 키워드 (3개)**: `PCB` · `fork/exec/wait/exit` · `좀비/고아 프로세스`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/process-lifecycle-context-switch" >}})

</details>

## B급 — 주 2~3회 확장 (18개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>15. [B] ASIC (주문형 반도체)</strong></summary>

- **1. 정의 3어절**: `목적: 성능/전력효율` · `수단: NRE 비용·RTL/합성/P&R` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[요구사항정의]  →  [검증]  →  [성능/전력효율]`
- **3. 키워드 (3개)**: `NRE 비용` · `RTL/합성/P&R` · `파운드리`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/asic" >}})

</details>

<details>
<summary><strong>16. [B] CPU 내부 레지스터 및 상태 플래그</strong></summary>

- **1. 정의 3어절**: `목적: 결과와 CPU 상태 기록` · `수단: PC/IR/MAR/MBR·GPR` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[PC]  →  [ALU]  →  [조건 분기 명령 판단]`
- **3. 키워드 (3개)**: `PC/IR/MAR/MBR/AC` · `GPR` · `SP/FP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/cpu-registers-status-flags" >}})

</details>

<details>
<summary><strong>17. [B] DMA 및 인터럽트</strong></summary>

- **1. 정의 3어절**: `목적: 메인 메모리` · `수단: 실행 제어권을 ISR` · `유형: 메커니즘`
- **2. 구성도 (네모 3개)**: `[CPU]  →  [시스템 버스]  →  [메인 메모리]`
- **3. 키워드 (3개)**: `사이클 스틸링` · `버스트 모드` · `Polling·Daisy-Chain·Vector`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/dma-interrupt" >}})

</details>

<details>
<summary><strong>18. [B] IPC(프로세스 간 통신) 및 시스템 콜</strong></summary>

- **1. 정의 3어절**: `목적: 프로그램이 커널 서비스를 요청하기` · `수단: 위해 커널 모드` · `유형: 프로세스`
- **2. 구성도 (네모 3개)**: `[사용자 프로세스]  →  [IPC·System Call·Kernel]  →  [통신·자원서비스]`
- **3. 키워드 (3개)**: `공유메모리/메시지패싱/파이프/소켓/시그널` · `뮤텍스/세마포어/모니터` · `소프트웨어 인터럽트`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/ipc-system-call" >}})

</details>

<details>
<summary><strong>19. [B] MMU 및 가상메모리</strong></summary>

- **1. 정의 3어절**: `목적: 메모리의 용량 한계를 극복하기` · `수단: 가상·물리 주소를 하드웨어` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[CPU]  →  [Page Table]  →  [스왑디스크]`
- **3. 키워드 (3개)**: `Paging/Segmentation` · `내부/외부 단편화` · `TLB 캐시`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/mmu-virtual-memory" >}})

</details>

<details>
<summary><strong>20. [B] OS 동기화 기법</strong></summary>

- **1. 정의 3어절**: `목적: 환경에서 데이터 정합성을 지키기` · `수단: 임계 영역·상·진·한` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[공유자원·임계영역]  →  [Mutex·Semaphore·Monitor]  →  [경쟁·교착 방지]`
- **3. 키워드 (3개)**: `임계 영역` · `상·진·한` · `Mutex`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/os-synchronization" >}})

</details>

<details>
<summary><strong>21. [B] PNM(Processing Near Memory)과 PIM(Processing In Memory)</strong></summary>

- **1. 정의 3어절**: `목적: 폰노이만 병목을 해소하기` · `수단: PNM·PIM` · `유형: 아키텍처`
- **2. 구성도 (네모 3개)**: `[PNM]  ↔  [PIM]  →  [비교축: 연산위치]`
- **3. 키워드 (3개)**: `PNM` · `PIM` · `폰 노이만 병목(Memory Wall)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/pnm-pim-memory-centric" >}})

</details>

<details>
<summary><strong>22. [B] 교착상태 및 은행가 알고리즘</strong></summary>

- **1. 정의 3어절**: `목적: 교착 예방·회피` · `수단: 상·점·비·환·예·회·발·복` · `유형: 알고리즘`
- **2. 구성도 (네모 3개)**: `[상호배제·점유대기·비선점·환형대기]  →  [은행가 안전성 검사]  →  [교착 예방·회피]`
- **3. 키워드 (3개)**: `상·점·비·환` · `예·회·발·복` · `자원 할당 그래프`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/deadlock-banker" >}})

</details>

<details>
<summary><strong>23. [B] 스토리지 가상화</strong></summary>

- **1. 정의 3어절**: `목적: 논리적 스토리지 풀` · `수단: 물리적` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[이기종 물리 스토리지]  →  [가상화 계층]  →  [논리적 스토리지 풀]`
- **3. 키워드 (3개)**: `블록/파일/오브젝트/클라우드 가상화` · `SAN/NAS` · `LUN`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/storage-virtualization" >}})

</details>

<details>
<summary><strong>24. [B] 알고리즘 복잡도와 O-Notation</strong></summary>

- **1. 정의 3어절**: `목적: 분석 기법이다` · `수단: O/Ω/Θ·시간복잡도/공간복잡도` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[퀵 정렬]  ↔  [병합 정렬]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `O/Ω/Θ` · `시간복잡도/공간복잡도` · `정렬 알고리즘 복잡도`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/algorithm-complexity-big-o" >}})

</details>

<details>
<summary><strong>25. [B] 알고리즘 설계기법(분할정복/DP/탐욕법/백트래킹)과 그래프 순회</strong></summary>

- **1. 정의 3어절**: `목적: 정점이나 목표 정점 방문` · `수단: 부분문제 중복·메모이제이션` · `유형: 알고리즘`
- **2. 구성도 (네모 3개)**: `[문제 구조]  →  [분할정복·DP·탐욕·백트래킹]  →  [DFS·BFS·해 선택]`
- **3. 키워드 (3개)**: `부분문제 중복` · `메모이제이션` · `최적 부분구조`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/algorithm-design-paradigms" >}})

</details>

<details>
<summary><strong>26. [B] 엣지 컴퓨팅과 클라우드 컴퓨팅 비교</strong></summary>

- **1. 정의 3어절**: `목적: 디바이스 근처에서 연산 수행` · `수단: Cloud-Edge·MEC` · `유형: 패러다임`
- **2. 구성도 (네모 3개)**: `[클라우드 컴퓨팅]  ↔  [엣지 컴퓨팅]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `Cloud-Edge Continuum` · `MEC` · `레이턴시`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/edge-computing" >}})

</details>

<details>
<summary><strong>27. [B] 인터미턴트 컴퓨팅</strong></summary>

- **1. 정의 3어절**: `목적: 체크포인트에서 복원·재개` · `수단: 에너지 하베스팅·비휘발성 메모리` · `유형: 패러다임`
- **2. 구성도 (네모 3개)**: `[에너지 하베스팅]  →  [간헐적 실행 시작]  →  [체크포인트에서 복원·재개]`
- **3. 키워드 (3개)**: `에너지 하베스팅` · `비휘발성 메모리(FRAM/MRAM)` · `체크포인팅`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/intermittent-computing" >}})

</details>

<details>
<summary><strong>28. [B] 정렬 알고리즘 (선택정렬/삽입정렬/퀵정렬)</strong></summary>

- **1. 정의 3어절**: `목적: 시간·공간 복잡도 비교` · `수단: 비교 기반 정렬·분할정복` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[정렬 대상·규모]  →  [선택·삽입·퀵 정렬]  →  [시간·공간 복잡도 비교]`
- **3. 키워드 (3개)**: `비교 기반 정렬` · `분할정복` · `피벗(Pivot)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/sorting-algorithms" >}})

</details>

<details>
<summary><strong>29. [B] 최단경로 알고리즘과 최소신장트리(MST)</strong></summary>

- **1. 정의 3어절**: `목적: 최단경로·MST` · `수단: 최단경` · `유형: 알고리즘`
- **2. 구성도 (네모 3개)**: `[가중 그래프]  →  [Dijkstra·Bellman-Ford / Kruskal·Prim]  →  [최단경로·MST]`
- **3. 키워드 (3개)**: `단일출발/전체쌍` · `Greedy/DP` · `우선순위 큐`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/shortest-path-mst" >}})

</details>

<details>
<summary><strong>30. [B] 컨테이너 가상화 및 쿠버네티스</strong></summary>

- **1. 정의 3어절**: `목적: 컨테이너의 배포·스케일링 자동화` · `수단: Namespace·하이퍼바이저 가상화 비교` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[컨테이너 이미지]  →  [K8s Control Plane·Worker]  →  [배포·확장·복구]`
- **3. 키워드 (3개)**: `Namespace/cgroups` · `하이퍼바이저 가상화 비교` · `Control Plane(에·이·컨·스)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/k8s-virtualization" >}})

</details>

<details>
<summary><strong>31. [B] 파이프라인 및 해저드</strong></summary>

- **1. 정의 3어절**: `목적: 실행이 지연되는 해저드 통제` · `수단: 명령어 간 의존성` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[명령어 파이프라인]  →  [구조·데이터·제어 Hazard]  →  [Forwarding·Stall·예측]`
- **3. 키워드 (3개)**: `5단계 파이프라인` · `구조적/데이터/제어 해저드` · `포워딩 (Forwarding)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/pipeline-hazard" >}})

</details>

<details>
<summary><strong>32. [B] 프로그램 메모리 영역 및 동적 메모리 관리</strong></summary>

- **1. 정의 3어절**: `목적: 누수·단편화 관리` · `수단: Code/Data/Heap·스택 프레임` · `유형: 관리체계`
- **2. 구성도 (네모 3개)**: `[Code·Data·Heap·Stack]  →  [malloc/new·GC]  →  [누수·단편화 관리]`
- **3. 키워드 (3개)**: `Code/Data/Heap/Stack` · `스택 프레임` · `malloc/free`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/memory-areas-dynamic-allocation" >}})

</details>

## C급 — 시험 직전 확인 (17개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>33. [C] DRAM과 SRAM 비교</strong></summary>

- **1. 정의 3어절**: `목적: 커패시터 전하 저장` · `수단: DRAM과 플립플롭 래치` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[DRAM]  ↔  [SRAM]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `1T1C/6T 셀 구조` · `리프레시(Refresh)` · `접근시간`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/dram-sram-comparison" >}})

</details>

<details>
<summary><strong>34. [C] RISC-V 오픈소스 명령어 집합 구조</strong></summary>

- **1. 정의 3어절**: `목적: 개방형 CPU 생태계` · `수단: 오픈소스 ISA·모듈식 확장` · `유형: 구조`
- **2. 구성도 (네모 3개)**: `[Base ISA]  →  [모듈형 Extension]  →  [개방형 CPU 생태계]`
- **3. 키워드 (3개)**: `오픈소스 ISA` · `모듈식 확장(I/M/A/F/D)` · `RV32/RV64/RV128`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/risc-v-isa" >}})

</details>

<details>
<summary><strong>35. [C] TCAM (Ternary Content Addressable Memory)</strong></summary>

- **1. 정의 3어절**: `목적: 최장일치·고속 라우팅` · `수단: 저장된 데이터 내용` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[검색 Key]  →  [TCAM 0·1·X 병렬매칭]  →  [최장일치·고속 라우팅]`
- **3. 키워드 (3개)**: `TCAM` · `CAM(연상메모리)` · `Don't Care(X)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/tcam-content-addressable-memory" >}})

</details>

<details>
<summary><strong>36. [C] 블록·파일·오브젝트 스토리지 비교</strong></summary>

- **1. 정의 3어절**: `목적: 데이터 저장 단위와 접근 방식이 근본적으로` · `수단: iSCSI/FC·NFS/SMB` · `유형: 아키텍처`
- **2. 구성도 (네모 3개)**: `[Block: 볼륨]  ↔  [File: 계층경로]  ↔  [Object: 메타데이터]`
- **3. 키워드 (3개)**: `iSCSI/FC` · `NFS/SMB` · `S3 REST API`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/storage-types-block-file-object" >}})

</details>

<details>
<summary><strong>37. [C] 블록체인 네트워크 유형 (퍼블릭/프라이빗/컨소시엄)</strong></summary>

- **1. 정의 3어절**: `목적: 중앙화 ↑, 성능 ↑, 투명성 ↓` · `수단: 공동 운영하는 컨소시엄` · `유형: 아키텍처`
- **2. 구성도 (네모 3개)**: `[탈중앙화 ↑, 성능 ↓, 익명성 ↑]  →  [중간]  →  [중앙화 ↑, 성능 ↑, 투명성 ↓]`
- **3. 키워드 (3개)**: `탈중앙화 수준` · `PoW/PoS/PBFT/PoA` · `트랜잭션 속도(TPS)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/blockchain-network-types" >}})

</details>

<details>
<summary><strong>38. [C] 세그멘테이션 오류와 메모리 보호 메커니즘</strong></summary>

- **1. 정의 3어절**: `목적: MMU가 이 감지` · `수단: SIGSEGV·NULL 포인터` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[일반 논리 오류]  ↔  [세그멘테이션 오류]  →  [비교축: 감지주체·결과]`
- **3. 키워드 (3개)**: `SIGSEGV` · `NULL 포인터` · `댕글링 포인터`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/segmentation-fault-memory-protection" >}})

</details>

<details>
<summary><strong>39. [C] 시스템 버스와 버스 중재</strong></summary>

- **1. 정의 3어절**: `목적: 충돌 방지` · `수단: 주소/데이터/제어 버스·집중식/분산식 중재` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[데이지 체인]  ↔  [독립 요청]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `주소/데이터/제어 버스` · `집중식/분산식 중재` · `데이지 체인`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/system-bus-arbitration" >}})

</details>

<details>
<summary><strong>40. [C] 영상압축기법 (무손실·손실·혼합)</strong></summary>

- **1. 정의 3어절**: `목적: B프레임` · `수단: RLE/허프만/LZW·DCT/웨이블릿 변환` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[원본 영상]  →  [P프레임]  →  [B프레임]`
- **3. 키워드 (3개)**: `RLE/허프만/LZW` · `DCT/웨이블릿 변환` · `모션 보상`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/video-compression" >}})

</details>

<details>
<summary><strong>41. [C] 저장장치 다중화 및 신뢰성 RAID</strong></summary>

- **1. 정의 3어절**: `목적: 성능·가용성·용량` · `수단: Striping·RAID 0/1/5/6` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[Disk·데이터]  →  [Striping·Mirroring·Parity]  →  [성능·가용성·용량]`
- **3. 키워드 (3개)**: `Striping / Mirroring / Parity` · `RAID 0/1/5/6` · `RAID 10`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/raid-storage" >}})

</details>

<details>
<summary><strong>42. [C] 정보시스템 하드웨어 규모산정 방법</strong></summary>

- **1. 정의 3어절**: `목적: 하드웨어 적정 규모 산정` · `수단: TPC-C·유사 시스템 보정 계수` · `유형: 표준`
- **2. 구성도 (네모 3개)**: `[업무량·사용자·TPS]  →  [CPU·메모리·디스크 산정]  →  [보정·최종 사양]`
- **3. 키워드 (3개)**: `TPC-C/SPEC CPU 벤치마크` · `유사 시스템 보정 계수` · `피크 부하`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/hw-sizing-guideline" >}})

</details>

<details>
<summary><strong>43. [C] 좀비 프로세스와 고아 프로세스</strong></summary>

- **1. 정의 3어절**: `목적: 좀비 프로세스와` · `수단: 종료됐는데 부모가 wait` · `유형: 프로세스`
- **2. 구성도 (네모 3개)**: `[좀비 프로세스]  ↔  [고아 프로세스]  →  [비교축: 자식상태·부모상태·문제점]`
- **3. 키워드 (3개)**: `wait()/waitpid()` · `SIGCHLD` · `PID 고갈`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/zombie-orphan-process" >}})

</details>

<details>
<summary><strong>44. [C] 중앙은행 디지털 화폐 (CBDC)</strong></summary>

- **1. 정의 3어절**: `목적: 혼합형` · `수단: 법정화폐·아키텍처 유형` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[직접형]  →  [간접형]  →  [혼합형]`
- **3. 키워드 (3개)**: `법정화폐` · `아키텍처 유형(직·간·혼)` · `분산원장(DLT)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/cbdc" >}})

</details>

<details>
<summary><strong>45. [C] 차세대 초고속 메모리 기술 HBM/CXL/PIM</strong></summary>

- **1. 정의 3어절**: `목적: 데이터 전송 병목을 해소하기` · `수단: TSV·Silicon` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[HBM: 대역폭]  ↔  [CXL: 메모리 공유]  ↔  [PIM: 연산 이동]`
- **3. 키워드 (3개)**: `TSV` · `Silicon Interposer` · `CXL 3대 프로토콜`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/hbm-cxl-pim" >}})

</details>

<details>
<summary><strong>46. [C] 칩렛(Chiplet) 아키텍처와 어드밴스드 패키징</strong></summary>

- **1. 정의 3어절**: `목적: 결합해 수율·비용 돌파` · `수단: 기능별 소형 칩` · `유형: 아키텍처`
- **2. 구성도 (네모 3개)**: `[모놀리식 SoC]  ↔  [칩렛]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `칩렛(Chiplet)` · `모놀리식(Monolithic)` · `2.5D 실리콘 인터포저`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/chiplet-advanced-packaging" >}})

</details>

<details>
<summary><strong>47. [C] 캐시메모리 및 일관성</strong></summary>

- **1. 정의 3어절**: `목적: 공유데이터 일관성` · `수단: 국한성·매핑` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[멀티코어 사설 Cache]  →  [Snooping·Directory·MESI]  →  [공유데이터 일관성]`
- **3. 키워드 (3개)**: `국한성(시·공)` · `매핑(직·완·세)` · `Write-Back/Through`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/cache-coherence" >}})

</details>

<details>
<summary><strong>48. [C] 컴퓨터 기본구조와 폰노이만·하버드 아키텍처</strong></summary>

- **1. 정의 3어절**: `목적: 폰노이만과` · `수단: 5대 장치를 버스` · `유형: 아키텍처`
- **2. 구성도 (네모 3개)**: `[폰노이만 아키텍처]  ↔  [하버드 아키텍처]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `5대 구성요소` · `Stored-program` · `Fetch-Decode-Execute`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/computer-architecture-von-neumann-harvard" >}})

</details>

<details>
<summary><strong>49. [C] 폴락의 법칙 (Pollack's Rule)</strong></summary>

- **1. 정의 3어절**: `목적: 핵심 공식` · `수단: 폴락의 법칙·성능∝√면적` · `유형: 법칙`
- **2. 구성도 (네모 3개)**: `[단일 코어 면적 2배]  →  [소형 코어 2개 병렬]  →  [핵심 공식]`
- **3. 키워드 (3개)**: `폴락의 법칙` · `성능∝√면적` · `멀티코어`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/04_ComputerSystems/pollacks-rule-multicore" >}})

</details>
