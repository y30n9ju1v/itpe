---
title: "엔터프라이즈 RAG 구축 전략"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "RAG", "벡터DB", "검색증강생성", "LLMOps"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/08_EmergingTech/llm-rag-technology", "/docs/subnotes/03_DataProcessing/vector-database-hnsw-ivf"]
---

# 엔터프라이즈 RAG 구축 전략

> **출제 포인트**: 벡터 검색만 설명하지 말고 지식 수집·권한·품질·검색·생성·평가의 종단 간 파이프라인을 제시한다.

## 1. 답안 개요

**정의**: RAG는 질의와 관련된 외부 지식을 검색해 LLM 컨텍스트에 제공함으로써 최신성·근거성·도메인 적합성을 높이는 생성 구조이다.

## 2. E2E 구조

```text
Documents → Parse/OCR → Chunk → Enrich → Embed → Index
                                                  ↓
Query → Rewrite → Hybrid Search → Rerank → Context Build
                                                  ↓
                         LLM Generate → Citation → Guardrail
                                                  ↓
                                    Feedback·Evaluation
```

## 3. 권장 목차

1. RAG 필요성과 Fine-tuning 비교
2. 수집·청킹·임베딩·색인 구조
3. Hybrid Search·Reranking·생성
4. 보안·권한·프롬프트 인젝션 대응
5. 평가·운영·고도화 전략

## 4. 핵심 설계

| 단계 | 설계 포인트 | 대표 실패 |
| :--- | :--- | :--- |
| 수집 | 원문 품질·버전·계보·ACL | 오래된/중복 문서 |
| 청킹 | 의미단위·중첩·메타데이터 | 문맥 단절 |
| 검색 | Dense+Sparse·Filter·Top-k | 관련문서 미검색 |
| 재순위 | Cross-Encoder·업무규칙 | 상위 결과 품질저하 |
| 생성 | 근거 제한·인용·거절정책 | 환각·과도한 확신 |

## 5. 보안과 평가

- 사용자 권한을 검색 필터까지 전파하고 결과 캐시도 권한 분리
- 문서 내 명령을 비신뢰 데이터로 처리해 간접 인젝션 차단
- PII·기밀정보 탐지와 출력 DLP 적용
- Retrieval Recall/Precision, Context Relevance, Faithfulness, Answer Correctness 측정
- Golden Set과 실제 사용자 피드백을 회귀평가에 반영

## 6. 결론

RAG 품질은 모델보다 지식 원천과 검색 파이프라인에 크게 좌우된다. 권한이 보존된 고품질 지식, 근거 인용, 검색·생성 분리 평가를 통해 신뢰 가능한 업무 서비스를 구축해야 한다.

## 연계 서브노트

- [LLM·RAG]({{< relref "/docs/subnotes/08_EmergingTech/llm-rag-technology" >}})
- [벡터 DB·HNSW·IVF]({{< relref "/docs/subnotes/03_DataProcessing/vector-database-hnsw-ivf" >}})
