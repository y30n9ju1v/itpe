---
title: "ML 생명주기·모델 검증·드리프트"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "MLOps", "CRISP-DM", "성능지표", "드리프트"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/03_DataProcessing/crisp-dm-semma", "/docs/subnotes/03_DataProcessing/ml-performance-metrics", "/docs/subnotes/03_DataProcessing/overfitting-underfitting", "/docs/subnotes/03_DataProcessing/kfold-cross-validation"]
---

# ML 생명주기·모델 검증·드리프트

> **출제 포인트**: CRISP-DM과 SEMMA 방법론, 혼동행렬 기반 분류·회귀 성능지표(PR-AUC·ROC-AUC 포함), 편향-분산 트레이드오프·K-Fold 검증, Feature Store 및 운영 중 드리프트(PSI·KS-test) 대응 체계를 설계하라.

## 1. 답안 개요

**정의**: ML 생명주기 관리는 비즈니스 문제 정의부터 데이터 준비·학습·교차검증·배포·모니터링·재학습까지 전체 과정을 표준 방법론(CRISP-DM)과 MLOps 자동화로 관리해 일관된 일반화 성능과 운영 신뢰성을 유지하는 체계이다.

**핵심 논지**: 학습 시점의 높은 정확도(Accuracy)만 맹신하면 클래스 불균형·과적합·데이터 누수 및 배포 후 드리프트로 즉시 성능이 붕괴하므로 `CRISP-DM 반복 주기 + Feature Store(학습-서빙 스큐 차단) + 과업별 정밀 지표(PR-AUC/F1/RMSE) + K-Fold 검증 + PSI/KS-test 기반 드리프트 감지·자동 재학습`의 MLOps 폐루프를 구축해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | ML 모델 성능 열화('Silent Decay'), 전 주기 검증·MLOps 필요성 | 0.4p |
| II. CRISP-DM vs SEMMA · 편향-분산 | 6단계 vs 5단계 비교, Bias-Variance Tradeoff, K-Fold 교차검증 | 0.8p |
| III. 성능지표 · Feature Store · 드리프트 | 혼동행렬(P/R/F1/ROC-AUC/PR-AUC)·회귀(RMSE/MAE/R²), 드리프트 3유형·PSI/KS-test | 0.9p |
| IV. 쟁점·개선방안 | 데이터 누수(Leakage), 학습-서빙 스큐, 불균형 데이터, 자동 재학습 및 KPI | 0.7p |
| V. 결론 | 모델 개발에서 지속 가능한 신뢰형 MLOps 운영으로의 전환 제언 | 0.2p |

## 3. 핵심 도식

```text
[CRISP-DM 6단계 반복]
 1.비즈니스 이해 ⇄ 2.데이터 이해 ──▶ 3.데이터 준비 ──▶ 4.모델링 ──▶ 5.평가 ──▶ 6.배포
                                          │                 │          │        │
                                  [Feature Store]     [K-Fold/정규화] [지표] [모니터링]
                                  오프라인(학습)       L1/L2·Dropout   PR-AUC  PSI/KS
                                  온라인(실시간)       Bias-Variance    RMSE   드리프트
                                          ▲                                     │
                                          └──────── [재학습 트리거 / Shadow] ◀──┘
```

## 4. 상세 전개

### 4.1 CRISP-DM vs SEMMA 및 분류·회귀 성능지표

| 구분 | CRISP-DM (표준·비즈니스 통합) | SEMMA (SAS·모델링 중심) |
| :--- | :--- | :--- |
| **단계 구성** | **6단계**: 비즈니스 이해→데이터 이해→데이터 준비→모델링→평가→배포 | **5단계**: Sample→Explore→Modify→Model→Assess |
| **강점 / 한계** | **비즈니스·배포 전 주기 포괄**(사실상 표준) | 모델링 탐색에 집중 / 비즈니스 이해·배포 단계 부재 |

| 구분 | 공식 / 정의 | 최적 적용 상황·주의점 |
| :--- | :--- | :--- |
| **Precision / Recall** | $P = \frac{TP}{TP+FP}$, $R = \frac{TP}{TP+FN}$ | 오탐 비용↑(스팸) = **Precision** / 미탐 비용↑(암·사기) = **Recall** |
| **F1-Score** | $2 \cdot \frac{P \cdot R}{P + R}$ | 불균형 클래스에서 Precision-Recall 조화평균 |
| **ROC-AUC vs PR-AUC** | FPR-TPR 면적 vs Recall-Precision 면적 | 극심한 클래스 불균형(예: 사기 0.1%)은 **PR-AUC 필수** *(ROC-AUC 과대평가)* |
| **RMSE / MAE / $R^2$** | $\sqrt{\frac{1}{n}\sum(y-\hat{y})^2}$ / $\frac{1}{n}\sum\|y-\hat{y}\|$ / 설명분산비 | 큰 오차 민감 = **RMSE** / 이상치 강건 = **MAE** / 설명력 = **$R^2$** |

