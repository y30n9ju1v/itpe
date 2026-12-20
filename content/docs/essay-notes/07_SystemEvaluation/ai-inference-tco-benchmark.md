---
title: "AI 추론 벤치마크·TCO"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "MLPerf_Inference", "Goodput_SLO", "Roofline_TCO", "PUE_WUE"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/07_SystemEvaluation/ai-inference-benchmark", "/docs/subnotes/08_EmergingTech/llm-lightweight-inference-performance", "/docs/subnotes/08_EmergingTech/ai-hardware-gpu-tpu-multigpu"]
---

# AI 추론 벤치마크·TCO

> **출제 포인트**: MLPerf Inference 표준 시나리오, Roofline 모델 기반 LLM Prefill/Decode 병목 분석, Goodput·SLO Attainment, `$/1M tokens` TCO 산출식 및 전력·물 효율 지표(PUE/WUE: 시설 vs 시스템 구분)를 통합하여 AI 추론 인프라 평가·선정 체계를 설계하라.

## 1. 답안 개요

**정의**: AI 추론 벤치마크·TCO는 GPU/NPU/ASIC 기반 추론 인프라의 성능(처리량·지연시간·정확도), 서비스 품질 충족률(Goodput/SLO), 토큰당 총소유비용(`$/1M tokens`), 그리고 데이터센터 지속가능성(PUE·WUE)을 표준화된 조건으로 정량 비교하는 평가 체계다.

**핵심 논지**: 단순 피크 FLOPS나 최대 QPS 비교는 실제 서비스 응답성(TTFT/TPOT)과 막대한 전력·냉각 비용을 왜곡하므로, **① MLPerf Inference(정확도 하한 + Server/Offline 분리), ② Roofline 기반 Prefill(Compute) vs Decode(Memory) 분석, ③ Goodput 및 `$/1M tokens` TCO 공식, ④ 시설(PUE/WUE) vs 시스템(Tokens/J)**의 다차원 평가가 필수다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 학습→추론 중심 비용 전환과 피크 FLOPS 비교의 함정 | 0.4p |
| II. MLPerf Inference 및 Roofline 병목 분석 | Server/Offline/Interactive, Prefill(연산 집약) vs Decode(메모리 대역폭 집약) | 0.8p |
| III. Goodput · SLO Attainment · `$/1M tokens` 공식 | SLA 기반 유효 처리량, TCO 산출 공식 및 **수치 계산 예제** | 0.9p |
| IV. PUE/WUE(시설 vs 시스템 구분) 및 실무 쟁점 | 에너지·물 효율 지표 경계, 양자화 정확도 손실·벤치마크 왜곡 개선 | 0.7p |
| V. 결론 | TCO·지연·지속가능성 균형 인프라 선정 제언 | 0.2p |

## 3. 핵심 도식

```text
[LLM 추론 Roofline 모델 및 시설·시스템 효율 경계]

  성능(FLOPS/s) ▲
                │                     ┌────────────────────────── Compute-Bound (Prefill 단계)
                │                    /  • 프롬프트 병렬 연산 (높은 산술 강도!)
                │                   /   • 가속 핵심: Tensor Core, FP8/INT8, FlashAttention
                │                  /
                │  ───────────────•── Ridge Point (정점 FLOPS ÷ 메모리 대역폭)
                │                /
                │               /  Memory-Bandwidth-Bound (Decode 단계)
                │              /   • 토큰 1개씩 순차 생성 (KV 캐시 대량 읽기, 낮은 산술 강도!)
                │             /    • 가속 핵심: HBM 대역폭, Continuous Batching, TurboQuant
                └─────────────────────────────────────────────► 산술 강도 (FLOPs / Byte)

  [전력·효율 측정 경계 구분]
  • 시스템(IT 장비) 지표: Performance/W (tokens/s/W), Energy/Inference (J/req)
  • 시설(데이터센터) 지표: PUE = 총 전력 ÷ IT 전력,  WUE = 연간 물 사용량(L) ÷ IT 에너지(kWh)
```

## 4. 상세 전개

### 4.1 MLPerf Inference 시나리오 및 주요 LLM 지연 지표

| 시나리오 / 지표 | 측정 특성 | 대표 SLA / 활용 대상 |
| :--- | :--- | :--- |
| **Offline** | 전체 배치 최대 처리량(samples/s, tokens/s) | 야간 요약·문서 대량 색인 (지연 무관) |
| **Server** | 포아송 분포 실시간 요청, **꼬리 지연(p99)** 충족 조건 QPS | 실시간 챗봇·API 서빙 (**TTFT·TPOT 필수**) |
| **Interactive** | 더 엄격한 저지연 실시간 시나리오 | 코딩 어시스턴트·실시간 음성 AI |
| **TTFT / TPOT** | 첫 토큰 지연(Prefill 지배) / 토큰당 생성 시간(Decode 지배) | `E2E 지연 = TTFT + (출력토큰수 - 1) × TPOT` |

### 4.2 Goodput · SLO Attainment · `$/1M tokens` 공식 및 계산 예제

