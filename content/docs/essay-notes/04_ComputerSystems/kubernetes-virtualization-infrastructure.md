---
title: "가상화·컨테이너·Kubernetes 인프라"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "Kubernetes", "컨테이너", "가상화", "샌드박스"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/04_ComputerSystems/k8s-virtualization", "/docs/subnotes/04_ComputerSystems/serverless-faas", "/docs/subnotes/04_ComputerSystems/server-network-redundancy"]
---

# 가상화·컨테이너·Kubernetes 인프라

> **출제 포인트**: Type-1/2 하이퍼바이저·컨테이너·마이크로VM(gVisor·Kata·Firecracker) 격리 모델을 비교하고, Kubernetes Control Plane/Worker 아키텍처·워크로드(Deployment/StatefulSet/DaemonSet)·오토스케일링(HPA/VPA/CA)·CNI/CSI/NetworkPolicy 기반 고가용 인프라를 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: VM·컨테이너로 자원을 추상화하고 Kubernetes로 배치·복구·확장을 자동화하는 인프라.
- **핵심 논지**: 공유 커널 취약성과 VM 지연을 보완하려면 `격리 조합(VM·컨테이너·gVisor/Kata/Firecracker) + etcd HA + CNI/CSI/NetworkPolicy + HPA/VPA/CA`를 통합 설계해야 함.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | VM→컨테이너→서버리스 진화 | 0.4p |
| II. 격리 모델 | Type-1/2 vs 컨테이너 vs gVisor/Kata/Firecracker | 0.8p |
| III. K8s 구조 | Control/Worker, 워크로드 3종, HPA/VPA/CA, CNI/CSI | 0.9p |
| IV. 쟁점·개선 | 탈출·etcd SPOF, HPA/VPA·FinOps, 업그레이드 | 0.7p |
| V. 결론 | 제로트러스트 격리 기반 고가용 K8s 제언 | 0.2p |

## 2. 핵심 도식

```text
[Control Plane HA] API Server ◀─▶ etcd(Raft 3·5대)·Scheduler·Controller Mgr
[Worker] kubelet·kube-proxy·CRI/CNI/CSI
  ├─ Deployment(무상태)·StatefulSet(고정ID·PVC)·DaemonSet(전노드)
  └─ Sandbox(gVisor/Kata/Firecracker)·NetworkPolicy | HPA·VPA·CA/Karpenter
```

## 3. 핵심 전개

### 3.1 하이퍼바이저 · 컨테이너 · 샌드박스 비교

| 구분 | Type-1/2 하이퍼바이저 | 일반 컨테이너 | gVisor / Kata / Firecracker |
| :--- | :--- | :--- | :--- |
| **격리** | 베어메탈(1)·Host OS(2) / Guest 분리 | 커널 공유(Namespace·cgroups) | 유저스페이스 커널·마이크로VM(**최상**) |
| **기동** | 수십 초·고오버헤드 / 레거시 | **ms~초·극저** / MSA | **수백 ms·저** / 멀티테넌트·FaaS |

### 3.2 Kubernetes 리소스 · 확장 · 플러그인

- **Control/Worker**: API Server·**etcd**(Raft 3/5대)·Scheduler·Controller Mgr / `kubelet`·`kube-proxy`·CRI(`containerd`).
- **워크로드·확장**: Deployment·StatefulSet·DaemonSet / **HPA**(Pod)·**VPA**(리소스)·**CA/Karpenter**(Node).
- **플러그인·FaaS**: **CNI**(Cilium)·**CSI**(볼륨)·**NetworkPolicy**(최소허용); FaaS 콜드스타트는 Firecracker·Provisioned Concurrency 보완.

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **탈출·etcd SPOF** | 공유 커널, 단일 etcd | **gVisor/Kata/Firecracker**, PSA Restricted + **멀티AZ 3/5대 etcd HA** |
| **HPA/VPA·비용** | CPU 중복제어, 과대요청 | **HPA 우선**(VPA Recommender), **Karpenter**·FinOps(OpenCost) |
| **업그레이드 중단** | API 폐기·CNI 비호환 | GitOps **Blue-Green 클러스터**, `pluto` 스캔·단계 Drain |

## 5. 차별화 및 결론

- **차별화**: ① Type-1/2·CRI/CNI/CSI·워크로드 3종·HPA/VPA/CA 경계 명확화 ② **gVisor·Kata·Firecracker** 대비 ③ **Default-Deny NetworkPolicy + Cilium + 멀티AZ etcd HA** 제언.
- **결론**: 샌드박스 격리, Control Plane HA, 최소권한 네트워크·FinOps 균형으로 안전한 클라우드를 운영해야 한다.

## 연계 서브노트

- [컨테이너 가상화 및 쿠버네티스]({{< relref "/docs/subnotes/04_ComputerSystems/k8s-virtualization" >}})
- [서버리스 컴퓨팅 (Serverless / FaaS)]({{< relref "/docs/subnotes/04_ComputerSystems/serverless-faas" >}})
- [서버·네트워크 이중화 실무 (L4/SW/공공망 사례)]({{< relref "/docs/subnotes/04_ComputerSystems/server-network-redundancy" >}})
