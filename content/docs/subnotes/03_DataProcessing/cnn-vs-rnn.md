---
title: "CNN과 RNN 비교"
date: 2026-07-12T18:15:41+09:00
tags: ["자료처리", "딥러닝", "CNN", "RNN", "LSTM", "서브노트"]
draft: false
past_exam_refs: ["PEIM 139회 (time-series-deep-learning)"]
core_topic_refs: ["algo/topic13-1", "algo/topic14-1"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] CNN과 RNN 비교 서브노트

> **두음 머리에 박기 🧠**
> - **공·시** (CNN·RNN 특화 축: CNN은 **공**간(Spatial), RNN은 **시**간(Temporal))
> - **망·입·출** (LSTM 3-게이트: **망**각 게이트(Forget), **입**력 게이트(Input), **출**력 게이트(Output))

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **CNN(Convolutional Neural Network) vs RNN(Recurrent Neural Network)** |
| **정의** | 합성곱 연산으로 이미지 등 격자형 데이터의 공간적·지역적 특징을 계층적으로 추출하는 신경망이 CNN이다. 반면 RNN은 순환 구조로 은닉 상태를 유지하며 순차 데이터의 시간적 의존성을 학습한다. |
| **키워드** | 합성곱(Convolution), Pooling, 순환(Recurrence), 은닉상태, LSTM/GRU, BPTT, Vision Transformer |
| **개념도** | `[CNN] 입력 → Conv(특징추출) → Pool(축소) → FC → 출력 (공간 특징)`<br>`[RNN] x₁ → [h₁] → x₂ → [h₂] → x₃ → [h₃] (은닉상태 순환, 시간 의존성)` |
| **구성요소** | 1. **CNN 계층**: Convolution(필터·Stride·Padding, 파라미터 공유), Pooling, FC Layer<br>2. **RNN 구조**: 시점별 은닉상태(Hidden State) 전달·가중치 공유, BPTT 학습<br>3. **기울기 소실 극복**: CNN(Batch Norm·ResNet Skip Connection) / RNN(LSTM 3-게이트: Forget·Input·Output, GRU)<br>4. **대표 파생모델**: CNN(ResNet·VGG·EfficientNet) / RNN(LSTM·GRU·Bi-RNN) |
| **비교** | **CNN (공간 특화)**<br>- 합성곱 기반 격자형 데이터(이미지·영상) 처리, 순서 정보 취약<br>- 최신 대체: Vision Transformer(ViT)<br><br>**RNN (시간 특화)**<br>- 순환 은닉상태 기반 시계열·NLP 처리, 기울기 소실·병렬화 한계<br>- 최신 대체: Transformer(Self-Attention) |
| **차별화** | 1. **[실무 패턴] 데이터 축별 결합**: 공간은 CNN, 시간은 RNN(LSTM/GRU), 동영상 등 시공간 데이터는 CNN+RNN 하이브리드 적용<br>2. **[답안 제언] Transformer 전환**: Self-Attention 기반 Transformer가 RNN 순차 병목을 해소하고 ViT가 CNN 대안으로 부상 → 신규 설계 시 병행 검토 |
