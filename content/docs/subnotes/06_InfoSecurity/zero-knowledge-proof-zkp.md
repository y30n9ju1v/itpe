---
title: "영지식 증명 (ZKP, Zero-Knowledge Proof)"
date: 2026-12-13T22:25:00+09:00
tags: ["정보보안", "암호학", "영지식증명", "ZKP", "zk-SNARK", "블록체인", "DID", "서브노트"]
draft: false
past_exam_refs: []
core_topic_refs: []
source_status: "표준·기본서 보강"
priority: "C"
verified_at: "2026-12-13"
weight: 3
---

# [C] 영지식 증명 (ZKP, Zero-Knowledge Proof) 서브노트

> **두음 머리에 박기 🧠**
> - **완·건·영** (ZKP 3대 필수 성질: **완**전성 Completeness, **건**전성 Soundness, **영**지식성 Zero-Knowledge)
> - **스·타·불** (비대화형 ZKP 3대 기술: zk-**SN**ARK, zk-**ST**ARK, **Bullet**proofs)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **영지식 증명 (ZKP, Zero-Knowledge Proof)** |
| **정의** | 증명자(Prover)가 비밀 정보(성인 여부, 잔액, 비밀번호 등) 자체를 검증자(Verifier)에게 전혀 노출하지 않고도 해당 명제가 참임을 수학적으로 증명하는 차세대 프라이버시 보호 암호 프로토콜이다. |
| **키워드** | 영지식 증명(ZKP), 완전성·건전성·영지식성, zk-SNARK, zk-STARK, DID 선택적 공개, ZK-Rollup |
| **개념도** | `[증명자(비밀 w 보유)]` ──(증명 π 생성, w 비노출)──▶ `[검증자(참/거짓만 검증)]`  (완전성·건전성·영지식성 충족) |
| **구성요소** | 1. **완전성(Completeness)**: 명제가 참이면 정직한 증명자는 검증자를 항상 납득시킬 수 있음<br>2. **건전성(Soundness)**: 명제가 거짓이면 악의적 증명자가 검증자를 속일 확률이 극히 미미함<br>3. **영지식성(Zero-Knowledge)**: 검증자는 명제가 참이라는 사실 외에 비밀 정보에 대해 아무것도 알 수 없음<br>4. **비대화형 ZKP(NIZK)**: zk-SNARK(증명 크기 최소·신뢰설정 필요), zk-STARK(신뢰설정 불필요·양자내성) |
| **비교** | **zk-SNARK**<br>- 특징: 증명 크기 극소·검증 초고속 / 초기 신뢰설정(Trusted Setup) 필요, 양자 취약<br><br>**zk-STARK**<br>- 특징: 해시 기반 신뢰설정 불필요·양자내성 / 증명 크기가 상대적으로 큼 |
| **차별화** | 1. **[일반적 실무 패턴] DID(분산신원증명)**: 생년월일 노출 없이 '만 19세 이상' 사실만 증명하는 선택적 공개 구현<br>2. **[일반적 실무 패턴] 블록체인 확장성(ZK-Rollup)**: 오프체인 대량 거래를 단일 ZKP 증명으로 압축해 L1 확장성과 프라이버시 동시 달성 |
