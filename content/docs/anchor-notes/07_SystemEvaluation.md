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

<details id="07_SystemEvaluation_ai-inference-benchmark">
<summary><strong>01. [A] AI 추론 인프라 벤치마크 평가지표</strong></summary>

- **1. 정의 (1줄)**: AI 추론 벤치마크는 같은 시나리오와 품질 기준에서 처리량과 지연을 비교하며 전력 실측이 있으면 에너지 효율도 평가한다.
- **2. 구성도 (네모 3개)**: `[모델·부하·품질 기준 고정] → [지연·처리량 측정] → [목표 충족 여부·비용 비교]`
- **3. 키워드 (3개)**: `MLPerf Inference` · `Server/Offline` · `TTFT/TPOT`
- **관련 교재**: {{< book-chapter "07_SystemEvaluation" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/ai-inference-benchmark" >}})

</details>

<details id="07_SystemEvaluation_ieee-iec-standards-comparison">
<summary><strong>02. [A] IEEE 표준과 IEC 국제표준 비교</strong></summary>

- **1. 정의 (1줄)**: IEEE는 네트워크·컴퓨팅 등의 표준을, IEC는 전기·전자·관련 기술의 국제표준을 개발한다.
- **2. 구성도 (네모 3개)**: `[IEEE]  ↔  [IEC]  →  [비교축: 범위]`
- **3. 키워드 (3개)**: `IEEE 802.x/1588/730` · `IEC 62443/61508/61850` · `ISO/IEC JTC1`
- **관련 교재**: {{< book-chapter "07_SystemEvaluation" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/ieee-iec-standards-comparison" >}})

</details>

## B급 — 주 2~3회 확장 (3개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details id="07_SystemEvaluation_iops-throughput">
<summary><strong>03. [B] IOPS와 Throughput (시스템 성능평가 지표)</strong></summary>

- **1. 정의 (1줄)**: IOPS는 초당 완료한 입출력 횟수이고, 같은 구간의 처리량은 IOPS에 요청당 평균 전송량을 곱한 값이다.
- **2. 구성도 (네모 3개)**: `[완료 건수/초] × [평균 바이트/건] → [처리량 B/s]`
- **3. 키워드 (3개)**: `IOPS` · `평균 I/O 크기` · `MB/s와 MiB/s`
- **관련 교재**: {{< book-chapter "07_SystemEvaluation" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/iops-throughput" >}})

</details>

<details id="07_SystemEvaluation_system-availability">
<summary><strong>04. [B] 소프트웨어 신뢰성 및 가용성 평가</strong></summary>

- **1. 정의 (1줄)**: 신뢰성은 일정 기간 고장 없이 동작할 확률이고, 시간 가용성은 측정 대상 시간 중 서비스를 사용할 수 있었던 비율이다.
- **2. 구성도 (네모 3개)**: `[MTBF: 순가동시간/고장 수] + [MTTR: 평균 복구시간] → [가용성 추정 MTBF/(MTBF+MTTR)]`
- **3. 키워드 (3개)**: `무고장 확률` · `평균 가동 구간` · `평균 복구 구간`
- **관련 교재**: {{< book-chapter "07_SystemEvaluation" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/system-availability" >}})

</details>

<details id="07_SystemEvaluation_e-government-performance-metrics">
<summary><strong>05. [B] 전자정부 정보시스템 성과 측정지표</strong></summary>

- **1. 정의 (1줄)**: 「전자정부법」과 「전자정부 성과관리 지침」에 근거해 공공기관 정보화사업의 효과를 정량·정성적으로 평가하는 지표 체계이다.
- **2. 구성도 (네모 3개)**: `[정보화사업 목표·비용]  →  [효과성·효율성·운영지표]  →  [평가·개선·예산 환류]`
- **3. 키워드 (3개)**: `BSC 4관점` · `운영성과평가 지침(업무적합성/운영효율성)` · `4분면 포트폴리오 분석`
- **관련 교재**: {{< book-chapter "07_SystemEvaluation" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/e-government-performance-metrics" >}})

</details>

## C급 — 시험 직전 확인 (2개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details id="07_SystemEvaluation_littles-amdahl-law">
<summary><strong>06. [C] 시스템 응답 성능 분석 모델</strong></summary>

- **1. 정의 (1줄)**: 리틀의 법칙은 안정된 시스템의 평균 체류 건수를 설명하고, 암달과 구스타프슨의 법칙은 각각 고정 작업량과 확장 작업량의 병렬 가속을 설명한다.
- **2. 구성도 (네모 3개)**: `[평균 체류 수 L=λW] ｜ [암달: 작업량 고정] ↔ [구스타프슨: 시간 고정]`
- **3. 키워드 (3개)**: `Little's Law` · `Amdahl's Law (병렬화 한계)` · `Gustafson's Law`
- **관련 교재**: {{< book-chapter "07_SystemEvaluation" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/littles-amdahl-law" >}})

</details>

<details id="07_SystemEvaluation_hw-sizing-benchmark">
<summary><strong>07. [C] 하드웨어 벤치마크 테스트(BMT) 및 도입검증 절차</strong></summary>

- **1. 정의 (1줄)**: 규모산정(Sizing)으로 도출한 HW 요구사양을 바탕으로, 도입 전 이종 장비의 성능과 기능을 계측해 정량 비교·검증하는 절차가 BMT이다.
- **2. 구성도 (네모 3개)**: `[도입 검증 수렴 모델]  →  [경쟁사 장비 PoC 검증]  →  [최적 장비 확정 및 조달 발주]`
- **3. 키워드 (3개)**: `tpmC / SPECint` · `BMT vs PoC` · `리소스 간섭 (Noisy Neighbor)`
- **관련 교재**: {{< book-chapter "07_SystemEvaluation" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/07_SystemEvaluation/hw-sizing-benchmark" >}})

</details>
