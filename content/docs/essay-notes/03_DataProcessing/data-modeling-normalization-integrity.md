---
title: "데이터 모델링·정규화·무결성"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "데이터 모델링·정규화·무결성"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/03_DataProcessing/data-modeling-erd-relationship", "/docs/subnotes/03_DataProcessing/db-normalization", "/docs/subnotes/03_DataProcessing/db-integrity-constraints"]
---

# 데이터 모델링·정규화·무결성

> **출제 포인트**: 업무규칙을 데이터 모델과 무결성 제약으로 구현하는 방안을 설명하라

## 1. 답안 개요

**정의**: 데이터 모델링은 현실 업무의 개체·관계·규칙을 개념·논리·물리 구조로 변환하고 정규화와 제약으로 품질을 보장하는 과정이다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 개념, 논리 | 0.8p |
| III. 적용·운영 | 물리, 통제 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [개념] → [논리] → [물리] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 개념 | 주제영역·개체·관계 |
| 2. 논리 | 식별자·속성·정규화 |
| 3. 물리 | 타입·인덱스·반정규화 |
| 4. 통제 | PK·FK·도메인·CRUD 검증 |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 업무규칙 누락 | 현업 검증·용어사전 |
| 과도한 정규화 | 조회패턴 기반 반정규화 |
| 논리-물리 불일치 | 모델-DB CI 검증 |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

좋은 모델은 구조도가 아니라 업무 의미와 변경 영향을 지속 통제하는 공통 계약이다.

## 연계 서브노트

- [data-modeling-erd-relationship]({{< relref "/docs/subnotes/03_DataProcessing/data-modeling-erd-relationship" >}})
- [db-normalization]({{< relref "/docs/subnotes/03_DataProcessing/db-normalization" >}})
- [db-integrity-constraints]({{< relref "/docs/subnotes/03_DataProcessing/db-integrity-constraints" >}})
