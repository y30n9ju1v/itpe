---
title: "시스템평가 앵커노트"
weight: 7
tags: ["앵커노트", "시스템평가", "백지훈련", "1교시"]
draft: false
---

# 시스템평가 — 3줄 앵커노트 (7개)

> **분포**: **A급 2개** · B급 3개 · C급 2개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 (1줄) ② 구성도 (네모 3개) ③ 키워드 (3개)**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(두음과 상세 답안은 링노트·서브노트 참고)*

## A급 — 매일 2분 착화 (최우선) (2개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] AI 추론 인프라 벤치마크 평가지표</strong></summary>

- **1. 정의 (1줄)**: AI 가속기와 서버가 실제 추론 워크로드에서 달성하는 처리량·지연시간·정확도·전력효율을 표준화된 방식으로 측정하는 지표 체계로, 벤더 간 객관적 비교와 인프라 투자 판단의 근거다.
- **2. 구성도 (네모 3개)**: `[GPU/NPU/ASIC + 서버]  →  [처리량·지연·정확도·시스템 전력]  →  [E2E 플랫폼]`
- **3. 키워드 (3개)**: `MLPerf Inference` · `Server/Offline` · `TTFT/TPOT`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/ai-inference-benchmark" >}})

</details>

<details>
<summary><strong>02. [A] IEEE 표준과 IEC 국제표준 비교</strong></summary>

- **1. 정의 (1줄)**: IEEE와 IEC는 정보통신·전기전자 분야 양대 국제표준 기구로, IEEE는 네트워크·컴퓨팅·SW공학 표준을, IEC는 전기·전자기기 안전성과 산업제어·에너지 상호운용성 표준을 주도한다.
- **2. 구성도 (네모 3개)**: `[IEEE]  ↔  [IEC]  →  [비교축: 범위]`
- **3. 키워드 (3개)**: `IEEE 802.x/1588/730` · `IEC 62443/61508/61850` · `ISO/IEC JTC1`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/ieee-iec-standards-comparison" >}})

</details>

## B급 — 주 2~3회 확장 (3개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>03. [B] IOPS와 Throughput (시스템 성능평가 지표)</strong></summary>

- **1. 정의 (1줄)**: IOPS는 초당 입출력 연산 횟수를, Throughput은 초당 전송 데이터량(MB/s·GB/s)을 뜻하는 스토리지·시스템 성능 평가의 핵심 지표이다.
- **2. 구성도 (네모 3개)**: `[소규모 랜덤I/O]  ↔  [대규모 순차I/O]  →  [비교축: 지표·워크로드]`
- **3. 키워드 (3개)**: `Block Size` · `Queue Depth` · `Random/Sequential I/O`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/iops-throughput" >}})

</details>

<details>
<summary><strong>04. [B] 소프트웨어 신뢰성 및 가동율 평가</strong></summary>

- **1. 정의 (1줄)**: 시스템이 오작동 없이 연속 동작하는 성질인 신뢰도와, 장애 시 신속 복구되어 정상 가동되는 비율인 가용성($A = MTTF / (MTTF + MTTR) = MTTF / MTBF$)을 정량 평가하며 직렬·병렬 구성의 가동률을 산출하는 기법이다.
- **2. 구성도 (네모 3개)**: `[고장·복구 시간]  →  [MTTF·MTTR·MTBF·가용도]  →  [직렬·병렬 신뢰성 설계]`
- **3. 키워드 (3개)**: `MTBF` · `MTTF` · `MTTR`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/system-availability" >}})

</details>

<details>
<summary><strong>05. [B] 전자정부 정보시스템 성과 측정지표</strong></summary>

- **1. 정의 (1줄)**: 「전자정부법」과 「전자정부 성과관리 지침」에 근거해 공공기관 정보화사업의 효과를 정량·정성적으로 평가하는 지표 체계이다.
- **2. 구성도 (네모 3개)**: `[정보화사업 목표·비용]  →  [효과성·효율성·운영지표]  →  [평가·개선·예산 환류]`
- **3. 키워드 (3개)**: `BSC 4관점` · `운영성과평가 지침(업무적합성/운영효율성)` · `4분면 포트폴리오 분석`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/e-government-performance-metrics" >}})

</details>

## C급 — 시험 직전 확인 (2개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>06. [C] 시스템 응답 성능 분석 모델</strong></summary>

- **1. 정의 (1줄)**: 리틀의 법칙(L=λW)은 대기행렬 시스템의 평균 작업 수와 응답시간의 관계를 수치화한 법칙이다.
- **2. 구성도 (네모 3개)**: `[부하·병렬화 조건]  →  [Little L=λW / Amdahl 가속비]  →  [용량·성능 한계 예측]`
- **3. 키워드 (3개)**: `Little's Law` · `Amdahl's Law (병렬화 한계)` · `Gustafson's Law`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/littles-amdahl-law" >}})

</details>

<details>
<summary><strong>07. [C] 하드웨어 벤치마크 테스트(BMT) 및 도입검증 절차</strong></summary>

- **1. 정의 (1줄)**: 규모산정(Sizing)으로 도출한 HW 요구사양을 바탕으로, 도입 전 이종 장비의 성능과 기능을 계측해 정량 비교·검증하는 절차가 BMT이다.
- **2. 구성도 (네모 3개)**: `[도입 검증 수렴 모델]  →  [경쟁사 장비 PoC 검증]  →  [최적 장비 확정 및 조달 발주]`
- **3. 키워드 (3개)**: `tpmC / SPECint` · `BMT vs PoC` · `리소스 간섭 (Noisy Neighbor)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/hw-sizing-benchmark" >}})

</details>
