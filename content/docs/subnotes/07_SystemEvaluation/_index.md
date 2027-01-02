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
| 3 | B | [IOPS와 Throughput (시스템 성능평가 지표)]({{< relref "/docs/subnotes/07_SystemEvaluation/iops-throughput" >}}) | IOPS는 초당 완료한 입출력 연산 수이고 처리량은 단위 시간에 전송한 데이터량이다. 같은 측정 구간에서 완료한 요청의 평균 크기를 IOPS에 곱하면 초당 전송 바이트를 구할 수 있다. |
| 4 | B | [소프트웨어 신뢰성 및 가용성 평가]({{< relref "/docs/subnotes/07_SystemEvaluation/system-availability" >}}) | 신뢰성은 주어진 조건과 시간 동안 고장 없이 동작할 확률이고, 시간 가용성은 측정 대상 시간 중 실제 사용할 수 있었던 시간의 비율이다. 복구 가능한 시스템은 평균 가동·복구 구간으로 장기 가용성을 추정한다. |
| 5 | B | [전자정부 정보시스템 성과 측정지표]({{< relref "/docs/subnotes/07_SystemEvaluation/e-government-performance-metrics" >}}) | 「전자정부법」과 「**전자정부 성과관리 지침**」에 근거해 공공기관 정보화사업의 효과를 정량·정성적으로 평가하는 지표 체계이다. 투자 대비 효과(ROI)를 측정하여 사업의 지속·개선·종료 여부를 결정하는 근거로 활용한다. |
| 6 | C | [시스템 응답 성능 분석 모델]({{< relref "/docs/subnotes/07_SystemEvaluation/littles-amdahl-law" >}}) | 리틀의 법칙은 안정된 시스템에서 평균 체류 건수를 유입률과 평균 체류시간의 곱으로 나타낸다. 암달과 구스타프슨은 각각 작업 크기를 고정할 때와 병렬 자원에 맞춰 작업량을 늘릴 때의 가속비를 설명한다. |
| 7 | C | [하드웨어 벤치마크 테스트(BMT) 및 도입검증 절차]({{< relref "/docs/subnotes/07_SystemEvaluation/hw-sizing-benchmark" >}}) | 규모산정(Sizing)으로 도출한 HW 요구사양을 바탕으로, 도입 전 이종 장비의 성능과 기능을 계측해 정량 비교·검증하는 절차가 BMT이다. 아울러 신기술의 도입 타당성을 사전에 확인하는 절차를 PoC라 한다. |
