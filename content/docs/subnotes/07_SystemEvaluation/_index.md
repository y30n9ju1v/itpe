---
bookCollapseSection: true
title: "시스템평가"
---

# 시스템평가 서브노트 (7개)

> **분포**: **A급 2개** · B급 3개 · C급 2개 *(A급 우선 정렬)*

| 번호 | 등급 | 토픽명 | 정의 |
| :---: | :---: | :--- | :--- |
| 1 | **A** | [AI 추론 인프라 벤치마크 평가지표]({{< relref "/docs/subnotes/07_SystemEvaluation/ai-inference-benchmark" >}}) | AI 가속기와 서버가 실제 추론 워크로드에서 달성하는 처리량·지연시간·정확도·전력효율을 표준화된 방식으로 측정하는 지표 체계로, 벤더 간 객관적 비교와 인프라 투자 판단의 근거다. |
| 2 | **A** | [IEEE 표준과 IEC 국제표준 비교]({{< relref "/docs/subnotes/07_SystemEvaluation/ieee-iec-standards-comparison" >}}) | IEEE와 IEC는 정보통신·전기전자 분야 양대 국제표준 기구로, IEEE는 네트워크·컴퓨팅·SW공학 표준을, IEC는 전기·전자기기 안전성과 산업제어·에너지 상호운용성 표준을 주도한다. |
| 3 | B | [IOPS와 Throughput (시스템 성능평가 지표)]({{< relref "/docs/subnotes/07_SystemEvaluation/iops-throughput" >}}) | IOPS는 초당 입출력 연산 횟수를, Throughput은 초당 전송 데이터량(MB/s·GB/s)을 뜻하는 스토리지·시스템 성능 평가의 핵심 지표이다. 랜덤·순차 등 워크로드 특성에 따라 상호보완적으로 활용한다. |
| 4 | B | [소프트웨어 신뢰성 및 가동율 평가]({{< relref "/docs/subnotes/07_SystemEvaluation/system-availability" >}}) | 시스템이 오작동 없이 연속 동작하는 성질인 신뢰도와, 장애 시 신속 복구되어 정상 가동되는 비율인 가용성($A = MTTF / (MTTF + MTTR) = MTTF / MTBF$)을 정량 평가하며 직렬·병렬 구성의 가동률을 산출하는 기법이다. |
| 5 | B | [전자정부 정보시스템 성과 측정지표]({{< relref "/docs/subnotes/07_SystemEvaluation/e-government-performance-metrics" >}}) | 「전자정부법」과 「**전자정부 성과관리 지침**」에 근거해 공공기관 정보화사업의 효과를 정량·정성적으로 평가하는 지표 체계이다. 투자 대비 효과(ROI)를 측정하여 사업의 지속·개선·종료 여부를 결정하는 근거로 활용한다. |
| 6 | C | [시스템 응답 성능 분석 모델]({{< relref "/docs/subnotes/07_SystemEvaluation/littles-amdahl-law" >}}) | 리틀의 법칙(L=λW)은 대기행렬 시스템의 평균 작업 수와 응답시간의 관계를 수치화한 법칙이다. 암달의 법칙과 구스타프슨의 법칙은 병렬 컴퓨팅에서 직렬 구간에 따른 가속 한계와 확장성을 분석하는 성능 모델이다. |
| 7 | C | [하드웨어 벤치마크 테스트(BMT) 및 도입검증 절차]({{< relref "/docs/subnotes/07_SystemEvaluation/hw-sizing-benchmark" >}}) | 규모산정(Sizing)으로 도출한 HW 요구사양을 바탕으로, 도입 전 이종 장비의 성능과 기능을 계측해 정량 비교·검증하는 절차가 BMT이다. 아울러 신기술의 도입 타당성을 사전에 확인하는 절차를 PoC라 한다. |
