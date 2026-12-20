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
---

# AI 생성 코드·오픈웨이트 모델의 오픈소스 라이선스 리스크 서브노트

> **두음 머리에 박기 🧠**
> - **출·오·저** (AI 생성 코드 3대 핵심 위험: **출**처 불투명성(Provenance 부재), **오**염(License Contamination), **저**작권 귀속 불명확)
> - **정·코·커·S·감** (통합 컴플라이언스 프로세스 5단계: **정**책 수립, **코**드 생성단계 검증, **커**밋단계 스캔(CI/CD), **S**BOM 생성·관리, **감**사(정기 감사))

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **AI 생성 코드·오픈웨이트(Open-weight) 모델의 오픈소스 라이선스 리스크** |
| **정의** | 생성형 AI가 학습한 코드베이스 기반 코드 생성이나 오픈웨이트 모델 활용 시, 원본 오픈소스 라이선스 의무(고지·소스 공개·동일조건 배포)의 승계 여부가 불분명해 발생하는 컴플라이언스 리스크이다. |
| **키워드** | License Contamination, Provenance, Copyleft, 오픈웨이트(Llama/Gemma), SBOM, SCA, SPDX |
| **개념도** | `[ 정책 수립 ]` → `[ 코드생성단계 검증 (사전) ]` → `[ 커밋단계 스캔 (CI/CD) ]` → `[ SBOM 생성·관리 ]` → `[ 정기 감사 ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▲ Copyleft 코드 혼입 시 병합 차단(게이트)` |
| **구성요소** | 1. **Permissive(MIT/Apache 2.0)**: 저작권고지 유지의무, 고지누락 시 침해소지<br>2. **Copyleft(GPL/AGPL)**: 파생물 동일라이선스 공개의무, 학습데이터 혼입 시 생성코드 GPL오염<br>3. **오픈웨이트모델 라이선스**: 상업이용제한·재배포조건 모델별상이(Llama/Gemma), 파인튜닝·임베딩 시 위반가능<br>4. **핵심위험 3가지**: 출처불투명성(추적불가), 라이선스오염(암묵적혼입), 저작권귀속 법적불확실성<br>5. **컴플라이언스 점검항목**: 코드유사도검사(Clone Detection), 라이선스자동식별(SPDX 태깅), SBOM작성, 모델출처확인, 재배포조건 체크리스트화 |
| **비교** | **AI 생성 코드 재사용**<br>- 출처추적: 불가(블랙박스, Provenance 부재)<br>- 라이선스 리스크: 오염(Contamination) 암묵적 혼입, 저작권귀속 불확실<br><br>**전통적 오픈소스 재사용**<br>- 출처추적: 명확(직접 임포트·카피 이력 확인)<br>- 라이선스 리스크: 라이선스 파일 명시적 확인 가능, 컴플라이언스 상대적 용이 |
| **차별화** | **AI 코드생성 오픈소스 거버넌스 실무 로드맵**<br>1. **[특정 제품 구현] CI/CD 라이선스 게이트**: SCA도구(Snyk/FOSSA) 커밋마다 자동스캔 → Copyleft 혼입 시 PR 병합차단<br>2. **[일반적 실무 패턴] SBOM 전과정 관리**: Syft/CycloneDX로 AI생성코드 포함 전 구성요소 SBOM화 → 취약점·라이선스 동시추적<br>3. **[일반적 실무 패턴] 모델선정 사전검토**: 오픈웨이트 모델 채택 전 상업이용·재배포 조건 체크리스트 검증 → 파인튜닝 착수 전 리스크 차단 |
