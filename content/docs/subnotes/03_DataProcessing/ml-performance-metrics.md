---
title: "기계학습 성능평가 지표"
date: 2026-07-11T11:16:54+09:00
tags: ["자료처리", "데이터마이닝", "혼동행렬", "정밀도", "재현율", "ROC커브", "F1Score", "서브노트"]
draft: false
past_exam_refs: ["PEIM 134회 (ml-performance-metrics)", "PEIM 136회 (confusion-matrix-metrics)", "PEIM 135회 (pr-roc-curve)", "PECS 140회 (iops-throughput)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 기계학습 성능평가 지표 서브노트

> **두음 머리에 박기 🧠**
> - **정·재·에프·특** (분류 4대 지표: **정**밀도 Precision, **재**현율 Recall, **F**1-Score, **특**이도 Specificity)
> - **PR·불 / ROC·균** (곡선 선택: **PR** 곡선은 **불**균형 데이터, **ROC** 곡선(FPR vs TPR)은 **균**형 데이터)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **머신러닝 혼동행렬(Confusion Matrix) 및 분류 성능평가 지표** |
| **정의** | 분류 모델의 실제·예측값을 TP·FP·FN·TN으로 집계한 혼동행렬을 기반으로 정밀도·재현율·F1-Score와 ROC·PR 곡선을 산출해 평가·튜닝하는 기법이다. |
| **키워드** | 혼동행렬(TP/FP/FN/TN), 정밀도·재현율·F1, ROC-AUC, PR-AUC, 불균형 데이터 |
| **개념도** | `[혼동행렬] 실제 P: TP / FN | 실제 N: FP / TN`<br>`Precision=TP/(TP+FP), Recall=TP/(TP+FN), F1=2PR/(P+R)`<br>`ROC(FPR vs TPR) / PR(Recall vs Precision)` |
| **구성요소** | 1. **정확도(Accuracy)**: $(TP+TN)/(TP+FN+FP+TN)$ (불균형 시 왜곡)<br>2. **정밀도 / 재현율**: $TP/(TP+FP)$ (양성 예측 정확도) / $TP/(TP+FN)$ (실제 양성 탐지율)<br>3. **F1-Score**: 정밀도·재현율 조화평균 $2\frac{P \cdot R}{P+R}$<br>4. **ROC-AUC / PR-AUC**: ROC(FPR=1-특이도 vs TPR) vs PR(Recall vs Precision, TN 영향 없음) |
| **비교** | **정밀도 vs 재현율**<br>- 정밀도(스팸): FP 최소화(임계값↑) / 재현율(암진단·FDS): FN 최소화(임계값↓)<br><br>**ROC vs PR 곡선**<br>- ROC: 균형 데이터(TN 다수 시 과대평가) / PR: 불균형 데이터 신뢰도 높음 |
| **차별화** | 1. **[실무 패턴] 불균형 대응**: 양성 1% 미만 FDS는 PR-AUC 최적화 + SMOTE 오버샘플링·Tomek Links 언더샘플링 병행<br>2. **[답안 제언] Cost-Sensitive Learning**: FN(미탐)·FP(오탐) 비용 차이를 손실함수 가중치에 반영해 최적 임계값 튜닝 |
