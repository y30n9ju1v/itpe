---
title: "AI 시스템 취약점 분류와 모델 전도·멤버십 추론 공격"
date: 2026-07-11T11:38:05+09:00
tags: ["보안", "AI보안", "모델전도공격", "멤버십추론", "데이터중독", "백도어공격", "서브노트"]
draft: false
past_exam_refs: ["PEIM 138회 (model-inversion-attack)", "PECS 137회 (ai-system-vulnerabilities)", "PECS 138회 (model-dos-llm-attack)", "PECS 140회 (ai-inference-benchmark)"]
core_topic_refs: ["security/topic25-3"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
---

# AI 시스템 취약점 분류와 모델 전도·멤버십 추론 공격 서브노트

> **두음 머리에 박기 🧠**
> - **학·추·인** (AI 시스템 취약점 3대 발생 단계: **학**습 단계, **추**론 단계, **인**프라·공급망 단계)
> - **적·모·멤·속** (모델 출력 역이용 공격 4대 유형: **적**대적 예제 Adversarial Examples, **모**델 역전 Model Inversion, **멤**버십 추론 Membership Inference, **속**성 추론 Attribute Inference)
> - **화·블** (모델 전도 공격 접근 권한 2대 구분: **화**이트박스 - 파라미터 직접 접근, **블**랙박스 - API 예측결과만 이용)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **AI 시스템 취약점 분류체계 및 모델 전도 공격(Model Inversion Attack)** |
| **정의** | AI 시스템의 학습·추론·인프라 3단계 취약점 분류체계와, 모델이 학습 데이터를 기억하는 성질을 악용해 예측값·신뢰도 출력을 역분석함으로써 민감한 학습 데이터를 재구성하는 모델 전도·멤버십 추론 공격이다. |
| **키워드** | Data Poisoning, Backdoor, Adversarial Examples, Model Inversion, Membership Inference, 화이트박스/블랙박스, Fredrikson 2015 |
| **개념도** | **[ 모델 전도 공격 동작 흐름 ]**<br>`[ 공격자 ] ──➔ [ 쿼리: 다양한 입력값 반복 전송 ] ──➔ [ AI 모델(안면인식 등) ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`│ 출력: 예측 클래스 + 신뢰도 점수`<br>`[ 공격자 ] ◀── 역추론 최적화(Fredrikson 기법) ◀── [ 학습 이미지 근사 복원 ]` |
| **구성요소** | 1. **학습 단계**: 데이터 중독(악의적 샘플 주입 → 모델 편향), 백도어 공격(특정 트리거 은닉 학습)<br>2. **추론 단계**: 적대적 예제(미세 노이즈 → 오분류), 모델 전도(출력→학습데이터 복원), 멤버십 추론(데이터 학습포함 여부 판별), 모델 추출(쿼리 반복 → 모델 복제)<br>3. **인프라·공급망**: 오염된 공개 사전학습 모델(허깅페이스 등), 양자화·압축 과정 백도어 삽입<br>4. **화이트박스 공격**: 파라미터·그래디언트 직접 접근 — 내부자/연구 시나리오<br>5. **블랙박스 공격**: API 응답(신뢰도 점수)만으로 역추론 — 최상위 클래스만 반환하는 정보최소화가 효과적 방어 |
| **비교** | **모델 전도 (Model Inversion)**<br>- 목표: 원본 학습데이터(예: 환자 얼굴) 자체 재구성<br>- 활용정보: 출력 신뢰도 점수분포 → 최적화 기법 역산<br><br>**멤버십 추론 (Membership Inference)**<br>- 목표: 특정 레코드의 학습셋 포함 여부만 판별(재구성 아님)<br>- 활용정보: 과적합 확신도 차이(훈련데이터일수록 신뢰도 비정상적으로 높음) |
| **차별화** | **실무 방어 로드맵**<br>1. **차분 프라이버시 학습**: 그래디언트에 수학적 노이즈 주입 → 개인 기여도 통계적 은폐, 역추론 정확도 저하<br>2. **쿼리 제한·출력 최소화**: API 호출 Rate Limiting + 최상위 클래스만 반환 → 역추론 정보량 차단<br>3. **연합학습(Federated Learning) 결합**: 원본데이터 로컬 학습·가중치만 공유 → 공격 표면 축소 |
