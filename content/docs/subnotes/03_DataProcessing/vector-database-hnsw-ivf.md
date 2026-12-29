---
title: "벡터 데이터베이스와 HNSW/IVF 검색 알고리즘"
date: 2026-07-11T11:12:16+09:00
tags: ["자료처리", "데이터베이스", "NoSQL", "VectorDB", "HNSW", "IVF", "서브노트"]
draft: false
past_exam_refs: ["PEIM 137회 (vector-database-hnsw-ivf)"]
core_topic_refs: ["db/topic20-6"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 벡터 데이터베이스와 HNSW/IVF 검색 알고리즘 서브노트

> **두음 머리에 박기 🧠**
> - **코·유·내** (유사도 메트릭: **코**사인 유사도, **유**클리드 거리, **내**적)
> - **H·I·P·S** (주요 ANN 인덱스: **H**NSW, **I**VF, **P**Q, **S**caNN)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **벡터 데이터베이스 (Vector Database) 및 고차원 검색 알고리즘** |
| **정의** | 고차원 실수 벡터(임베딩)를 저장하고 의미적 유사도 기준으로 **ANN(근사 최근접 이웃) 검색**을 수행하는 LLM 및 RAG 기반 AI 특화 데이터베이스 기술 |
| **키워드** | ANN(Approximate Nearest Neighbor), HNSW, IVF, 유사도 메트릭(코·유·내), RAG, Dense/Sparse 하이브리드 검색 |
| **개념도** | `[쿼리 벡터] → [HNSW 계층 그래프: L2(희소·장거리 도약) → L1(중간) → L0(밀집·정밀 K-NN)]`<br>`[IVF 역파일] K-Means 클러스터 중심(Centroid) 탐색 → 상위 nprobe개 클러스터만 스캔` |
| **구성요소** | 1. **임베딩 모델**: 텍스트·이미지 등 비정형 데이터를 고차원 실수 벡터로 변환<br>2. **유사도 메트릭(코·유·내)**: 코사인 유사도(방향성)·유클리드 거리(직선거리)·내적(정규화 벡터)<br>3. **ANN 인덱스(H·I·P·S)**: HNSW(계층 그래프)·IVF(클러스터 역파일)·PQ(곱 양자화 압축)·ScaNN<br>4. **하이브리드 검색**: 의미 기반 Dense 벡터 + 키워드 기반 Sparse(BM25) 결합 |
| **비교** | **HNSW (계층 그래프)**<br>- 고속 탐색 $O(\log N)$·높은 Recall·실시간 삽입 가능 / 메모리 소모 큼<br><br>**IVF (클러스터 역파일)**<br>- 메모리 절감·대규모 정적 데이터셋 유리(PQ 결합 시 대폭 압축) / 사전 학습(Train) 필요·실시간 갱신 불리 |
| **차별화** | 1. **[실무 패턴] Semantic Chunking & RRF Re-ranking**: 문맥 오버랩 청킹(256~512토큰) + Dense·Sparse 하이브리드 RRF 융합 + Cross-Encoder Re-ranker로 RAG 환각 최소화<br>2. **[튜닝 제언] 인덱스 파라미터 최적화**: HNSW `M`·`ef_construction`/`ef_search` 튜닝으로 Recall@K vs QPS·메모리 균형 확보 |
