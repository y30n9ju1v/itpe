---
title: "시스템평가 앵커노트"
weight: 7
tags: ["앵커노트", "시스템평가", "백지훈련", "1교시"]
draft: false
---

# 시스템평가 — 3줄 앵커노트 (7개)

> **분포**: **A급 2개** · B급 3개 · C급 2개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 3어절(목적·수단·유형) ② 구성도(네모 3개) ③ 키워드 3개**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(완성형 정의 문장과 두음은 링노트에서 반복 암기)*

## A급 — 매일 2분 착화 (최우선) (2개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] AI 추론 인프라 벤치마크 평가지표</strong></summary>

- **1. 정의 3어절**: `목적: E2E AI 플랫폼` · `수단: 처리량·지연시간·전력효율을 표준화된 방식` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[추론 시스템 벤치마크]  →  [처리량·지연·정확도 기준·시스템 전력]  →  [E2E AI 플랫폼]`
- **3. 키워드 (3개)**: `MLPerf Inference` · `Server/Offline` · `TTFT/TPOT`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/ai-inference-benchmark" >}})

</details>

<details>
<summary><strong>02. [A] IEEE 표준과 IEC 국제표준 비교</strong></summary>

- **1. 정의 3어절**: `목적: 정보통신 및 전기` · `수단: IEEE 802.x·IEC 62443` · `유형: 표준`
- **2. 구성도 (네모 3개)**: `[IEEE]  ↔  [IEC]  →  [비교축: 성격·회원·범위]`
- **3. 키워드 (3개)**: `IEEE 802.x/1588/730` · `IEC 62443/61508/61850` · `ISO/IEC JTC1`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/ieee-iec-standards-comparison" >}})

</details>

## B급 — 주 2~3회 확장 (3개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>03. [B] IOPS와 Throughput (시스템 성능평가 지표)</strong></summary>

- **1. 정의 3어절**: `목적: 스토리지 랜덤 I/O 응답성과 순차 대용량 전송 성능 정량 평가` · `수단: IOPS(초당 I/O 횟수) × Block Size = Throughput(MB/s)` · `유형: 성능지표`
- **2. 구성도 (네모 3개)**: `[소규모 랜덤I/O]  ↔  [대규모 순차I/O]  →  [비교축: 지표·워크로드]`
- **3. 키워드 (3개)**: `Block Size` · `Queue Depth` · `Random/Sequential I/O`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/iops-throughput" >}})

</details>

<details>
<summary><strong>04. [B] 소프트웨어 신뢰성 및 가동율 평가</strong></summary>

- **1. 정의 3어절**: `목적: 직렬·병렬 구성의 가동률 산출` · `수단: MTBF·MTTF` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[고장·복구 시간]  →  [MTTF·MTTR·MTBF·가용도]  →  [직렬·병렬 신뢰성 설계]`
- **3. 키워드 (3개)**: `MTBF` · `MTTF` · `MTTR`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/system-availability" >}})

</details>

<details>
<summary><strong>05. [B] 전자정부 정보시스템 성과 측정지표</strong></summary>

- **1. 정의 3어절**: `목적: 평가·개선·예산 환류` · `수단: 정보화사업의 효과를 정량·정성적` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[정보화사업 목표·비용]  →  [효과성·효율성·운영지표]  →  [평가·개선·예산 환류]`
- **3. 키워드 (3개)**: `BSC 4관점` · `운영성과평가 지침(업무적합성/운영효율성)` · `4분면 포트폴리오 분석`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/e-government-performance-metrics" >}})

</details>

## C급 — 시험 직전 확인 (2개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>06. [C] 시스템 응답 성능 분석 모델</strong></summary>

- **1. 정의 3어절**: `목적: 용량·성능 한계 예측` · `수단: Little's Law` · `유형: 법칙`
- **2. 구성도 (네모 3개)**: `[부하·병렬화 조건]  →  [Little L=λW / Amdahl 가속비]  →  [용량·성능 한계 예측]`
- **3. 키워드 (3개)**: `Little's Law` · `Amdahl's Law (병렬화 한계)` · `Gustafson's Law`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/littles-amdahl-law" >}})

</details>

<details>
<summary><strong>07. [C] 하드웨어 벤치마크 테스트(BMT) 및 도입검증 절차</strong></summary>

- **1. 정의 3어절**: `목적: 장비의 성능과 기능 계측` · `수단: 규모산정으로 도출한 HW 요구사양` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[도입 검증 수렴 모델]  →  [경쟁사 장비 PoC 검증]  →  [최적 장비 확정 및 조달 발주]`
- **3. 키워드 (3개)**: `tpmC / SPECint` · `BMT vs PoC` · `리소스 간섭 (Noisy Neighbor)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/hw-sizing-benchmark" >}})

</details>