- **SLO Attainment**: `SLO 충족률(%) = (TTFT ≤ 임계치 ∧ TPOT ≤ 임계치 인 요청 수 ÷ 전체 요청 수) × 100`
- **Goodput**: 단순 전체 `tokens/s`가 아니라 **SLO(TTFT·TPOT)를 충족한 요청의 유효 처리량(req/s 또는 tokens/s)**. (보통 ≥99% 또는 ≥95% SLO 조건하 최대 Goodput으로 GPU 대수 산정!)
- **토큰당 TCO 공식**:
  $$\text{Cost per 1M Tokens} = \frac{(\text{HW 감가상각/월} + \text{전력·냉각비/월} + \text{상면·네트워크·운영비/월})}{\text{월간 유효 생성 토큰 수 (Goodput 기준)} / 10^6}$$
- **PUE / WUE 구분 공식**:
  - `PUE = 데이터센터 총 전력(kW) ÷ IT 장비 전력(kW)` *(이상치 1.0, 일반 1.4~1.6, 고효율 ≤1.2)*
  - `WUE = 연간 총 물 사용량(L) ÷ IT 장비 전력량(kWh)` *(증발식 냉각 증가에 따른 핵심 ESG 지표)*
  - **핵심 구분**: PUE/WUE는 **시설(건물·냉각) 효율**이고, `tokens/s/W`는 **시스템(GPU/NPU·서버) 효율**이므로 두 지표를 섞어 비교하면 안 된다!

> **수치 계산 예제 (`$/1M tokens`)**:
> 8×H100 서버 1대 월 총비용 = HW 감가상각 **\$8,000** + 전력/냉각(`8kW × PUE 1.3 × 720h × \$0.12/kWh ≈` **\$899**) + 운영/상면 **\$1,101** = **\$10,000/월**.
> 해당 서버가 SLO 충족 하에 평균 가동률 **40%**로 Goodput **2,000 tokens/s** 유지 시,
> 월 유효 토큰 = `2,000 × 0.40 × 86,400 × 30 = 2.0736 × 10⁹ tokens = 2,073.6 M tokens`.
> → **추론 단가** = `\$10,000 ÷ 2,073.6 M ≈ \$4.82 / 1M tokens` (단순 100% 가동률 가정 시 **\$1.93**로 2.5배 과소평가!).

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **양자화 정확도 손실 vs 비용 절감** | FP8/INT4 적용 시 처리량은 증가하나 도메인 품질 저하 가능 | **MLPerf 정확도 기준(예: 99% of FP16)**과 사내 골든셋 회귀평가를 SLA로 고정 |
| **Decode 메모리 병목으로 GPU 저활용** | Prefill과 Decode가 동일 GPU에 혼재해 상호 간섭 | **Disaggregated Prefill/Decode** 분리 서빙, **PagedAttention·TurboQuant** |
| **벤치마크 체리피킹(합성 부하)** | 고정 짧은 프롬프트·Batch 크기 조작으로 실서비스 성능 왜곡 | 실제 트래픽 입력/출력 토큰 분포(p50/p95/p99) 재현 **BMT** 및 Goodput 기준 평가 |
| **고밀도 AI 랙 전력·수자원 급증** | 랙당 40~100kW+로 공랭 한계 도달, 물 사용량 급증 | **액침/직접수냉(DLC)** 도입, `PUE·WUE + tokens/J` 공동 KPI 계약 |

## 6. 답안 차별화 포인트

- **피크 Throughput이 아닌 `Goodput` 기준 용량 산정**: 100% 최대 부하 시 p99 지연이 폭증해 실서비스 불가하므로, 반드시 **SLO(TTFT/TPOT) 만족 구간 내 최대 Goodput과 실가동률(Utilization)**을 `$/1M tokens` 분모에 넣어야 현실 TCO가 나온다.
- **시설(PUE/WUE) vs 시스템(tokens/s/W) 경계 명확화**: 수험생이 자주 혼동하는 데이터센터 시설 효율과 칩/서버 연산 효율을 공식으로 명확히 분리한다.
- **Roofline 모델의 정량 의사결정**: "긴 문서 요약·RAG = Prefill(연산형) → FP8/Tensor Core", "장문 챗봇 생성 = Decode(메모리형) → HBM 대역폭·NPU/SRAM 가속"으로 하드웨어 선택을 연결한다.

## 7. 결론

AI 추론 인프라 선정은 단순 TFLOPS 경쟁이 아니라 **MLPerf 표준·Roofline 병목 진단·SLO 기반 Goodput·실가동률 반영 `$/1M tokens` TCO·시설/시스템 친환경 효율(PUE/WUE·tokens/J)**을 통합 평가하는 공학적 의사결정이다. 실제 서비스 분포에 맞춘 BMT와 지속적 비용·품질 관측 체계(FinOps + LLMOps)를 구축해야 투자 대비 최대 효용을 확보할 수 있다.

## 연계 서브노트

- [AI 추론 인프라 벤치마크 평가지표]({{< relref "/docs/subnotes/07_SystemEvaluation/ai-inference-benchmark" >}})
- [LLM 경량화(sLLM·양자화), 추론 성능 지표(TTFT·TPOT) 및 Paged Attention]({{< relref "/docs/subnotes/08_EmergingTech/llm-lightweight-inference-performance" >}})
- [AI 학습 하드웨어 (GPU·TPU) 및 멀티 GPU 분산학습]({{< relref "/docs/subnotes/08_EmergingTech/ai-hardware-gpu-tpu-multigpu" >}})
