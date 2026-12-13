---
bookCollapseSection: true
title: "컴퓨터시스템"
---

| 번호 | 토픽명 | 정의 |
| :--- | :--- | :--- |
| 1 | [AI 데이터센터·슈퍼컴퓨팅 인프라 구축 기술]({{< relref "/docs/subnotes/04_ComputerSystems/ai-datacenter-infra" >}}) | GPU·NPU AI 가속기를 대규모 집적한 **AI 데이터센터**를 마이크로초급 저지연 **인터커넥트**와 사이트 간 고대역폭 **DCI**로 구성하며, 「AIDC 특별법」이 국가전략시설 지정을 뒷받침한다. |
| 2 | [알고리즘 복잡도와 O-Notation]({{< relref "/docs/subnotes/04_ComputerSystems/algorithm-complexity-big-o" >}}) | 입력 크기 n에 따른 연산 횟수(시간복잡도)와 메모리 사용량(공간복잡도)을 수학적으로 표현하고, 최악 성능의 상한을 **O-Notation(Big-O)**으로 표기하는 분석 기법이다. |
| 3 | [알고리즘 설계기법(분할정복/DP/탐욕법/백트래킹)과 그래프 순회]({{< relref "/docs/subnotes/04_ComputerSystems/algorithm-design-paradigms" >}}) | 문제를 부분 문제로 나누어 푸는 **분할정복·DP·탐욕법·백트래킹** 설계 전략과, 그래프의 모든 정점이나 목표 정점을 방문하는 **그래프 순회(DFS·BFS)**를 아우르는 개념이다. |
| 4 | [ASIC (주문형 반도체)]({{< relref "/docs/subnotes/04_ComputerSystems/asic" >}}) | 특정 용도와 연산에 최적화해 처음부터 전용으로 설계·제작하는 반도체이다. 범용 CPU·GPU보다 성능과 전력 효율이 뛰어나지만 설계 후 기능 변경은 불가능하다. |
| 5 | [블록체인 네트워크 유형 (퍼블릭/프라이빗/컨소시엄)]({{< relref "/docs/subnotes/04_ComputerSystems/blockchain-network-types" >}}) | 참여 범위와 권한 제어 방식에 따라 누구나 참여하는 **퍼블릭**, 허가된 주체만 참여하는 **프라이빗**, 다수 기관이 공동 운영하는 **컨소시엄**으로 구분하는 블록체인 아키텍처이다. |
| 6 | [캐시메모리 및 일관성]({{< relref "/docs/subnotes/04_ComputerSystems/cache-coherence" >}}) | CPU와 메모리 간 속도 차이를 줄이는 고속 임시 저장소가 **캐시**이며, 멀티코어 환경에서 각 코어의 로컬 캐시 사본을 동일하게 유지하는 기술이 **캐시 일관성 제어(MESI)**이다. |
| 7 | [중앙은행 디지털 화폐 (CBDC)]({{< relref "/docs/subnotes/04_ComputerSystems/cbdc" >}}) | 중앙은행이 직접 발행하는 법정화폐(Fiat Currency)의 디지털 형태이다. 민간 암호화폐와 달리 국가가 가치와 신용을 보증하는 독점적 화폐권력의 디지털 버전이다. |
| 8 | [컴퓨터 기본구조와 폰노이만·하버드 아키텍처]({{< relref "/docs/subnotes/04_ComputerSystems/computer-architecture-von-neumann-harvard" >}}) | 5대 장치를 버스로 연결해 명령어·데이터를 메모리에 함께 저장·실행하는 **폰노이만(Stored-program)**과, 메모리·버스를 물리 분리해 동시 접근하는 **하버드 아키텍처**이다. |
| 9 | [CPU 주소지정방식(Addressing Mode)]({{< relref "/docs/subnotes/04_ComputerSystems/cpu-addressing-mode" >}}) | 명령어 내 피연산자(Operand) 필드를 해석해 실제 데이터가 저장된 유효주소(EA)를 결정하는 규칙 집합이다. 선택 방식에 따라 메모리 접근 횟수와 표현 가능한 주소 범위가 달라진다. |
| 10 | [CPU 내부 레지스터 및 상태 플래그]({{< relref "/docs/subnotes/04_ComputerSystems/cpu-registers-status-flags" >}}) | Fetch-Decode-Execute 과정에서 쓰는 초고속 내부 저장소가 **레지스터**이며, ALU 연산 결과와 CPU 상태를 기록해 조건 분기의 근거가 되는 것이 **상태레지스터(SR·PSW) 조건플래그**이다. |
| 11 | [교착상태 및 은행가 알고리즘]({{< relref "/docs/subnotes/04_ComputerSystems/deadlock-banker" >}}) | 프로세스들이 자원을 무한 대기하는 **교착상태(발생 조건: 상·점·비·환)**를 다루며, 시스템이 안전 상태(Safe State)를 유지하도록 자원 할당을 동적 검증하는 기법이 **은행가 알고리즘**이다. |
| 12 | [DMA 및 인터럽트]({{< relref "/docs/subnotes/04_ComputerSystems/dma-interrupt" >}}) | CPU 개입 없이 I/O 장치와 메모리가 데이터를 직접 전송하는 **DMA 기술**과, 예외나 이벤트 발생 시 실행 제어권을 ISR로 전환하는 **인터럽트** 하드웨어 메커니즘이다. |
| 13 | [재해복구 전략과 고가용성 목표지표 (DR Strategy, RTO/RPO, Five Nines)]({{< relref "/docs/subnotes/04_ComputerSystems/dr-strategy-availability" >}}) | 복구 시간(**RTO**)·손실(**RPO**) 기준으로 Pilot Light·Warm Standby·Active-Active를 선택하는 **DR 전략**과, 연 5.26분 이내(99.999%) **Five Nines** 고가용성 목표이다. |
| 14 | [DRAM과 SRAM 비교]({{< relref "/docs/subnotes/04_ComputerSystems/dram-sram-comparison" >}}) | 임의 주소에 동일 속도로 읽고 쓰는 휘발성 RAM으로, 커패시터 전하를 저장해 주기적 리프레시가 필요한 **DRAM(1T1C)**과 플립플롭 래치로 리프레시가 불필요한 **SRAM(6T)**으로 나뉜다. |
| 15 | [이중 모드(Dual Mode)와 보호 링(Protection Ring)]({{< relref "/docs/subnotes/04_ComputerSystems/dual-mode-privilege-ring" >}}) | CPU가 PSW 1비트 Mode Bit로 사용자 모드와 커널 모드를 구분해 특권 명령어 직접 실행을 차단하는 보호 메커니즘이다. 사용자 모드에서 특권 명령을 실행하면 트랩(Trap)이 발생한다. |
| 16 | [엣지 컴퓨팅과 클라우드 컴퓨팅 비교]({{< relref "/docs/subnotes/04_ComputerSystems/edge-computing" >}}) | 데이터가 생성되는 말단 디바이스(엣지) 근처에서 연산을 수행해 지연 시간과 대역폭 소비를 줄이는 분산 컴퓨팅 패러다임이다. 중앙 클라우드 대비 실시간성과 프라이버시 대응에 유리하다. |
| 17 | [유전 알고리즘]({{< relref "/docs/subnotes/04_ComputerSystems/genetic-algorithm" >}}) | 다윈 진화론의 자연선택·유전·돌연변이를 모방한 메타휴리스틱 최적화 알고리즘이다. 미분(그래디언트) 정보 없이도 넓은 탐색 공간에서 전역 최적해(Global Optimum)를 근사 탐색한다. |
| 18 | [고가용성·재해복구 아키텍처 (FTS/HA/멀티리전)]({{< relref "/docs/subnotes/04_ComputerSystems/ha-dr-multiregion" >}}) | 장애 시에도 무중단 운영하는 **FTS**, 빠른 Failover로 가동률을 유지하는 **HA**, 2개 이상 지역에 동시 배치해 RTO·RPO 0에 근접시키는 **다중지역 Active-Active** 아키텍처이다. |
| 19 | [차세대 초고속 메모리 기술 HBM/CXL/PIM]({{< relref "/docs/subnotes/04_ComputerSystems/hbm-cxl-pim" >}}) | CPU·GPU와 메모리 간 데이터 전송 병목(Memory Wall)을 해소하기 위해 고안된 수직 적층형 **HBM**, 초고속 인터커넥트 **CXL**, 메모리 칩 내부 연산 기술 **PIM**을 아우르는 기술이다. |
| 20 | [정보시스템 하드웨어 규모산정 방법]({{< relref "/docs/subnotes/04_ComputerSystems/hw-sizing-guideline" >}}) | 공공기관 정보시스템 구축 시 CPU·메모리·스토리지 등 하드웨어 적정 규모를 산정하는 TTA 단체표준이다. **기준 성능법·유사 시스템 기준법·용량 계획법** 3가지로 규모를 도출한다. |
| 21 | [인터미턴트 컴퓨팅]({{< relref "/docs/subnotes/04_ComputerSystems/intermittent-computing" >}}) | 태양광·RF·진동 등 주변 에너지를 수확(Energy Harvesting)해 간헐적으로 동작하는 컴퓨팅 패러다임이다. 배터리 없는 극한 환경 IoT에 쓰이며 전원 중단 후 연산 일관성 유지가 핵심이다. |
| 22 | [IPC(프로세스 간 통신) 및 시스템 콜]({{< relref "/docs/subnotes/04_ComputerSystems/ipc-system-call" >}}) | 독립된 메모리 공간을 가진 프로세스들이 데이터를 교환·동기화하는 OS 메커니즘이 **IPC**이며, 사용자 프로그램이 커널 서비스를 요청하기 위해 커널 모드로 전환하는 유일한 경로가 **시스템 콜**이다. |
| 23 | [컨테이너 가상화 및 쿠버네티스]({{< relref "/docs/subnotes/04_ComputerSystems/k8s-virtualization" >}}) | 호스트 OS 커널을 공유하며 프로세스 수준 격리(네·컨)를 구현하는 기술이 **컨테이너 가상화**이며, 컨테이너의 배포·스케일링·모니터링을 자동화하는 오픈소스 플랫폼이 **쿠버네티스**이다. |
| 24 | [프로그램 메모리 영역 및 동적 메모리 관리]({{< relref "/docs/subnotes/04_ComputerSystems/memory-areas-dynamic-allocation" >}}) | OS가 프로세스 메모리를 코드·데이터·힙·스택으로 나누는 **메모리 레이아웃**과, 런타임 힙 할당·해제인 **동적 메모리 할당** 및 해제 누락 시 생기는 **메모리 누수(Memory Leak)**이다. |
| 25 | [메모리 계층구조와 메모리 벽 (Memory Hierarchy & Memory Wall)]({{< relref "/docs/subnotes/04_ComputerSystems/memory-hierarchy-wall" >}}) | 저장장치를 레지스터부터 보조기억장치까지 계층 배치해 평균 접근 시간을 줄이는 **메모리 계층구조**와, 연산·메모리 속도 격차인 **메모리 벽**을 CXL 3.0 풀링·공유로 완화하는 개념이다. |
| 26 | [메모리 인터리빙(Memory Interleaving)]({{< relref "/docs/subnotes/04_ComputerSystems/memory-interleaving" >}}) | 주기억장치를 k개의 독립 뱅크(Bank)로 나누고 연속 주소를 분산 배치해 동시 접근하는 대역폭 향상 기법이다. 단일 뱅크 접근 시간(t)이 같아도 k-way 구성 시 이론상 k배 대역폭을 얻는다. |
| 27 | [MMU 및 가상메모리]({{< relref "/docs/subnotes/04_ComputerSystems/mmu-virtual-memory" >}}) | 물리 메모리의 용량 한계를 극복하기 위해 보조기억장치를 확장 활용하는 **가상 메모리 기술**과, 가상·물리 주소를 하드웨어로 고속 변환하고 불법 접근을 막는 **MMU 장치**이다. |
| 28 | [비휘발성 메모리·저장장치 기술 (ROM/FRAM/SSD)]({{< relref "/docs/subnotes/04_ComputerSystems/nonvolatile-memory-rom-fram-ssd" >}}) | 전원이 꺼져도 데이터를 유지하는 비휘발성 저장 기술로, 펌웨어용 **ROM 계열**, 강유전체 분극을 이용한 고속·고내구 **FRAM**, NAND 플래시 기반 대용량 **SSD**로 구분한다. |
| 29 | [운영체제 스케줄링 (CPU·디스크)]({{< relref "/docs/subnotes/04_ComputerSystems/os-scheduling" >}}) | 한정된 CPU·디스크 자원을 프로세스와 I/O 요청에 배분하는 정책이다. CPU 실행 순서, 디스크 탐색·회전 지연 최소화, 실시간 마감 시간(Deadline) 준수(RM·EDF)를 목표로 한다. |
| 30 | [OS 동기화 기법]({{< relref "/docs/subnotes/04_ComputerSystems/os-synchronization" >}}) | 다중 스레드 환경에서 데이터 정합성을 지키기 위해 공유 자원 동시 접근을 제어하는 **동기화 기술**이다. **임계영역 조건(상·진·한)**과 락으로 인한 **우선순위 역전 극복 기법**을 포함한다. |
| 31 | [병렬 컴퓨팅 및 GPU·NPU AI 가속기]({{< relref "/docs/subnotes/04_ComputerSystems/parallel-computing-npu" >}}) | 다수 코어가 문제를 동시 분할 처리하는 **병렬 컴퓨팅**과, 대규모 병렬 연산용 **GPU(GPGPU)** 및 딥러닝 행렬곱·컨볼루션에 특화되어 전력 효율(TOPS/W)이 높은 **NPU**를 아우르는 개념이다. |
| 32 | [파이프라인 및 해저드]({{< relref "/docs/subnotes/04_ComputerSystems/pipeline-hazard" >}}) | CPU 명령어 처리 과정을 여러 단계(IF-ID-EX-MEM-WB)로 분할해 중첩 실행하는 **파이프라이닝**과, 명령어 간 의존성으로 실행이 지연되는 **해저드(구·데·제)**를 통제하는 기술이다. |
| 33 | [프로세스 생명주기와 문맥교환(Context Switch)]({{< relref "/docs/subnotes/04_ComputerSystems/process-lifecycle-context-switch" >}}) | 실행 중인 프로그램인 **프로세스**의 New·Ready·Running·Waiting·Terminated 상태 전이를 **PCB**로 관리하며, CPU가 현재 문맥을 저장하고 다른 프로세스를 복원하는 **문맥교환** 체계이다. |
| 34 | [저장장치 다중화 및 신뢰성 RAID]({{< relref "/docs/subnotes/04_ComputerSystems/raid-storage" >}}) | 복수의 독립된 물리 디스크를 논리적으로 통합하는 저장장치 다중화 기술이다. 데이터 분산(Striping)과 오류 정정(Parity)을 결합해 디스크 I/O 속도와 가용성·신뢰도를 높인다. |
| 35 | [RISC-V 오픈소스 명령어 집합 구조]({{< relref "/docs/subnotes/04_ComputerSystems/risc-v-isa" >}}) | UC Berkeley가 2010년 공개한 **오픈소스 명령어 집합 구조(ISA)**이다. 특허·라이선스 비용 없이 누구나 칩을 설계·제조할 수 있어 x86·ARM의 대안으로 부상하는 모듈식 RISC 아키텍처이다. |
| 36 | [세그멘테이션 오류와 메모리 보호 메커니즘]({{< relref "/docs/subnotes/04_ComputerSystems/segmentation-fault-memory-protection" >}}) | 권한이 없거나 잘못된 메모리 영역에 접근할 때 OS가 프로세스를 강제 종료하는 메모리 보호 오류이다. MMU가 주소 변환 시 권한을 검사해 감지하며, 유닉스·리눅스에서 SIGSEGV로 처리한다. |
| 37 | [서버·네트워크 이중화 실무 (L4/SW/공공망 사례)]({{< relref "/docs/subnotes/04_ComputerSystems/server-network-redundancy" >}}) | 단일 서버 장애를 막기 위해 L4 스위치나 소프트웨어 기반으로 구성하는 **서버 이중화**와, 배터리 화재 등 공공망 장애에 대비한 **인프라 관리·백업 복구·이중화 3대 대응 체계**이다. |
| 38 | [서버리스 컴퓨팅 (Serverless / FaaS)]({{< relref "/docs/subnotes/04_ComputerSystems/serverless-faas" >}}) | 개발자가 서버 인프라를 직접 관리하지 않고 함수(Function) 단위로 코드를 실행하는 클라우드 모델이다. 제공자가 프로비저닝·스케일링을 자동 관리하며 실행한 자원만큼 과금(Pay-per-use)한다. |
| 39 | [최단경로 알고리즘과 최소신장트리(MST)]({{< relref "/docs/subnotes/04_ComputerSystems/shortest-path-mst" >}}) | 두 정점 간 간선 가중치 합이 최소인 경로를 찾는 **최단경로 알고리즘**(Dijkstra·Bellman-Ford·Floyd-Warshall·A*)과, 모든 정점을 최소 비용으로 연결하는 **MST**(Kruskal·Prim)이다. |
| 40 | [정렬 알고리즘 (선택정렬/삽입정렬/퀵정렬)]({{< relref "/docs/subnotes/04_ComputerSystems/sorting-algorithms" >}}) | 미정렬 데이터를 특정 기준에 따라 순서대로 재배치하는 비교 기반 정렬 기법이다. 최솟값을 교환하는 선택정렬, 정렬 구간에 끼워 넣는 삽입정렬, 피벗 분할을 반복하는 퀵정렬이 대표적이다. |
| 41 | [블록·파일·오브젝트 스토리지 비교]({{< relref "/docs/subnotes/04_ComputerSystems/storage-types-block-file-object" >}}) | 데이터 저장 단위와 접근 방식이 근본적으로 다른 블록·파일·오브젝트 3대 스토리지 아키텍처이다. AI 인프라에서는 워크로드 특성에 맞는 조합 선택이 전체 성능과 비용을 좌우한다. |
| 42 | [스토리지 가상화]({{< relref "/docs/subnotes/04_ComputerSystems/storage-virtualization" >}}) | 물리적으로 분산된 이기종 스토리지를 하나의 논리적 풀(Pool)로 통합해 관리하는 기술이다. 스토리지 관리 복잡성을 줄이고 자원 활용률을 높이며 무중단 마이그레이션을 지원한다. |
| 43 | [시스템 버스와 버스 중재]({{< relref "/docs/subnotes/04_ComputerSystems/system-bus-arbitration" >}}) | CPU·메모리·I/O 장치 간 주소·데이터·제어 신호를 전달하는 공유 통신 경로가 **시스템 버스**이며, 여러 장치가 동시에 버스를 점유하려 할 때 충돌을 방지하는 절차가 **버스 중재**이다. |
| 44 | [트리 자료구조 알고리즘 (B트리/이진트리 순회/AVL트리)]({{< relref "/docs/subnotes/04_ComputerSystems/tree-algorithms-btree-avl" >}}) | 모든 리프 깊이를 같게 유지하는 다진 탐색 트리 **B트리**, 노드를 정해진 순서로 방문하는 **이진트리 순회**(전위·중위·후위), 균형인수(BF)를 -1~1로 유지하는 **AVL 트리**의 총칭이다. |
| 45 | [영상압축기법 (무손실·손실·혼합)]({{< relref "/docs/subnotes/04_ComputerSystems/video-compression" >}}) | 멀티미디어의 저장·전송 효율을 높이기 위해 데이터 크기를 줄이는 기법이다. 원본 완전 복원이 가능한 **무손실 압축**, 지각 특성을 활용한 **손실 압축**, 둘을 결합한 **혼합 압축(H.264·HEVC)**으로 나뉜다. |
| 46 | [좀비 프로세스와 고아 프로세스]({{< relref "/docs/subnotes/04_ComputerSystems/zombie-orphan-process" >}}) | 자식이 종료됐는데 부모가 wait()로 상태를 회수하지 않아 프로세스 테이블에 남은 **좀비 프로세스**와, 부모가 먼저 종료되어 init(PID 1)이 자동 입양하는 **고아 프로세스**를 아우르는 개념이다. |
| 47 | [칩렛(Chiplet) 아키텍처와 어드밴스드 패키징]({{< relref "/docs/subnotes/04_ComputerSystems/chiplet-advanced-packaging" >}}) | 단일 대형 반도체(모놀리식 다이)를 기능별 소형 칩(칩렛)으로 분할 제조한 뒤, 어드밴스드 패키징과 고속 인터커넥트로 결합해 수율·비용·성능 한계를 돌파하는 반도체 아키텍처이다. |
| 48 | [PNM(Processing Near Memory)과 PIM(Processing In Memory)]({{< relref "/docs/subnotes/04_ComputerSystems/pnm-pim-memory-centric" >}}) | CPU와 메모리 간 데이터 이동으로 생기는 폰노이만 병목(Memory Wall)을 해소하기 위해, 연산 유닛을 메모리 근처(PNM)나 메모리 다이 내부(PIM)에 배치하는 차세대 컴퓨팅 아키텍처이다. |
| 49 | [TCAM (Ternary Content Addressable Memory)]({{< relref "/docs/subnotes/04_ComputerSystems/tcam-content-addressable-memory" >}}) | 주소가 아닌 저장된 데이터 내용으로 전체 메모리를 단일 클럭 사이클에 병렬 탐색하는 특수 연상 메모리이다. 0·1 외에 Don't Care(X) 상태까지 지원해 와일드카드·접두사 매칭을 초고속 수행한다. |
| 50 | [폴락의 법칙 (Pollack's Rule)]({{< relref "/docs/subnotes/04_ComputerSystems/pollacks-rule-multicore" >}}) | 단일 프로세서 코어의 복잡도(면적·트랜지스터 수)를 2배로 늘려도 연산 성능은 제곱근(√2, 약 40%) 수준만 증가한다는 경험 법칙이다. 멀티코어와 이기종 CPU 전환의 이론적 근거가 된다. |
| 51 | [인터럽트 처리 방식 (Polling·Daisy-Chain·Vector)]({{< relref "/docs/subnotes/04_ComputerSystems/interrupt-handling-mechanisms" >}}) | CPU 실행 중 발생하는 I/O 완료·예외 등 내·외부 이벤트를 감지해 요청 장치를 식별하고, 해당 인터럽트 서비스 루틴(ISR)으로 실행을 분기하는 컴퓨터 시스템의 이벤트 제어 메커니즘이다. |
