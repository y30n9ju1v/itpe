---
title: "SDN·NFV 기반 네트워크 전환"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "SDN", "NFV", "네트워크가상화", "오케스트레이션"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/05_Networks/sdn-nfv-architecture", "/docs/subnotes/05_Networks/vxlan-network-virtualization"]
---

# SDN·NFV 기반 네트워크 전환

> **출제 포인트**: SDN의 제어 분리와 NFV의 기능 가상화를 구분하고, 오케스트레이션으로 통합하는 구조를 제시한다.

## 1. 답안 개요

**정의**: SDN은 제어평면을 데이터평면에서 분리해 중앙 정책으로 프로그래밍하고, NFV는 전용 네트워크 장비 기능을 범용 인프라의 소프트웨어 기능으로 구현한다.

## 2. 통합 구조

```text
[OSS/BSS·서비스 정책]
          ↓
[SDN Controller] ↔ [NFV MANO: Orchestrator/VNFM/VIM]
      ↓ Southbound             ↓
[Switch/Fabric]         [VNF/CNF on Cloud]
          └──── Service Function Chain ────┘
```

## 3. 권장 목차

1. 전통 네트워크 한계와 소프트웨어화 필요성
2. SDN 3계층·Northbound/Southbound 구조
3. NFV Infrastructure·VNF/CNF·MANO 구조
4. SDN-NFV 연계와 서비스 체이닝
5. 이중화·보안·성능·운영 전환 전략

## 4. 비교와 통합

| 구분 | SDN | NFV |
| :--- | :--- | :--- |
| 대상 | 네트워크 제어 | 네트워크 기능 |
| 핵심 | 제어/전달 분리·프로그램 가능성 | 전용장비 탈피·소프트웨어화 |
| 구성 | Controller·Data Plane | VNF/CNF·NFVI·MANO |
| 결합효과 | 정책 기반 경로+탄력적 기능 배치 |

## 5. 위험과 개선

- Controller 집중위험 → 클러스터·분산제어·상태동기화
- 가상화 성능손실 → DPDK/SR-IOV·가속기·성능격리
- MANO 복잡성 → 표준 모델·GitOps·템플릿 자동화
- 동서/남북 보안 → mTLS·마이크로세그멘테이션·정책검증
- 레거시 공존 → 도메인별 단계전환과 성능 기준선 유지

## 6. 결론

SDN과 NFV의 가치는 장비 교체가 아니라 서비스 의도를 정책과 소프트웨어 기능으로 신속하게 배포하는 데 있다. 제어 안정성과 운영 자동화를 함께 확보해야 한다.

## 연계 서브노트

- [SDN·NFV]({{< relref "/docs/subnotes/05_Networks/sdn-nfv-architecture" >}})
- [VXLAN 네트워크 가상화]({{< relref "/docs/subnotes/05_Networks/vxlan-network-virtualization" >}})
