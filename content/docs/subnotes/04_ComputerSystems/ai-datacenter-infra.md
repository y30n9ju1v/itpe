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
weight: 1
---

# [A] AI 데이터센터·슈퍼컴퓨팅 인프라 구축 기술 서브노트

> **두음 머리에 박기 🧠**
> - **알·인·로·엔·스** (저지연 5대 기술: **R**DMA·**I**nfiniBand·**Ro**CE·**N**VLink·**S**martNIC/DPU)
> - **전·입·추·지 / 메·롱·클** (AIDC법 4축: **전**력·**입**지·**추**진·**지**원 / DCI: **메**트로·**롱**홀·**클**라우드)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **AI 데이터센터·슈퍼컴퓨팅 구축 기술 (인터커넥트·DCI·AIDC)** |
| **정의** | GPU·NPU를 대규모 집적한 **AI 데이터센터**를 저지연 **인터커넥트**·고대역 **DCI**·액체냉각으로 구성하며, 「AIDC 특별법」(2026.6.9 공포, 2027.3.10 시행 예정)이 국가 지원 체계를 뒷받침한다. |
| **키워드** | RDMA/IB/RoCE/NVLink, Spine-Leaf/Fat-Tree, DLC·액침, DWDM/ZR+, AIDC 특별법 |
| **개념도** | `[노드 내] NVLink` → `[노드 간] RDMA·IB·RoCE(Spine-Leaf)` → `[DCI] DWDM/ZR+(Metro<1ms·Long<10ms)` |
| **구성요소** | 1. **인터커넥트**: RDMA(CPU 우회), InfiniBand(400Gb/s+), RoCE, NVLink/NVSwitch(900GB/s), DPU<br>2. **네트워크·SW**: Spine-Leaf(2계층 Clos)·Fat-Tree(비차단), Lustre/GPFS·Slurm/K8s·FSDP/DeepSpeed<br>3. **냉각·DCI**: 랙당 50~100kW+ DLC·액침(PUE≤1.2 목표), OTN/DWDM/ZR+ 광학(80~2000km)<br>4. **AIDC 특별법(2026.6.9 공포/2027.3.10 시행 예정)**: 복합 인허가·전력계통/입지 특례·지원체계 |
| **비교** | **범용 DC**: 랙당 5~10kW 공랭 / 이더넷 남북 트래픽 / 서버 단위 확장<br><br>**AI DC**: 랙당 50~100kW+ DLC·액침 / IB·RoCE 동서 트래픽 / GPU Pod 확장 |
| **차별화** | 1. **[실무 패턴] 계층 정합**: All-Reduce 병목 완화 → 노드 내 NVLink·노드 간 IB/RoCE·사이트 간 DCI 매칭<br>2. **[표준·권고] AIDC법 입지·냉각**: 전력·입지 특례 지방분산 + DLC/액침 전환으로 PUE≤1.2 달성 |
