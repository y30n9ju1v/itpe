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

## 1. 답안 개요

**정의**: 가상화·컨테이너·Kubernetes 인프라는 물리 자원을 하이퍼바이저(VM) 또는 커널 격리(Namespace·cgroups)로 추상화하고, Kubernetes 선언형 오케스트레이션으로 자동 배치·복구·확장·네트워크·스토리지 생명주기를 통합 관리하는 클라우드 플랫폼 기반이다.

**핵심 논지**: 공유 커널 기반 일반 컨테이너는 멀티테넌트·서버리스 보안 격리에 취약하고 VM은 밀도·기동속도가 떨어지므로 `용도별 격리 모델 조합(VM·컨테이너·gVisor/Kata/Firecracker) + K8s Control Plane HA(etcd 정족수) + CNI/CSI/NetworkPolicy 최소권한 + HPA/VPA/CA 다층 오토스케일링`으로 민첩성·보안·가용성을 동시 확보해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 베어메탈→VM→컨테이너→서버리스 진화, 오케스트레이션 필요성 | 0.4p |
| II. 하이퍼바이저·컨테이너·샌드박스 | Type-1/2, VM vs Container vs **gVisor/Kata/Firecracker** 비교표 | 0.8p |
| III. K8s 아키텍처·워크로드·확장 | Control Plane/Worker, Deployment/StatefulSet/DaemonSet, **HPA/VPA/CA**, CNI/CSI | 0.9p |
| IV. 쟁점·개선방안 | etcd SPOF·업그레이드, 멀티테넌트 보안(NetworkPolicy), 콜드스타트·FinOps | 0.7p |
| V. 결론 | 선언형 자동화와 제로트러스트 격리가 결합된 고가용 K8s 전략 제언 | 0.2p |

## 3. 핵심 도식

```text
┌─────────────────── [Kubernetes Control Plane (HA: 홀수대)] ──────────────────┐
│  [API Server] ◄──▶ [etcd (Raft 정족수: 3/5대)]   [Scheduler] [Controller Mgr]│
└─────────────────────────────────┬────────────────────────────────────────────┘
                                  │ (선언형 상태 조정 / mTLS)
       ┌──────────────────────────┴──────────────────────────┐
       ▼                                                     ▼
┌──────────────────────────────┐            ┌──────────────────────────────────┐
│ [Worker Node 1]              │            │ [Worker Node 2]                  │
│  kubelet · kube-proxy · CNI  │            │  kubelet · kube-proxy · CSI      │
│  ┌────────────┐ ┌──────────┐ │            │  ┌────────────┐ ┌──────────────┐ │
│  │Deployment  │ │DaemonSet │ │            │  │StatefulSet │ │Sandbox Pod   │ │
│  │(무상태 앱) │ │(로그/보안│ │            │  │(DB/Kafka)  │ │(gVisor/Kata/ │ │
│  └────────────┘ └──────────┘ │            │  └────────────┘ │ Firecracker) │ │
│      [NetworkPolicy: L3/L4 최소허용]      │                 └──────────────┘ │
└───────────────────────────────────────────┴──────────────────────────────────┘
   [오토스케일링 3축]: HPA(Pod 수) · VPA(CPU/Mem 요청) · CA(Node 수) / Karpenter
```

## 4. 상세 전개

### 4.1 Type-1/2 하이퍼바이저 · 컨테이너 · 마이크로VM/샌드박스 비교

| 구분 | Type-2 하이퍼바이저 | Type-1 하이퍼바이저 | 일반 컨테이너 | gVisor / Kata / Firecracker |
| :--- | :--- | :--- | :--- | :--- |
| **구조·커널** | Host OS 위 VM | **베어메탈 위 직접** (ESXi/KVM) | Host 커널 공유 (**Namespace·cgroups**) | **사용자공간 커널(gVisor)** / **경량 마이크로VM(Kata·Firecracker)** |
| **격리·보안** | 높음 (Guest OS 분리) | 높음 (엔터프라이즈 표준) | 중간 (커널 익스플로잇 전파 위험) | **매우 높음 (멀티테넌트·FaaS 적합)** |
| **기동·오버헤드** | 느림 · 높음 | 수십 초 · 중간 | **밀리초~초 · 매우 낮음** | **수백 ms · 낮음** *(보안-속도 최적 절충)* |

### 4.2 Kubernetes 핵심 리소스 · 확장 · 플러그인 체계

