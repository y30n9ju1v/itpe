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

## 1. 답안 개요

**정의**: 벡터 DB는 비정형 텍스트·이미지를 고차원 임베딩 벡터로 저장하고 근사 최근접 이웃(ANN) 인덱스로 고속 의미 검색을 수행하는 엔진이며, 엔터프라이즈 RAG에서는 어휘 검색(BM25)·권한 필터링(ACL)·재순위화(Reranker)와 결합해 환각을 억제하는 검색층(Retrieval Layer)을 형성한다.

**핵심 논지**: 순수 Dense 벡터 검색만으로는 고유명사·사번·법조문 정확 매칭과 문서 접근권한(ACL) 통제에 실패하므로 `구조 인식 청킹 → BM25 + Dense 하이브리드 검색 → RRF 융합 → Cross-Encoder Reranker + Pre-filtering ACL → Recall@K·MRR·NDCG 정량 평가`의 다단계 검색 파이프라인을 구축해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | RAG 등장 배경, 차원의 저주(Curse of Dimensionality)와 ANN 필요성 | 0.4p |
| II. 임베딩·거리 척도·ANN 인덱스 | Cosine/L2/IP 비교, HNSW vs IVF vs PQ/LSH, Pre vs Post 필터링(ACL) | 0.8p |
| III. 하이브리드 검색·청킹·평가 지표 | 청킹 전략, BM25+Dense+RRF, Cross-Encoder Reranker, Recall@K·MRR·NDCG | 0.9p |
| IV. 쟁점·개선방안 | 메모리 폭증(양자화), 권한 유출, 임베딩 모델 교체 재색인, 최신성 동기화 | 0.7p |
| V. 결론 | 검색 품질이 곧 LLM 답변 신뢰성인 엔터프라이즈 RAG 아키텍처 제언 | 0.2p |

## 3. 핵심 도식

```text
[문서/표/PDF] ──▶ [구조 인식 청킹 (Semantic·계층 Parent-Child·Overlap)]
                        │
          ┌─────────────┴──────────────┐
          ▼ (Sparse)                   ▼ (Dense Embedding)
   [BM25 역색인]              [벡터 DB (HNSW / IVF-PQ) · Cosine/IP]
   (정확 키워드·코드·법조문)    (Pre-filtering: 테넌트/ACL 권한 강제)
          │                            │
          └─────────────┬──────────────┘
                        ▼
        [RRF 융합: Σ 1/(k + rank_i)]  ──▶ Top-N 후보 (50~100개)
                        │
                        ▼
        [Cross-Encoder Reranker]  ──▶ Top-K 정밀 문서 (3~5개)
                        │
                        ▼
         [LLM 생성 + 인용 출처]  (평가: Recall@K · MRR · NDCG@K)
```

## 4. 상세 전개

### 4.1 거리 척도 · ANN 인덱스 · 필터링 전략 비교

| 거리 척도 | 수식/특징 | 적합 활용 |
| :--- | :--- | :--- |
| **Cosine 유사도** | $\frac{\mathbf{A}\cdot\mathbf{B}}{\|\mathbf{A}\|\|\mathbf{B}\|}$ (방향만 비교, 크기 무관) | 텍스트·문서 의미 검색(표준) |
| **L2 (유클리드 거리)** | $\sqrt{\sum (A_i - B_i)^2}$ (절대 거리) | 이미지·공간 좌표·정규화 없는 벡터 |
| **Inner Product (IP)** | $\mathbf{A}\cdot\mathbf{B}$ (방향+크기 반영) | 정규화 시 Cosine과 동치, **추천·고속 연산** |

| ANN 인덱스 | 원리 | 강점 / 한계 |
| :--- | :--- | :--- |
| **HNSW** | 다층 근접 탐색 그래프(Skip List 확장) | **최고 Recall·초저지연** / **RAM 메모리 소모 매우 큼**, 삭제 비용 |
| **IVF (Inverted File)** | k-means 클러스터 분할 후 `nprobe`개만 탐색 | 대용량 메모리 효율 양호 / 경계 벡터 Recall 저하 가능 |
| **PQ / SQ (양자화)** | 벡터를 부분공간 코드북(PQ)·INT8/Binary(SQ) 압축 | **메모리 4~32배 절감** / 미세 정확도 손실(Rescoring 보완) |
| **LSH** | 유사 벡터를 동일 해시 버킷으로 사상 | 이론적 sub-linear / 실무는 주로 HNSW/IVF-PQ 우세 |

