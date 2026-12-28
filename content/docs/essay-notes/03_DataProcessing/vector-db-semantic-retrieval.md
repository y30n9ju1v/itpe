---
title: "벡터 DB·의미 검색·RAG 검색층"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "벡터DB", "HNSW", "하이브리드검색", "RAG"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/03_DataProcessing/vector-database-hnsw-ivf", "/docs/subnotes/03_DataProcessing/hashing-multidimensional-index", "/docs/subnotes/08_EmergingTech/llm-rag-technology"]
---

# 벡터 DB·의미 검색·RAG 검색층

> **출제 포인트**: 엔터프라이즈 RAG 검색 품질을 결정하는 청킹 전략, ANN 인덱스(HNSW·IVF·PQ), 거리 척도(Cosine/L2/IP), Pre vs Post 필터링(ACL 보안), BM25+Dense 하이브리드 검색(RRF)·Reranker 및 평가 지표(Recall@K·MRR·NDCG)를 통합 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: 임베딩 ANN 의미 검색(벡터 DB)에 BM25·ACL 필터링·Reranker를 결합한 엔터프라이즈 RAG 검색층.
- **핵심 논지**: `구조 청킹 → BM25+Dense → RRF → Cross-Encoder + Pre-filtering ACL → Recall@K·MRR·NDCG` 파이프라인이 필수.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | RAG 배경, 차원의 저주와 ANN | 0.4p |
| II. 거리·ANN·ACL | Cosine/L2/IP, HNSW·IVF·PQ/LSH, Pre/Post ACL | 0.8p |
| III. 하이브리드·평가 | Parent-Child, RRF·Reranker, Recall/MRR/NDCG | 0.9p |
| IV. 쟁점·개선 | RAM 폭증, 권한 유출, 최신성·재색인 | 0.7p |
| V. 결론 | 엔터프라이즈 RAG 검색층 제언 | 0.2p |

## 2. 핵심 도식

```text
[문서] ─▶ [Parent-Child] ─┬─▶ (Sparse) BM25 역색인
                          └─▶ (Dense)  벡터DB(HNSW/IVF-PQ · Pre-filtering ACL)
                                   ▼
 [RRF: Σ 1/(k+rank)] ─▶ Top-50 ─▶ [Cross-Encoder] ─▶ Top-5 ─▶ [LLM] (Recall·MRR·NDCG)
```

## 3. 핵심 전개

### 3.1 거리 척도 · ANN · ACL 필터링

- **거리**: **Cosine** $\frac{\mathbf{A}\cdot\mathbf{B}}{\|\mathbf{A}\|\|\mathbf{B}\|}$(텍스트) / **L2** $\sqrt{\sum(A_i-B_i)^2}$(이미지) / **IP** $\mathbf{A}\cdot\mathbf{B}$(정규화 고속).

| ANN | 원리 | 강점 / 한계 |
| :--- | :--- | :--- |
| **HNSW** | 다층 근접 그래프 | **최고 Recall·저지연** / **RAM 큼** |
| **IVF** | k-means 분할(`nprobe`) | 메모리 효율 / 경계 Recall 저하 |
| **PQ/SQ** | 코드북·INT8/Binary 압축 | **메모리 4~32배 절감** / 미세 손실 |
| **LSH** | 유사 벡터 해시 사상 | sub-linear / 실무 HNSW·IVF 우세 |

- **ACL 필터링**: Post-filtering은 0건·누수 위험 → **Pre-filtering**(탐색 중 ACL Bitset)으로 보안·Top-K 동시 보장.

### 3.2 하이브리드 · 청킹 · 평가

- **RRF & Reranker**: $\text{RRF}(d) = \sum \frac{1}{k+\text{rank}_r(d)}$ ($k=60$)로 BM25·Dense 결합 → **Cross-Encoder**로 Top-50→Top-5 재정렬.
- **청킹 & 평가**: **Parent-Child**(소청크 검색·대문맥 전달) / **Recall@K**(누락)·**MRR**(첫 정답)·**NDCG@K**(순위 가중).

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **RAM 폭증·키워드 누락** | float32 고차원 비용 / Dense 손실 | **PQ/SQ8/Binary+DiskANN** + **BM25+Dense·RRF·Reranker** |
| **기밀 노출·구버전 답변** | Post-filtering / 배치 재색인 지연 | **ACL Pre-filtering** + **CDC 증분 업서트/삭제** |
| **임베딩 모델 교체** | 모델 간 벡터 공간 비호환 | **Blue-Green 이중 색인** 후 Golden QA(Recall·NDCG) 스위칭 |

## 5. 차별화 및 결론

- **차별화**: ① 거리·ANN 4종·ACL Pre-filtering·**RRF 수식**·**Recall@K/MRR/NDCG** 정량 연결 ② **BM25+Dense→RRF→Cross-Encoder+Parent-Child** 파이프라인 ③ **양자화+DiskANN** TCO 절감 및 검색층 vs 생성층(Faithfulness) 분리 회귀 평가 제언.
- **결론**: ANN·양자화 최적화, 안전한 Pre-filtering ACL, 하이브리드+Reranker, 정량 평가를 통합해 환각 없는 RAG 검색층을 완성해야 한다.

## 연계 서브노트

- [벡터 데이터베이스와 HNSW/IVF 검색 알고리즘]({{< relref "/docs/subnotes/03_DataProcessing/vector-database-hnsw-ivf" >}})
- [확장성 해싱과 다차원 색인구조]({{< relref "/docs/subnotes/03_DataProcessing/hashing-multidimensional-index" >}})
- [인공지능 및 거대언어모델, RAG]({{< relref "/docs/subnotes/08_EmergingTech/llm-rag-technology" >}})
