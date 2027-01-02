---
title: "AI 생성 코드·오픈웨이트 모델의 오픈소스 라이선스 리스크"
date: 2026-09-07T23:11:28+09:00
tags: ["소프트웨어공학", "개발방법론", "오픈소스라이선스", "AI생성코드", "라이선스오염", "SBOM", "서브노트"]
draft: false
past_exam_refs: ["PEIM 140회 (ai-generated-code-license-risk)", "PEIM 134회 (opensource-license-change)", "PEIM 134회·PECS 134회 (sbom)", "PEIM 139회 (ai-risk)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] AI 생성 코드·오픈웨이트 모델의 오픈소스 라이선스 리스크 서브노트

> **두음 머리에 박기 🧠**
> - **출·오·저** (AI 코드 3위험: **출**처 불투명, **오**염(Contamination), **저**작권 불명확)
> - **정·코·커·S·감** (5단계: **정**책 → **코**드검증 → **커**밋스캔 → **S**BOM → **감**사)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **AI 생성 코드·오픈웨이트 모델의 오픈소스 라이선스 리스크** |
| **정의** | AI 생성 코드와 공개 가중치를 사용하는 프로젝트에서 출처와 버전별 이용 조건을 파악하고, 수정·서비스 제공·재배포 시 적용되는 고지 및 공개 의무를 각각 확인하는 관리 활동이다. |
| **키워드** | License Contamination, Provenance, Copyleft, 오픈웨이트(Llama/Gemma), SBOM, SCA, SPDX |
| **개념도** | `[ 정책 수립 ] → [ 생성 검증 ] → [ 커밋 스캔(CI/CD 게이트) ] → [ SBOM(SPDX/CycloneDX) ] → [ 감사 ]` |
| **구성요소** | 1. **Permissive(MIT/Apache 2.0)**: 저작권 고지 유지 의무, 누락 시 침해 소지<br>2. **Copyleft(GPL/AGPL)**: 파생물 동일 라이선스 공개 의무, 학습 혼입 시 생성 코드 GPL 오염<br>3. **오픈웨이트 라이선스**: Llama·Gemma 등 상업·재배포 조건 상이, 파인튜닝 시 위반 위험<br>4. **점검 체계**: 3대 위험(출·오·저) 대응용 Clone Detection, SPDX 태깅, SBOM, 모델 출처 검증 |
| **비교** | **AI 생성 코드 재사용**<br>- 블랙박스·출처 추적 불가(Provenance 부재)<br>- 암묵적 라이선스 오염·저작권 귀속 불확실<br><br>**전통적 오픈소스 재사용**<br>- 직접 임포트·카피로 출처 명확<br>- 라이선스 파일 확인·컴플라이언스 용이 |
| **차별화** | 1. **[실무 패턴] CI/CD 게이트**: SCA(Snyk/FOSSA) 커밋 스캔으로 Copyleft 혼입 차단 + 모델 사전 체크리스트 검증<br>2. **[답안 제언] SBOM 전과정 관리**: Syft/CycloneDX로 AI 코드 포함 전 구성요소 SBOM화 → 취약점·라이선스 동시 추적 |