- **Pre-filtering vs Post-filtering (ACL 권한 통제)**:
  - **Post-filtering**: 전체 ANN 검색 후 권한 없는 문서 제거 → 허용 문서 비율이 낮을 때 **결과 0건(빈 결과)·누수 위험**.
  - **Pre-filtering (Filtered HNSW/Metadata Bitset)**: 탐색 중 권한(RBAC/ACL/테넌트) 조건을 먼저 적용 → **보안 안전 + 안정적 Top-K 보장** *(그래프 연결성 저하 방지를 위한 ACORN/Filter-aware 탐색 적용)*.

### 4.2 하이브리드 검색 · 청킹 · 검색 평가 지표

- **RRF (Reciprocal Rank Fusion)**: $\text{RRF}(d) = \sum_{r \in R} \frac{1}{k + \text{rank}_r(d)}$ *(통상 $k=60$)* — 점수 스케일이 다른 BM25와 Cosine 결과를 순위 기반으로 안전 결합.
- **Cross-Encoder Reranker**: 질의-문서 쌍을 동시 입력(Full Self-Attention)해 정밀 관련도 재정렬 → 후보 축소 후(Top-50 → Top-5) 적용해 지연과 정확도 균형.
- **청킹(Chunking) 전략**: 고정 크기(단순/문맥 단절) → **재귀적/의미(Semantic) 청킹** → **Parent-Child(작은 청크 검색·큰 부모 문맥 전달)** + 메타데이터(문서명·조항·버전) 주입.
- **3대 검색 평가 지표**: **Recall@K**(상위 K개 내 정답 포함 비율 — 검색 누락 방지), **MRR**(첫 정답 순위 역수 평균), **NDCG@K**(순위 가중·다단계 관련도 반영 정밀 평가).

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **고차원 HNSW 메모리 비용 폭증** | float32 1536차원 × 수억 건 = 수 TB RAM | **PQ/SQ8/Binary 양자화 + On-Disk(DiskANN)**, 메타데이터 기반 샤딩/계층화 |
| **고유명사·제품코드·법조문 검색 실패** | Dense 임베딩이 정확한 어휘 매칭 손실 | **BM25 + Dense 하이브리드 + RRF + Reranker**, 도메인 동의어 사전/파인튜닝 |
| **RAG에서 타 부서 기밀 문서 노출** | Post-filtering 누락·인덱스 공유 | 문서 적재 시 **ACL 메타데이터 동기화**, 질의 시 **Pre-filtering** 강제 + 권한 회수 CDC |
| **원본 문서 변경·삭제 시 구버전 답변** | 배치 재색인 지연으로 Stale 벡터 잔존 | **CDC 기반 증분 업서트/삭제**, 문서 버전·유효기간 필터, 주기적 고아 청크 정리 |
| **임베딩 모델 업그레이드 시 전면 재색인** | 서로 다른 모델 벡터 공간 비호환 | 모델 버전별 **Blue-Green 컬렉션 이중 색인**, Golden QA셋(Recall@K·NDCG) 통과 후 스위칭 |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: 거리 척도(**Cosine·L2·IP**), ANN(**HNSW·IVF·PQ/LSH**), **Pre vs Post 필터링(ACL 보안)**, **RRF 수식($\sum 1/(k+\text{rank})$)**, 평가 지표(**Recall@K·MRR·NDCG@K**)를 모두 빠짐없이 정량적으로 연결한다.
- **일반적 실무 패턴**: "벡터 DB 도입 = RAG 완성"이라는 오해를 깨고 **BM25+Dense 하이브리드 → RRF → Cross-Encoder Reranker + Parent-Child 청킹** 의 다단계 파이프라인을 표준 청사진으로 제시한다.
- **답안 제언**: 대규모 운영 시 **Binary/Scalar Quantization + DiskANN** 으로 TCO를 절감하고, RAG 평가(검색층 Recall@K·NDCG vs 생성층 Faithfulness)를 분리해 **병목 구간별 지속 회귀 평가** 를 운영할 것을 제언한다.

## 7. 결론

벡터 DB는 단독 저장소가 아니라 엔터프라이즈 AI의 기억과 근거를 제공하는 검색 엔진이다. 워크로드에 맞는 ANN·양자화 설계, 권한 안전한 Pre-filtering, BM25+Dense 하이브리드와 RRF·Reranker 결합, Recall@K·MRR·NDCG 기반 정량 평가를 정착시켜 환각 없고 보안이 검증된 RAG 검색층을 완성해야 한다.

## 연계 서브노트

- [벡터 데이터베이스와 HNSW/IVF 검색 알고리즘]({{< relref "/docs/subnotes/03_DataProcessing/vector-database-hnsw-ivf" >}})
- [확장성 해싱과 다차원 색인구조]({{< relref "/docs/subnotes/03_DataProcessing/hashing-multidimensional-index" >}})
- [인공지능 및 거대언어모델, RAG]({{< relref "/docs/subnotes/08_EmergingTech/llm-rag-technology" >}})
