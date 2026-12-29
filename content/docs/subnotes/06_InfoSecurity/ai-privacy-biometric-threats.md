---
title: "AI 프라이버시 위협: 생명주기별 이슈, 안면인식 결제, 딥페이크"
date: 2026-07-11T11:38:05+09:00
tags: ["보안", "AI프라이버시", "안면인식", "딥페이크", "생체인증", "MachineUnlearning", "서브노트"]
draft: false
past_exam_refs: ["PECS 138회 (ai-privacy-issues)", "PEIM 138회 (facial-recognition-payment)", "PEIM 135회 (deepfake)", "PEIM 139회 (ai-risk)", "PEIM 140회 (ai-frontier-model-security-threat)"]
core_topic_refs: ["algo/topic12-3"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] AI 프라이버시 위협: 생명주기별 이슈, 안면인식 결제, 딥페이크 서브노트

> **두음 머리에 박기 🧠**
> - **수·학·추·배** (생명주기 위험: **수**집·**학**습(기억)·**추**론(멤버십)·**배**포폐기(잊힐권리))
> - **감·특·매·인 / G·V·확** (안면결제: **감**지→**특**징→**매**칭→**인**증 / 딥페이크: **G**AN·**V**AE·**확**산)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **AI 프라이버시 위협: 생명주기·안면인식 결제·딥페이크** |
| **정의** | AI 생명주기 전반의 개인정보 침해 위험과, 안면인식 결제 및 비동의 합성 미디어(딥페이크)로 인한 신종 프라이버시·인증 위협이다. |
| **키워드** | Memorization, Machine Unlearning(GDPR 17조), FAR/FRR, Cancelable Biometrics, C2PA, IBSA |
| **개념도** | `[ 수집 ] → [ 학습(기억·역추론) ] → [ 추론(안면결제·멤버십) ] → [ 폐기(Unlearning) ]`<br>`안면결제: 감지(MTCNN)→특징(ArcFace)→매칭→인증 ↔ 딥페이크(GAN·Diffusion) 우회` |
| **구성요소** | 1. **생명주기 위험**: 수집(과도·비동의)·학습(Memorization)·추론(멤버십추론·차별)·폐기(잔류정보 삭제곤란)<br>2. **안면인식 결제**: 감지→특징추출→매칭→인증, 민감정보(개인정보보호법 제23조 별도동의)·FAR/FRR 관리<br>3. **딥페이크**: GAN·VAE·Diffusion + FaceSwap·VoiceCloning·립싱크 → IBSA·금융사기·인증우회<br>4. **Machine Unlearning**: 특정 개인 학습영향 제거(근사제거·재학습) → GDPR 제17조 잊힐권리 대응 |
| **비교** | **안면인식 결제(합법)**: 유출 시 변경불가 → Cancelable Biometrics·퍼지매칭 필요, FAR/FRR·전도 리스크<br>**딥페이크(비동의)**: 생체 도용·합성 → IBSA·CEO사칭·인증우회, C2PA·Liveness 대응 |
| **차별화** | 1. **[표준 권고] 단계별 PET(PbD)**: 학습(DP·연합학습)·추론(XAI·API제한)·폐기(Machine Unlearning)<br>2. **[실무 패턴] Liveness + C2PA**: 3D Liveness로 인증우회 차단 + C2PA 출처 메타데이터로 딥페이크 추적 |
