---
title: "기계학습 기초와 KNN·K-means·DBSCAN 비교"
date: 2026-07-12T18:15:41+09:00
tags: ["자료처리", "머신러닝", "KNN", "K-means", "DBSCAN", "지도학습", "비지도학습", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (asic)"]
core_topic_refs: ["algo/topic10-5", "algo/topic10-2", "stat/topic11-3"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 기계학습 기초와 KNN·K-means·DBSCAN 비교 서브노트

> **두음 머리에 박기 🧠**
> - **지·비·강 / 거·할·중** (학습 3분류: **지**도·**비**지도·**강**화 / K-means: 초기중심→**거**리·**할**당→**중**심 갱신)
> - **핵·경·노** (DBSCAN 점 3분류: **핵**심점 Core · **경**계점 Border · **노**이즈점 Noise)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **기계학습 기초 및 K-NN · K-means · DBSCAN 비교** |
| **정의** | 데이터에서 패턴을 학습해 예측·군집화하는 기계학습 체계로, K개 이웃 다수결 지도학습 K-NN과 중심 기반 K-means·밀도 기반 DBSCAN 비지도 군집화를 비교한다. |
| **키워드** | 지도/비지도/강화학습, K-NN(Lazy), K-means(K-means++), DBSCAN(ε·MinPts), 차원의 저주 |
| **개념도** | `[K-NN(지도)] K개 이웃 다수결 → 분류/회귀 (예측 O(N))`<br>`[K-means(비지도)] 중심 설정→할당→갱신 → 구형 군집 (O(N·K·I))`<br>`[DBSCAN(비지도)] 반경 ε 내 MinPts↑ 밀집 확장 → 임의 군집+노이즈 분리` |
| **구성요소** | 1. **학습 3분류(지·비·강)**: 지도(정답쌍·분류/회귀), 비지도(군집/차원축소), 강화(상태·행동·보상)<br>2. **K-NN**: Lazy Learning, 거리 기반 K개 이웃 다수결, 교차검증으로 K 선정<br>3. **K-means**: Eager Learning, 제곱합 최소화, K-means++ 초기화, 엘보우·실루엣으로 K 결정<br>4. **DBSCAN**: 밀도 기반(ε·MinPts), Core/Border/Noise 3분류, K 사전지정 불필요·이상치 배제 |
| **비교** | **K-NN vs K-means**<br>- K-NN: 지도학습·Lazy·K=이웃수·레이블 필요 / K-means: 비지도·Eager·K=군집수·레이블 불필요<br><br>**K-means vs DBSCAN**<br>- K-means: 구형 군집·대용량 고속·이상치 취약(중심 왜곡) / DBSCAN: 비구형·밀도 기반·이상치 강건(k-distance로 ε 산정, 대안 HDBSCAN) |
| **차별화** | 1. **[실무 패턴] 차원의 저주 대응**: K-NN·K-means 고차원 거리 왜곡 → PCA 차원축소·정규화 및 KD-Tree/Ball-Tree 가속 병행<br>2. **[답안 제언] 단계적 파이프라인**: 초기 비지도 군집으로 패턴 탐색 후 데이터 축적 시 지도학습 전환 + k-fold 검증 |
