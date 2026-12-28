---
title: "엔터프라이즈 RAG 구축 전략"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "HybridRAG_RRF", "GraphRAG_Agentic", "ACL_PreFiltering", "RAGAS평가"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/08_EmergingTech/llm-rag-technology", "/docs/subnotes/03_DataProcessing/vector-database-hnsw-ivf"]
---

# 엔터프라이즈 RAG 구축 전략

> **출제 포인트**: 기업 내부 지식을 안전하고 정확하게 활용하기 위한 엔터프라이즈 RAG 아키텍처(청킹·HNSW/IVF 벡터DB·BM25+Vector RRF·리랭킹), 고급 패턴(GraphRAG·Agentic RAG·HyDE), ACL Pre- vs Post-filtering 보안 설계, RAGAS 정량 평가 체계를 종합 논하라.

## 1. 개요 및 3페이지 목차

- **정의**: LLM 환각·최신성·기밀 유출을 해소하기 위해 사내 문서·DB에서 권한 허용 근거를 실시간 검색·결합해 생성하는 아키텍처다.
- **핵심 논지**: Naive RAG는 고유명사 누락·멀티홉 실패·ACL 위반으로 실패하므로 `Hybrid(BM25+Vector RRF)+리랭커 → GraphRAG/Agentic/HyDE → ACL Pre-filtering → RAGAS`로 설계해야 한다.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 파인튜닝 대비 RAG 효용과 Naive RAG 실패 원인 | 0.4p |
| II. 핵심 파이프라인 | 청킹, HNSW vs IVF, **RRF 공식**, Cross-Encoder 리랭킹 | 0.8p |
| III. 고도화 패턴 | GraphRAG, Agentic RAG, HyDE | 0.9p |
| IV. ACL·RAGAS·쟁점 | Pre vs Post-filtering, RAGAS 4지표, 파싱·동기화 쟁점 | 0.7p |
| V. 결론 | 검색 품질·보안·지속 평가 결합 RAG 제언 | 0.2p |

## 2. 핵심 도식

```text
[오프라인] 문서/표 ─► 파싱·청킹 ─► 임베딩+ACL ─► [BM25] & [Vector DB(HNSW/IVF)]
[온라인]   질의(+권한) ─► HyDE ─► ★ACL Pre-filter ─► [RRF 융합] ─► [리랭커] ─► [LLM] ─► [RAGAS]
```

## 3. 핵심 전개

### 3.1 Hybrid RRF · 벡터DB · 고급 패턴

- **RRF**: $\text{RRF}(d)=\sum_{r\in\{\text{BM25,Vec}\}}\frac{1}{k+\text{rank}_r(d)}$ ($k=60$). 스케일 정규화 없이 어휘+의미 순위 융합.
- **ANN 인덱스**: **HNSW**(계층 그래프, 재현율·속도 최상, RAM 큼) vs **IVF(+PQ)**(클러스터+양자화, 메모리 절약).
- **고급 패턴**: **HyDE**(가상 답변 임베딩으로 의미 비대칭 해소)·**GraphRAG**(지식그래프로 멀티홉·전체 요약)·**Agentic RAG**(충분성 평가·재검색).

### 3.2 ACL 보안 & RAGAS 4대 지표

| 구분 | ACL Pre-filtering (**권장**) | ACL Post-filtering |
| :--- | :--- | :--- |
| **방식·완전성** | 권한 허용 청크만 탐색 / **Top-K 보장** | Top-K 검색 후 제거 / **0건 반환 위험** |
| **보안·특징** | 원천 차단(리랭커 미노출), 인덱스 설계 필요 | 단순하나 재현율 급락·정보 노출 위험 |

- **RAGAS**: **Context Precision**(상위 정밀도)·**Context Recall**(핵심 재현율)·**Faithfulness**(무환각 충실도)·**Answer Relevancy**(질문 부합).

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **표·PDF 파싱 손실** | 텍스트 추출 시 표 구조 붕괴 | **VLM/레이아웃 파서**, Markdown 표 구조화, 부모-자식 청킹 |
| **문서·권한 동기화 지연** | 구버전 잔존·정적 ACL로 퇴사자 노출 | **CDC 증분 색인·TTL**, **IdP/IAM 실시간 ACL Pre-filter** |
| **고급 패턴 TTFT 증가** | HyDE·리랭커·Agentic 반복 지연 | 난이도별 **라우팅(단순은 RRF 직행)** + 시맨틱 캐싱 |

## 5. 차별화 및 결론

- **차별화**: ① 사번·에러코드 매칭용 `BM25+Vector RRF` 필수성 ② Post-filtering의 "Top-K 전량 탈락" 지적 ③ RAGAS로 **검색 실패(Recall↓)**와 **생성 환각(Faithfulness↓)** 귀속 분리.
- **결론**: 파싱 품질, Hybrid RRF, ACL Pre-filtering, RAGAS 파이프라인이 엔터프라이즈 RAG의 성패를 가른다.

## 연계 서브노트

- [인공지능 및 거대언어모델, RAG]({{< relref "/docs/subnotes/08_EmergingTech/llm-rag-technology" >}})
- [벡터 데이터베이스와 HNSW/IVF 검색 알고리즘]({{< relref "/docs/subnotes/03_DataProcessing/vector-database-hnsw-ivf" >}})