### 4.2 편향-분산 트레이드오프 · 드리프트 3유형 · PSI / KS-test

- **총 기대 오차**: $\text{Error} = \text{Bias}^2 + \text{Variance} + \text{Irreducible Error}$
  - **과소적합(High Bias)**: 모델 단순 → 복잡도↑, 피처 추가.
  - **과적합(High Variance)**: 학습 데이터 잡음 암기 → **정규화(L1/L2), Dropout, Early Stopping, 앙상블, 데이터 증강, K-Fold 교차검증**(시계열은 TimeSeriesSplit, 불균형은 Stratified K-Fold).
- **드리프트(Drift) 3유형**: ① **Data/Covariate Drift**($P(X)$ 변화), ② **Concept Drift**($P(Y|X)$ 관계 변화 — 예: 금리 급변 후 고객 행동), ③ **Label Drift/Prior Shift**($P(Y)$ 변화).
- **드리프트 정량 탐지 지표**:
  - **PSI (Population Stability Index)**: $\sum (A_i - E_i)\ln(A_i / E_i)$ (`<0.1` 안정 / `0.1~0.25` 주의·조사 / **`≥0.25` 유의미한 드리프트·재학습**).
  - **KS-test (Kolmogorov-Smirnov)**: 두 누적분포함수(CDF) 간 최대 거리 $D = \sup_x |F_1(x) - F_2(x)|$ 검정(연속형 피처 분포 변화 탐지).

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **학습-서빙 스큐(Training-Serving Skew)** | 학습(Python/SQL 배치)과 서빙(실시간) 피처 로직 불일치 | **Feature Store**(Feast 등)로 단일 피처 정의, 오프라인/온라인 스토어 동기화 |
| **데이터 누수(Data Leakage)로 허수 성능** | 미래 정보·전체 스케일링을 분할 전 적용 | **Pipeline 내 분할 후 전처리**, 시계열 `TimeSeriesSplit`, 시간 기준 홀드아웃 검증 |
| **불균형 데이터에서 Accuracy 99% 착시** | 다수 클래스만 예측해도 정확도 극대화 | **PR-AUC·F1·Recall** 채택, Class Weight·SMOTE/언더샘플링(학습셋 내부만 적용) |
| **정답(Ground Truth) 지연으로 성능 추적 불가** | 대출 연체·이탈 등 레이블 확정 수개월 소요 | 레이블 전 선행 대리지표로 **입력 분포(PSI·KS-test)·예측 분포 드리프트** 감시 |
| **무조건적 자동 재학습으로 모델 퇴화** | 오염 데이터·계절성 이벤트가 즉시 반영 | **Shadow/Canary 평가 게이트**, Champion-Challenger 비교 통과 후 승격, 버전 롤백 |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: **CRISP-DM(6단계) vs SEMMA(5단계)**, 혼동행렬 기반 지표(**특히 불균형 환경에서 ROC-AUC 대신 PR-AUC**), **회귀(RMSE·MAE·R²)** 및 **PSI/KS-test** 정량 임계치를 정확히 제시한다.
- **일반적 실무 패턴**: 시계열에 일반 K-Fold를 쓰면 미래 누수가 발생하므로 **TimeSeriesSplit**, 불균형에는 **Stratified K-Fold**, 그리고 학습-서빙 일치성을 지키는 **Feature Store** 를 연결한다.
- **답안 제언**: 모델 배포를 프로젝트 종료로 보지 않고 **`드리프트 감지(PSI≥0.25) → 원인 분류(Data vs Concept) → Champion-Challenger 검증 → 자동 승격/롤백`** 의 지속적 학습(CT) 파이프라인을 제언한다.

## 7. 결론

머신러닝 시스템의 가치는 노트북 환경의 최고 점수가 아니라 변화하는 운영 환경에서 오랫동안 유지되는 신뢰성에서 나온다. CRISP-DM 기반 반복 절차, 과업에 맞는 정량 평가 지표와 교차검증, Feature Store 일관성 및 PSI·KS-test 기반 드리프트 폐루프를 통합해 안정적인 MLOps 역량을 확립해야 한다.

## 연계 서브노트

- [데이터마이닝 방법론: CRISP-DM과 SEMMA]({{< relref "/docs/subnotes/03_DataProcessing/crisp-dm-semma" >}})
- [기계학습 성능평가 지표]({{< relref "/docs/subnotes/03_DataProcessing/ml-performance-metrics" >}})
- [과적합과 과소적합]({{< relref "/docs/subnotes/03_DataProcessing/overfitting-underfitting" >}})
- [k-fold 교차검증과 머신러닝 모델 평가 절차]({{< relref "/docs/subnotes/03_DataProcessing/kfold-cross-validation" >}})