| 영역 | 핵심 요소 | 역할·설계 포인트 |
| :--- | :--- | :--- |
| **Control Plane** | **API Server · etcd · Scheduler · Controller Mgr** | `etcd`는 **Raft 합의(3·5대 홀수)** 로 클러스터 SSOT 보관, 모든 통신은 API Server 경유 |
| **Worker Node** | **kubelet · kube-proxy · Container Runtime(containerd)** | Pod 생명주기 관리·네트워크 라우팅·실행기 추상화(CRI) |
| **워크로드 3종** | **Deployment** / **StatefulSet** / **DaemonSet** | Deployment(무상태·Rolling) / StatefulSet(**고정 ID·PVC 순서 보장**) / DaemonSet(**전 노드 에이전트**) |
| **오토스케일링 3축** | **HPA** / **VPA** / **CA(Karpenter)** | HPA(트래픽→복제수) / VPA(컨테이너 CPU·Mem 적정화) / CA(노드 부족 시 **클러스터 확장**) |
| **네트워크/스토리지** | **CNI · CSI · NetworkPolicy** | CNI(Cilium/Calico·eBPF) / CSI(영속 볼륨 동적 프로비저닝) / NetworkPolicy(**기본 거부→최소 허용**) |

- **서버리스(FaaS) 연계**: **Scale-to-Zero**·이벤트 기반 과금 장점 vs **콜드 스타트·실행시간 제한·상태 비보존** 한계 → Firecracker 마이크로VM·Knative/Provisioned Concurrency로 보완.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **컨테이너 탈출(Escape)·멀티테넌트 침해** | 공유 Host 커널·Privileged Pod 남용 | **gVisor/Kata/Firecracker** 샌드박스, PSS(Restricted)·non-root·Seccomp·**NetworkPolicy** |
| **Control Plane·etcd 단일 장애 및 유실** | 짝수/단일 노드 운영, 백업 미검증 | **3·5대 멀티AZ etcd HA**, 정기 스냅샷 백업+복원 훈련, API Server 이중화(L4/LB) |
| **HPA·VPA 동시 충돌 및 스케일링 지연** | 동일 CPU 지표 중복 제어, 이미지 풀링 지연 | CPU/Mem은 **HPA(수평) 우선**·VPA는 Recommender 모드, **Karpenter**·노드 버퍼·이미지 경량화 |
| **유휴 리소스 과다 할당('K8s 세금')** | `requests` 과대 책정, 단편화 | **FinOps 가시화**(OpenCost/Kubecost), VPA 권고·Bin-packing·Spot 노드 혼합 |
| **대규모 클러스터 업그레이드 장애** | API 폐기·CNI/CSI 비호환 | GitOps 기반 **Blue-Green 클러스터 전환**, 사전 deprecation 스캔(`pluto`)·단계적 Drain |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: **Type-1/2 하이퍼바이저**, **CNCF 표준 인터페이스(CRI·CNI·CSI)**, **3대 워크로드(Deployment·StatefulSet·DaemonSet)**, **오토스케일링 3축(HPA·VPA·CA)** 을 정확한 책임 경계로 구분한다.
- **일반적 실무 패턴**: 컨테이너의 공유 커널 한계를 짚고 서버리스·신뢰 불가 코드에 쓰이는 **gVisor(유저스페이스 커널) · Kata Containers · Firecracker(마이크로VM)** 격리 대안을 비교 제시한다.
- **답안 제언**: K8s 보안을 클러스터 외부 방화벽이 아니라 **Pod 간 기본 거부(Default-Deny) NetworkPolicy + eBPF 기반 CNI(Cilium) + PSA Restricted + 멀티AZ etcd HA** 로 구현하는 클라우드 네이티브 이중화 전략을 제언한다.

## 7. 결론

가상화·컨테이너·Kubernetes는 인프라를 코드로 다루고 자동 복구·탄력 확장을 실현하는 현대 디지털 시스템의 실행 엔진이다. 워크로드 민감도에 맞춘 샌드박스 격리(gVisor/Kata/Firecracker), 견고한 Control Plane HA, CNI/CSI/NetworkPolicy 최소권한 및 HPA/VPA/CA·FinOps 균형을 결합해 안전하고 효율적인 클라우드 플랫폼을 운영해야 한다.

## 연계 서브노트

- [컨테이너 가상화 및 쿠버네티스]({{< relref "/docs/subnotes/04_ComputerSystems/k8s-virtualization" >}})
- [서버리스 컴퓨팅 (Serverless / FaaS)]({{< relref "/docs/subnotes/04_ComputerSystems/serverless-faas" >}})
- [서버·네트워크 이중화 실무 (L4/SW/공공망 사례)]({{< relref "/docs/subnotes/04_ComputerSystems/server-network-redundancy" >}})
