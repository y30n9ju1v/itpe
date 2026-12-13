---
title: "AI 데이터센터·슈퍼컴퓨팅 인프라 구축 기술"
date: 2026-09-07T23:11:52+09:00
tags: ["컴퓨터시스템", "인프라아키텍처", "데이터센터", "DCI", "저지연", "AI인프라", "AI슈퍼컴퓨팅", "AIDC", "서브노트"]
draft: false
past_exam_refs: ["PEIM 134회·PEIM 140회·PECS 140회 (ai-datacenter-tech)", "PEIM 140회 (ai-supercomputing-platform)", "PECS 138회 (public-network-backup-recovery)", "PECS 140회 (ai-datacenter-special-act)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
---

# AI 데이터센터·슈퍼컴퓨팅 인프라 구축 기술 서브노트

> **두음 머리에 박기 🧠**
> - **알·인·로·엔·스** (AI 데이터센터 저지연 5대 기술: **R**DMA, **I**nfiniBand, **Ro**CE, **N**VLink/NVSwitch, **S**martNIC/DPU)
> - **메·롱·클** (DCI 3대 아키텍처 유형: **메**트로 DCI(<1ms), **롱**홀 Long-haul DCI, **클**라우드 DCI)
> - **전·입·P·기** (AIDC 특별법 4대 지원내용: **전**력수급계획 연계, **입**지규제 완화, **P**UE 효율기준, **기**금 조성)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **대규모 AI 데이터센터·슈퍼컴퓨팅 구축 기술 (저지연 인터커넥트·DCI·AIDC)** |
| **정의** | GPU·NPU AI 가속기를 대규모 집적한 **AI 데이터센터**를 마이크로초급 저지연 **인터커넥트**와 사이트 간 고대역폭 **DCI**로 구성하며, 「AIDC 특별법」이 국가전략시설 지정을 뒷받침한다. |
| **키워드** | RDMA/InfiniBand/RoCE/NVLink, Spine-Leaf/Fat-Tree, 액침 냉각, DWDM/OTN, AIDC 특별법, GPU Pod |
| **개념도** | `[ GPU 클러스터 노드 ] ── NVLink/NVSwitch (노드 내) ──`<br>`── RDMA/InfiniBand/RoCE (노드 간, Spine-Leaf 패브릭) ──`<br>`── DCI: DWDM/OTN/ZR+ 코히어런트 광학 (사이트 간, Metro/Long-haul) ──`<br>`→ 지연 예산: 동일 캠퍼스 <100μs, Metro <1ms, Long-haul <10ms` |
| **구성요소** | 1. **AI 데이터센터 정의·부상배경**: GPU/NPU 대규모 집적 고밀도컴퓨팅 시설, LLM 파라미터 폭증(수천억~조단위)으로 기존 범용DC(전력·냉각·네트워크)로는 감당 불가<br>2. **저지연 인터커넥트**: RDMA(CPU 개입없는 원격 메모리 접근), InfiniBand(HPC/AI 특화 400Gb/s+), RoCE(이더넷 위 RDMA), NVLink/NVSwitch(GPU 간 최대 900GB/s), SmartNIC/DPU(네트워크 오프로드)<br>3. **스케일링·컴퓨팅 아키텍처**: Spine-Leaf(2계층 Clos, 균등 동서 트래픽), Fat-Tree(비차단 스위칭), GPU/NPU/TPU 가속기+분산스토리지(Lustre/GPFS)+오케스트레이션(K8s/Slurm/Ray)+분산학습프레임워크(FSDP/DeepSpeed/Megatron)<br>4. **쿨링 기술**: 액침 냉각(Immersion), 직접 액냉(DLC, 필수), PUE 목표 1.2 이하<br>5. **DCI 기술**: OTN/DWDM(파장 다중화), SR-IOV, MPLS-TP, ZR/ZR+ 코히어런트 광학(80km~2000km)<br>6. **AIDC 특별법(2025)**: AI데이터센터 국가전략시설 지정, 전력수급계획 연계·입지규제 완화·PUE기준 마련·지원기금 조성(전·입·P·기) — 배경: 랙당 50~100kW+ 전력수요 급증, 수도권 집중 완화 |
| **비교** | **기존(범용) 데이터센터**<br>- 전력밀도: 랙당 5~10kW, 공랭 중심<br>- 네트워크: 이더넷 기반 남북(North-South) 트래픽<br>- 확장: 서버 개별 확장<br><br>**AI 데이터센터**<br>- 전력밀도: 랙당 50~100kW+, 액침·DLC 필수<br>- 네트워크: InfiniBand/RoCE 기반 동서(East-West) 트래픽<br>- 확장: GPU 클러스터(Pod) 단위 확장<br><br>**Metro DCI**<br>- 거리·지연: 도시 내 수십km, <1ms<br>- 용도: 동일권역 멀티AZ 동기화<br><br>**Long-haul DCI**<br>- 거리·지연: 수백~수천km, <10ms(능동 광증폭 필요)<br>- 용도: DR용 원거리 사이트 연결 |
| **차별화** | **AI 분산 학습 병목 해소 및 국가정책 연계 인프라 설계 전략**<br>1. **All-reduce 병목 ↔ 인터커넥트 계층 매칭**: 지연 민감 집합통신 → 노드내 NVLink·노드간 InfiniBand/RoCE·사이트간 DCI 계층 매칭 → 병목 최소화<br>2. **Spine-Leaf 스케일 아웃**: 3계층 대비 2계층 Clos → 홉 수 감소, 동서 트래픽 균등분산 → 대역폭 병목 완화<br>3. **전력밀도 급증 → 쿨링 전환**: 공랭 한계 → 액침냉각·DLC 전환, PUE 1.2 이하 목표<br>4. **AIDC 특별법 활용 입지전략**: 수도권 전력망 과부하 우려 → 지방분산 유인책(전력·세제) 활용해 신규 클러스터 지방 입지 검토, 지역 전력망 투자부담·탄소중립 목표 상충 리스크 병행 관리 |
