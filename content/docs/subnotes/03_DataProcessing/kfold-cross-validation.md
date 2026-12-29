---
title: "k-fold 교차검증과 머신러닝 모델 평가 절차"
date: 2026-07-12T18:15:41+09:00
tags: ["자료처리", "머신러닝", "교차검증", "k-fold", "모델평가", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: ["algo/topic17-1"]
source_status: "핵토 기반"
priority: "B"
verified_at: "2026-12-13"
weight: 2
---

# [B] k-fold 교차검증과 머신러닝 모델 평가 절차 서브노트

> **두음 머리에 박기 🧠**
> - **S·L·T** (k-fold 변형 기법 3종: **S**tratified k-fold, **L**eave-One-Out, **T**ime Series Split)
> - **학·검·테** (데이터 분할 3단계: **학**습셋(Train)으로 학습, **검**증셋(Validation)으로 튜닝, **테**스트셋(Test)으로 최종 1회 평가)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **k-fold 교차검증(Cross Validation) 및 머신러닝 모델 평가방법** |
| **정의** | 전체 데이터를 k개 폴드로 나누어 각 폴드를 1회씩 검증셋, 나머지를 학습셋으로 k번 반복 평가해 일반화 성능을 안정적으로 추정하는 기법이다. 회귀(MAE·RMSE·R²) 및 분류(F1·ROC-AUC) 지표와 결합한다. |
| **키워드** | k-fold, Stratified k-fold, Leave-One-Out, Time Series Split, Train/Validation/Test, MAE/RMSE/R² |
| **개념도** | 전체 데이터를 5개 Fold로 분할(k=5)<br>`Round1: [검증][학습][학습][학습][학습]`<br>`Round2: [학습][검증][학습][학습][학습]`<br>`Round3: [학습][학습][검증][학습][학습]`<br>`Round4: [학습][학습][학습][검증][학습]`<br>`Round5: [학습][학습][학습][학습][검증]`<br>→ 5회 평가 결과의 평균/표준편차로 최종 성능 산정<br><br>`[전체 데이터]` ├ Train Set(k-fold로 하이퍼파라미터 튜닝) ├ Validation Set(모델 선택/튜닝) └ Test Set(최종 1회만 사용) |
| **구성요소** | 1. **k-fold 목적**: Sampling Bias 성능편차 최소화, 전체 데이터 학습·검증 모두 활용(소량 데이터에 유용)<br>2. **단점**: k번 반복학습 → 계산비용 증가<br>3. **변형기법**: Stratified k-fold(클래스비율 원본유지, 불균형에 유리), Leave-One-Out(k=N), Time Series Split(시간순서 보존, Walk-Forward)<br>4. **회귀 평가지표**: MAE(오차 절댓값평균, 이상치 둔감), MSE/RMSE(오차 제곱평균, 큰오차 페널티), R²(설명 분산비율)<br>5. **테스트셋 원칙**: 튜닝 과정 미사용, 최종모델 선정 후 단 1회만 사용(데이터 누수 방지) |
| **비교** | **일반 k-fold**<br>- 데이터 무작위 k등분<br>- 클래스균형·정형데이터에 적합<br><br>**Stratified k-fold**<br>- 각 폴드 클래스비율 원본과 동일 유지<br>- 불균형 데이터도 안정적 평가<br><br>**Time Series Split(Walk-Forward Validation)**<br>- 시간순서 보존 → 과거→미래 방향 학습·검증 분할<br>- 일반 k-fold 시계열 적용 시 미래데이터 혼입(누수) 방지 |
| **차별화** | **모델 검증 신뢰성 확보 실무 전략**<br>1. **[일반적 실무 패턴] 소량 데이터 대응**: 부족 시 k-fold(특히 LOO)로 데이터 전량 활용, 계산비용 감안 k값(보통 5~10) 적절 설정<br>2. **[일반적 실무 패턴] 시계열 예외 처리**: 일반 k-fold 적용 시 미래정보 유입(누수) → 반드시 Time Series Split(전진검증) 채택<br>3. **[일반적 실무 패턴] 평가지표-비즈니스 비용 연계**: 클래스 불균형 시 정확도 착시 회피 → 비용기준 Precision/Recall/F1/PR-AUC 채택, 배포전 Test Set 단 1회 검증 |
