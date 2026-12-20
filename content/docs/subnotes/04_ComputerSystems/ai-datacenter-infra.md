---
title: "AI 데이터센터·슈퍼컴퓨팅 인프라 구축 기술"
date: 2026-09-07T23:11:52+09:00
tags: ["컴퓨터시스템", "인프라아키텍처", "데이터센터", "DCI", "저지연", "AI인프라", "AI슈퍼컴퓨팅", "AIDC", "서브노트"]
draft: false
past_exam_refs: ["PEIM 134회·PEIM 140회·PECS 140회 (ai-datacenter-tech)", "PEIM 140회 (ai-supercomputing-platform)", "PECS 140회 (ai-datacenter-special-act)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
---

# AI 데이터센터·슈퍼컴퓨팅 인프라 구축 기술 서브노트

> **두음 머리에 박기 🧠**
> - **알·인·로·엔·스** (AI 데이터센터 저지연 5대 기술: **R**DMA, **I**nfiniBand, **Ro**CE, **N**VLink/NVSwitch, **S**martNIC/DPU)
> - **메·롱·클** (DCI 3대 아키텍처 유형: **메**트로 DCI(<1ms), **롱**홀 Long-haul DCI, **클**라우드 DCI)
> - **전·입·추·지** (AIDC 특별법 4대 핵심축: **전**력계통 특례, **입**지 특례, **추**진체계·복합 인허가, **지**원체계)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **대규모 AI 데이터센터·슈퍼컴퓨팅 구축 기술 (저지연 인터커넥트·DCI·AIDC)** |
| **정의** | GPU·NPU AI 가속기를 대규모 집적한 **AI 데이터센터**를 마이크로초급 저지연 **인터커넥트**와 사이트 간 고대역폭 **DCI**로 구성하며, 「AIDC 특별법」(2026.6.9 공포, 2027.3.10 시행 예정)이 국가적 구축·지원 체계를 뒷받침한다. |
| **키워드** | RDMA/InfiniBand/RoCE/NVLink, Spine-Leaf/Fat-Tree, 액침 냉각, DWDM/OTN, AIDC 특별법, GPU Pod |
| **개념도** | `[ GPU 클러스터 노드 ] ── NVLink/NVSwitch (노드 내) ──`<br>`── RDMA/InfiniBand/RoCE (노드 간, Spine-Leaf 패브릭) ──`<br>`── DCI: DWDM/OTN/ZR+ 코히어런트 광학 (사이트 간, Metro/Long-haul) ──`<br>`→ 지연 예산: 동일 캠퍼스 <100μs, Metro <1ms, Long-haul <10ms` |
| **구성요소** | 1. **AI 데이터센터 정의·부상배경**: GPU/NPU 대규모 집적 고밀도컴퓨팅 시설, LLM 파라미터 폭증(수천억~조단위)으로 기존 범용DC(전력·냉각·네트워크)로는 감당 불가<br>2. **저지연 인터커넥트**: RDMA(CPU 개입없는 원격 메모리 접근), InfiniBand(HPC/AI 특화 400Gb/s+), RoCE(이더넷 위 RDMA), NVLink/NVSwitch(GPU 간 최대 900GB/s), SmartNIC/DPU(네트워크 오프로드)<br>3. **스케일링·컴퓨팅 아키텍처**: Spine-Leaf(2계층 Clos, 균등 동서 트래픽), Fat-Tree(비차단 스위칭), GPU/NPU/TPU 가속기+분산스토리지(Lustre/GPFS)+오케스트레이션(K8s/Slurm/Ray)+분산학습프레임워크(FSDP/DeepSpeed/Megatron)<br>4. **쿨링 기술**: 액침 냉각(Immersion), 직접 액냉(DLC, 필수), PUE 목표 1.2 이하<br>5. **DCI 기술**: OTN/DWDM(파장 다중화), SR-IOV, MPLS-TP, ZR/ZR+ 코히어런트 광학(80km~2000km)<br>6. **AIDC 특별법(2026.6.9 공포 / 2027.3.10 시행 예정)**: AI데이터센터 산업 진흥 근거, 복합 인허가 일괄처리·전력계통영향평가 및 입지 특례·지원체계 마련(세부 요건은 시행령 및 관계 법령 확인 필요; PUE·WUE는 법정 기준 여부와 별개로 운영 KPI 관리) — 배경: 랙당 50~100kW+ 전력수요 급증, 수도권 집중 완화 |
| **비교** | **기존(범용) 데이터센터**<br>- 전력밀도: 랙당 5~10kW, 공랭 중심<br>- 네트워크: 이더넷 기반 남북(North-South) 트래픽<br>- 확장: 서버 개별 확장<br><br>**AI 데이터센터**<br>- 전력밀도: 랙당 50~100kW+, 액침·DLC 필수<br>- 네트워크: InfiniBand/RoCE 기반 동서(East-West) 트래픽<br>- 확장: GPU 클러스터(Pod) 단위 확장<br><br>**Metro DCI**<br>- 거리·지연: 도시 내 수십km, <1ms<br>- 용도: 동일권역 멀티AZ 동기화<br><br>**Long-haul DCI**<br>- 거리·지연: 수백~수천km, <10ms(능동 광증폭 필요)<br>- 용도: DR용 원거리 사이트 연결 |
| **차별화** | **AI 분산 학습 병목 완화 및 국가정책 연계 인프라 설계 전략**<br>1. **[일반적 실무 패턴] All-reduce 병목 ↔ 인터커넥트 계층 매칭**: 지연 민감 집합통신 → 노드내 NVLink·노드간 InfiniBand/RoCE·사이트간 DCI 계층 매칭 → 병목 최소화<br>2. **[일반적 실무 패턴] Spine-Leaf 스케일 아웃**: 3계층 대비 2계층 Clos → 홉 수 감소, 동서 트래픽 균등분산 → 대역폭 병목 완화<br>3. **[일반적 실무 패턴] 전력밀도 급증 → 쿨링 전환**: 공랭 한계 → 액침냉각·DLC 전환, PUE 1.2 이하 운영 KPI 목표<br>4. **[표준·공식 권고] AIDC 특별법 연계 입지전략**: 수도권 전력망 과부하 우려 → 시행령·관계 법령 요건에 맞춘 전력·입지 특례 검토 및 지방 입지 다변화, 지역 전력망 투자부담·탄소중립 목표 상충 리스크 병행 관리 |
