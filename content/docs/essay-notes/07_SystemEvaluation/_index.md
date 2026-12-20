---
bookCollapseSection: true
title: "시스템평가"
---

| 중요도 | 논술 주제 | 핵심 질문 |
| :---: | :--- | :--- |
| B | [AI 추론 벤치마크·TCO]({{< relref "/docs/essay-notes/07_SystemEvaluation/ai-inference-tco-benchmark" >}}) | MLPerf Inference 표준 시나리오, Roofline 모델 기반 LLM Prefill/Decode 병목 분석, Goodput·SLO Attainment, `$/1M tokens` TCO 산출식 및 전력·물 효율 지표(PUE/WUE: 시설 vs 시스템 구분)를 통합하여 AI 추론 인프라 평가·선정 체계를 설계하라. |
| A | [가용성·신뢰성·회복탄력성]({{< relref "/docs/essay-notes/07_SystemEvaluation/availability-reliability-resilience" >}}) | 가용성·신뢰성 핵심 공식(MTBF·MTTF·MTTR, 직렬/병렬 가용도), Nines별 연간 다운타임(99.9%~99.999%), 재해복구 지표(RPO/RTO/WRT/MTD)와 DR 4유형(Mirror/Hot/Warm/Cold), 카오스 엔지니어링 기반 회복탄력성 검증 체계를 설계하라. |
| B | [HW 사이징·벤치마크·용량관리]({{< relref "/docs/essay-notes/07_SystemEvaluation/hw-sizing-benchmark-capacity" >}}) | TTA/NIA 정보시스템 하드웨어 규모산정 지침 공식(보정계수·여유율 `×(1+여유율)`), 주요 벤치마크(tpmC·TPC-C/H·SPECrate/SPECspeed 2017), BMT 공정성 확보 절차 및 부하 테스트 4종(Load/Stress/Spike/Soak)을 통합하여 객관적 용량관리 체계를 논하라. |
| A | [성능 법칙·대기행렬·병목분석]({{< relref "/docs/essay-notes/07_SystemEvaluation/performance-laws-queuing" >}}) | 시스템 성능 분석 5대 법칙(Little's Law, Amdahl, Gustafson, USL, M/M/1 대기행렬)과 스토리지 성능 관계식(IOPS·Latency·QD·Block Size·Throughput)을 수식과 수치 계산 예제로 전개하고, 실무 병목 제거 아키텍처를 설계하라. |
