---
title: "HBM·CXL·PIM 메모리 중심 아키텍처"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "HBM", "CXL", "PIM", "메모리월"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/04_ComputerSystems/hbm-cxl-pim", "/docs/subnotes/04_ComputerSystems/memory-hierarchy-wall"]
---

# HBM·CXL·PIM 메모리 중심 아키텍처

> **출제 포인트**: HBM은 대역폭, CXL은 용량·공유, PIM은 데이터 이동 감소라는 서로 다른 해법임을 비교한다.

## 1. 답안 개요

**정의**: 메모리 중심 아키텍처는 연산성능 대비 메모리 대역폭·용량·데이터 이동이 병목이 되는 Memory Wall을 HBM, CXL, PIM 등으로 완화하는 설계 접근이다.

## 2. 핵심 도식

```text
      [CPU/GPU/Accelerator]
        │        │
  HBM: 초고대역폭  CXL.cache/mem: 확장·공유·풀링
        │        │
        └── [Memory Pool] ── PIM: 메모리 근처/내부 연산
                   ↓
             데이터 이동·전력 감소
```

## 3. 기술 비교

| 기술 | 해결 목표 | 핵심 구조 | 주요 고려사항 |
| :--- | :--- | :--- | :--- |
| HBM | 대역폭·전력효율 | TSV 적층·넓은 인터페이스 | 비용·열·패키징 용량 |
| CXL | 용량·공유·조합성 | PCIe PHY 기반 일관성 프로토콜 | 지연·토폴로지·보안 |
| PIM | 데이터 이동 | 메모리 내부/근접 연산 | 프로그래밍 모델·범용성 |

## 4. 답안 전개

1. Memory Wall과 AI/HPC 워크로드 특성
2. HBM 구조와 GPU 학습 대역폭 개선
3. CXL 메모리 확장·풀링·계층화
4. PIM/PNM의 이동 최소화와 대상 연산
5. 통합 적용 시 성능·비용·일관성·열 관리

## 5. 적용 전략

- Roofline 분석으로 Compute-bound/Memory-bound 구분
- 자주 접근하는 Tensor는 HBM, 대용량 저빈도 데이터는 CXL 계층화
- 단순 반복·대규모 병렬 연산을 PIM 후보로 선별
- NUMA 인지 배치와 데이터 지역성 최적화
- 실제 워크로드에서 대역폭뿐 아니라 지연·전력·총비용 측정

## 6. 결론

세 기술은 대체 관계가 아니라 상호보완 관계다. 워크로드의 데이터 이동 패턴을 기준으로 대역폭·용량·연산 위치를 공동 설계해야 Memory Wall 완화 효과를 얻는다.

## 연계 서브노트

- [HBM·CXL·PIM]({{< relref "/docs/subnotes/04_ComputerSystems/hbm-cxl-pim" >}})
- [메모리 계층·Memory Wall]({{< relref "/docs/subnotes/04_ComputerSystems/memory-hierarchy-wall" >}})
