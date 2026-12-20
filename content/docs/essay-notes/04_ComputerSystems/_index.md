---
bookCollapseSection: true
title: "컴퓨터시스템"
---

| 중요도 | 논술 주제 | 핵심 질문 |
| :---: | :--- | :--- |
| A | [AI 데이터센터 인프라 구축 전략]({{< relref "/docs/essay-notes/04_ComputerSystems/ai-datacenter-infrastructure" >}}) | 초거대 AI 학습·추론 폭증에 대응하는 AI 데이터센터의 인터커넥트 계층(NVLink/UALink vs InfiniBand/RoCEv2/UEC), 3D 병렬화·GDS, 전력·냉각(DLC vs 액침), 효율 지표(PUE·WUE·CUE) 및 AIDC 특별법 연계 구축 전략을 설계하라. |
| B | [CPU 파이프라인·캐시·성능]({{< relref "/docs/essay-notes/04_ComputerSystems/cpu-pipeline-cache-performance" >}}) | CPU 성능 방정식과 AMAT 공식을 근거로 파이프라인 해저드(RAW/WAR/WAW)·Superscalar/OoO 제어, 멀티코어 캐시 일관성(MESI/MOESI) 및 False Sharing 최적화 기법을 통합 설명하라. |
| A | [HBM·CXL·PIM 메모리 중심 아키텍처]({{< relref "/docs/essay-notes/04_ComputerSystems/hbm-cxl-pim-architecture" >}}) | LLM 추론·초거대 데이터의 '메모리 벽(Memory Wall)'을 돌파하는 HBM(3/3E/4), CXL 3.x 3대 프로토콜(`CXL.io`·`CXL.cache`·`CXL.mem`)·Type 1/2/3·메모리 풀링, 그리고 PIM vs PNM 메모리 중심 아키텍처를 통합 설계하라. |
| A | [가상화·컨테이너·Kubernetes 인프라]({{< relref "/docs/essay-notes/04_ComputerSystems/kubernetes-virtualization-infrastructure" >}}) | Type-1/2 하이퍼바이저·컨테이너·마이크로VM(gVisor·Kata·Firecracker) 격리 모델을 비교하고, Kubernetes Control Plane/Worker 아키텍처·워크로드(Deployment/StatefulSet/DaemonSet)·오토스케일링(HPA/VPA/CA)·CNI/CSI/NetworkPolicy 기반 고가용 인프라를 설계하라. |
| C | [OS 프로세스·스케줄링·동기화]({{< relref "/docs/essay-notes/04_ComputerSystems/os-process-scheduling-synchronization" >}}) | 프로세스 vs 스레드 및 문맥교환 비용, 현대 스케줄러(MLFQ·SRTF·CFS·EEVDF), 동기화 기법(Spinlock·Mutex·Semaphore)과 우선순위 역전·상속, 그리고 교착상태 4대 조건 및 대응(은행가 알고리즘 포함)을 통합 설명하라. |
| B | [병렬컴퓨팅·GPU/NPU 가속]({{< relref "/docs/essay-notes/04_ComputerSystems/parallel-computing-npu-acceleration" >}}) | Flynn 분류, **Amdahl vs Gustafson 법칙**과 Pollack의 법칙, Systolic Array·Warp Divergence·저정밀도 연산(FP8/BF16/INT8)을 근거로 CPU·GPU·TPU·NPU 이종 가속 컴퓨팅 아키텍처를 비교·설계하라. |
| B | [스토리지·RAID·가상화]({{< relref "/docs/essay-notes/04_ComputerSystems/storage-raid-virtualization" >}}) | 블록·파일·오브젝트 스토리지 및 DAS·NAS·SAN·NVMe-oF 접속 구조, RAID 0/1/5/6/10(Write Penalty·RAID 5 URE 리빌드 위험), Erasure Coding vs Replication, Thin Provisioning·중복제거·스냅샷(CoW/RoW)을 통합 설계하라. |
| B | [가상메모리·메모리 보호]({{< relref "/docs/essay-notes/04_ComputerSystems/virtual-memory-protection" >}}) | MMU·TLB 기반 **유효접근시간(EAT) 공식**, 다단계/역 페이지 테이블·Huge Page·CoW·Belady's Anomaly 등 가상메모리 핵심 기법과 HW/OS 메모리 보호(Stack Canary·ASLR·NX·SMEP/SMAP) 및 CPU 부채널(Spectre/Meltdown) 대응을 통합 설명하라. |
