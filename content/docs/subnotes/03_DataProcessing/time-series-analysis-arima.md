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
---

# 시계열 분석: 정상성과 AR·MA·ARIMA 서브노트

> **두음 머리에 박기 🧠**
> - **A·M·A** (시계열 3대 모형: **A**R(자기회귀), **M**A(이동평균), **A**RIMA(자기회귀누적이동평균))
> - **추·계·순·불** (시계열 분해 4대 요인: **추**세, **계**절, **순**환, **불**규칙)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **시계열 분석 (Time Series Analysis: AR, MA, ARIMA)** |
| **정의** | 연도·분기·월별 등 시간 순서로 관측된 자료를 정상성(Stationary) 가정 하에 분석해 미래를 예측하는 통계 기법이다. AR·MA·ARIMA 모형을 활용해 추세·계절·순환·불규칙 요인을 분해하고 모델링한다. |
| **키워드** | 정상성(Stationary), AR(자기회귀), MA(이동평균), ARIMA(p,d,q), 차분, 시계열 분해 |
| **개념도** | `AR(p) 모형` ┐<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├▶`ARMA(p,q) 모형` ─차분─▶`ARIMA(p,d,q) 모형`<br>`MA(q) 모형` ┘ |
| **구성요소** | 1. **정상성(Stationary)**: 평균일정·분산 시점무관·공분산 시차의존 조건, 시계열분석 전제<br>2. **AR 모형(Auto-Regressive)**: Zt=φ₁Zt-1+...+φpZt-p+at, 현시점자료를 p시점전 과거자료로 설명<br>3. **MA 모형(Moving Average)**: Zt=at-θ₁at-1-...-θqat-q, 유한개 백색잡음 선형결합 → 항상 정상성 만족 *(※ 부호 규약: `-θ` Box-Jenkins/SAS 표기 vs `+θ` R/statsmodels 표기 — 계수 부호만 반대)*<br>4. **ARIMA 모형**: ARMA(p,q) d번 차분 → 정상화, p=AR차수·d=차분횟수·q=MA차수<br>5. **시계열 분해 4요인**: 추세(Trend, 선형/지수형)·계절(Seasonal, 고정주기)·순환(Cyclical, 불규칙주기)·불규칙(Irregular, 잔차) |
| **비교** | **AR 모형**<br>- 과거 관측값(Zt-k)의 선형결합으로 현재값 설명<br>- 정상성 가정 필요<br><br>**MA 모형**<br>- 과거 백색잡음(오차항)의 선형결합으로 현재값 설명<br>- 항상 정상성 만족, 별도 정상성 가정 불필요 |
| **차별화** | **시계열 분석 실무 적용 전략** <br>1. **[일반적 실무 패턴] 모형 선택 절차**: ACF/PACF 그래프로 AR·MA 차수 식별, 정상성 미충족 시 차분(Differencing)으로 ARIMA(p,d,q) 정합<br>2. **[일반적 실무 패턴] 비즈니스 예측 적용**: 분기/반기/연간 지표예측, 주간/월간 트렌드리뷰에 ARIMA 활용 → 의사결정 지원<br>3. **[특정 제품 구현] 딥러닝 대체 기법**: 비선형·장기의존성 강한 데이터 → Facebook Prophet, LSTM 등 딥러닝 시계열예측이 ARIMA 대안으로 부상 |
