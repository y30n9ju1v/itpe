---
title: "시계열 분석: 정상성과 AR·MA·ARIMA"
date: 2026-07-12T15:35:09+09:00
tags: ["데이터처리", "데이터마이닝", "시계열분석", "ARIMA", "정상성", "서브노트"]
draft: false
past_exam_refs: ["PEIM 138회 (ar-ma-model)", "PEIM 139회 (time-series-deep-learning)", "PEIM 140회 (time-series-anomaly-detection)"]
core_topic_refs: ["stat/topic9-6"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 시계열 분석: 정상성과 AR·MA·ARIMA 서브노트

> **두음 머리에 박기 🧠**
> - **A·M·A** (시계열 3대 모형: **A**R(자기회귀), **M**A(이동평균), **A**RIMA(자기회귀누적이동평균))
> - **추·계·순·불** (시계열 분해 4대 요인: **추**세, **계**절, **순**환, **불**규칙)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **시계열 분석 (Time Series Analysis: AR, MA, ARIMA)** |
| **정의** | 연도·분기·월별 등 시간 순서로 관측된 자료를 정상성(Stationary) 가정 하에 분석해 미래를 예측하는 통계 기법이다. AR·MA·ARIMA 모형을 활용해 추세·계절·순환·불규칙 요인을 분해하고 모델링한다. |
| **키워드** | 정상성(Stationary), AR(자기회귀), MA(이동평균), ARIMA(p,d,q), 차분, 시계열 분해 |
| **개념도** | `[AR(p) + MA(q)] → [ARMA(p,q)] ──(d회 차분: 정상화)──▶ [ARIMA(p,d,q)]`<br>`[시계열 분해] Y_t = 추세(T) + 계절(S) + 순환(C) + 불규칙(I)` |
| **구성요소** | 1. **정상성(Stationary)**: 평균 일정·분산 시점 무관·공분산 시차 의존(비정상 시 차분으로 정상화)<br>2. **AR(p) / MA(q)**: $Z_t=\phi_1 Z_{t-1}+...+\phi_p Z_{t-p}+a_t$ (과거 관측값) / $Z_t=a_t-\theta_1 a_{t-1}-...-\theta_q a_{t-q}$ (과거 백색잡음, Box-Jenkins 부호 규약)<br>3. **ARIMA(p,d,q)**: AR차수($p$)·차분횟수($d$)·MA차수($q$) 결합 모형<br>4. **시계열 분해 4요인(추·계·순·불)**: 추세(장기방향)·계절(고정주기)·순환(비고정주기)·불규칙(잔차) |
| **비교** | **AR 모형 (자기회귀)**<br>- 과거 관측값($Z_{t-k}$)의 선형결합, 정상성 가정 필수<br><br>**MA 모형 (이동평균)**<br>- 과거 백색잡음(오차항)의 선형결합, 유한 결합으로 항상 정상성 만족 |
| **차별화** | 1. **[실무 패턴] ACF/PACF 차수 식별**: ADF 검정으로 정상성 확인 후 차분($d$) 결정, ACF·PACF 절단 패턴으로 AR($p$)·MA($q$) 차수 체계적 식별<br>2. **[확장 제언] 딥러닝·Prophet 대안**: 비선형·장기 의존성·다변량 시계열은 ARIMA 한계 → Prophet, LSTM·Transformer 기반 예측으로 확장 |
