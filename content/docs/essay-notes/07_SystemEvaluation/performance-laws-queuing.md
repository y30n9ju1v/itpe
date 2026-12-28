---
title: "성능 법칙·대기행렬·병목분석"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "LittlesLaw_USL", "Amdahl_Gustafson", "MM1대기행렬", "IOPS_Throughput"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/07_SystemEvaluation/littles-amdahl-law", "/docs/subnotes/07_SystemEvaluation/iops-throughput", "/docs/subnotes/04_ComputerSystems/algorithm-complexity-big-o"]
---

# 성능 법칙·대기행렬·병목분석

> **출제 포인트**: 시스템 성능 분석 5대 법칙(Little's Law, Amdahl, Gustafson, USL, M/M/1 대기행렬)과 스토리지 성능 관계식(IOPS·Latency·QD·Block Size·Throughput)을 수식과 수치 계산 예제로 전개하고, 실무 병목 제거 아키텍처를 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: 동시성(Little), 병렬 한계(Amdahl·Gustafson·USL), 포화 지연(M/M/1), 스토리지(IOPS·Throughput·QD·Latency)를 수학 모델링해 병목을 진단하는 체계다.
- **핵심 논지**: 서버 증설만으론 직렬·일관성(κ)·포화(ρ→1)를 못 넘으므로 `수식 기반 병목 식별 → 락 제거·Big-O·I/O 최적화`가 선행되어야 한다.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 경험적 튜닝 한계와 정량 모델링 필요성 | 0.4p |
| II. 병렬 4법칙 | Little, Amdahl, Gustafson, USL 수식·예제 | 0.9p |
| III. M/M/1·IOPS | `Wq=ρ/(μ(1-ρ))`, `IOPS=QD/Latency`, `Throughput` | 0.9p |
| IV. 병목·개선 | ρ≤70% 관리, USL κ 해소, Big-O/I/O 최적화 | 0.6p |
| V. 결론 | 정량 모델링 + USE/RED 관측 통합 | 0.2p |

## 2. 핵심 도식

```text
Wq▲     / (ρ=0.95 폭증) | C(N)▲  ／ 선형
  │    / ★경보 ρ=70~80% |      │／ ── Amdahl(1/(1-P))
  │ _.'                 |      │╱ ╭─ USL(κ>0: 역전)
  └─────────► 이용률 ρ  |      └──────────► 노드 N
```

## 3. 핵심 전개

### 3.1 5대 성능 법칙 및 계산 예제

| 법칙 | 공식 | 시사점 · 계산 예제 |
| :--- | :--- | :--- |
| **Little** | $L=\lambda W$ | `λ=200/s, W=0.15s` → `L=30`(풀 40~50) |
| **Amdahl** | $S(N)=\frac{1}{(1-P)+P/N}$ | `P=0.9, N=10` → `5.26배`(최대 **10배**) |
| **Gustafson** | $S(N)=N-\alpha(N-1)$ | 문제 크기 동반 확대(Scaled Speedup) |
| **USL** | $C(N)=\frac{N}{1+\sigma(N-1)+\kappa N(N-1)}$ | 경합(σ)+일관성(κ). `κ>0` 시 **역전** |
| **M/M/1** | $W_q=\frac{\rho}{\mu(1-\rho)},\; L_q=\frac{\rho^2}{1-\rho}$ | `μ=100`: `ρ=0.7` `23.3ms` vs `ρ=0.95` `190ms` |

### 3.2 스토리지 성능 관계식

- $\text{IOPS}\approx\text{QD}/\text{Latency(s)}$, $\text{Throughput}=\text{IOPS}\times\text{Block Size}$.
- **예제**: ① 4KB 랜덤(`0.5ms, QD=32`) → `64,000 IOPS / 256MB/s`(IOPS 지배) ② 1MB 순차(`2,000 IOPS`) → `2,000MB/s`(Throughput 지배).

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **확장 시 역전(USL κ)** | 분산 락·캐시 무효화·동기 복제 폭증 | **Sharding(무공유)**, 낙관적 락·CQRS, 최종 일관성 |
| **이용률 85%+ 지연 폭증** | 평균 CPU 오판, 버스트 시 큐 폭발 | **이용률 ≤70%** 오토스케일링 + **USE/RED 관측** |
| **알고리즘·I/O 착시** | `O(n²)`·N+1, 순차 Throughput 기준 선정 | 인덱스·배치 페치(Big-O 개선), **4KB 랜덤 IOPS·p99** 기준 |

## 5. 차별화 및 결론

- **차별화**: ① 4종 수치 예제(Little 30·Amdahl 5.26배·M/M/1 23.3 vs 190ms·64K IOPS) 완비 ② USL `κ` 역전 도식 ③ HW 증설 전 `O(n²)→O(n log n)` 앱 개선 선행 강조.
- **결론**: 5대 법칙과 IOPS 관계식으로 병목을 정량 증명하고 USE/RED 관측을 결합해야 고성능을 보장한다.

## 연계 서브노트

- [시스템 응답 성능 분석 모델]({{< relref "/docs/subnotes/07_SystemEvaluation/littles-amdahl-law" >}})
- [IOPS와 Throughput (시스템 성능평가 지표)]({{< relref "/docs/subnotes/07_SystemEvaluation/iops-throughput" >}})
- [알고리즘 복잡도와 O-Notation]({{< relref "/docs/subnotes/04_ComputerSystems/algorithm-complexity-big-o" >}})
