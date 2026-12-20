---
bookCollapseSection: true
title: "데이터처리"
---

| 중요도 | 논술 주제 | 핵심 질문 |
| :---: | :--- | :--- |
| A | [AI 학습데이터·합성데이터·라벨링]({{< relref "/docs/essay-notes/03_DataProcessing/ai-training-data-synthetic-annotation" >}}) | 데이터 중심 AI(Data-Centric AI) 시대에 학습데이터 품질관리, 합성데이터 생성 기법 및 Model Collapse 방지, 라벨링 신뢰도 지표(Cohen's Kappa·Krippendorff's Alpha), 가명정보·Datasheets 체계를 통합 설계하라. |
| B | [빅데이터 스트리밍·Lambda·Kappa]({{< relref "/docs/essay-notes/03_DataProcessing/bigdata-streaming-lambda-kappa" >}}) | 실시간 이벤트 처리에서 Lambda vs Kappa 아키텍처를 비교하고, 시간 의미론(Event vs Processing Time)·윈도우 3유형·전달 보장(Exactly-Once)·Apache Kafka/Flink/Spark 기반 통합 스트리밍 플랫폼을 설계하라. |
| A | [데이터 거버넌스·품질관리 체계]({{< relref "/docs/essay-notes/03_DataProcessing/data-governance-quality" >}}) | DAMA-DMBOK 2.0(11대 영역), ISO/IEC 25012 품질모델, ISO 8000 및 국내 공공데이터 품질인증(6대 지표)을 결합한 전사 데이터 거버넌스·품질관리 체계를 설계하라. |
| A | [데이터 레이크·패브릭 통합 플랫폼]({{< relref "/docs/essay-notes/03_DataProcessing/data-lake-fabric-platform" >}}) | DW·Data Lake·Lakehouse·Data Fabric·Data Mesh 패러다임을 비교하고, 오픈 테이블 포맷(Apache Iceberg·Delta Lake·Hudi) 및 Parquet/ORC 기반의 현대적 통합 데이터 플랫폼을 설계하라. |
| B | [데이터 모델링·정규화·무결성]({{< relref "/docs/essay-notes/03_DataProcessing/data-modeling-normalization-integrity" >}}) | ERD 표기법(IE vs Barker)·식별/비식별 관계·슈퍼/서브타입 변환, 1NF~5NF/BCNF 정규화를 통한 이상현상 제거, 4대 무결성 제약 및 성능 균형을 위한 전략적 반정규화 절차를 설명하라. |
| B | [DataOps·데이터 관측성·품질]({{< relref "/docs/essay-notes/03_DataProcessing/dataops-observability-quality" >}}) | DevOps와 DataOps의 구조적 차이를 비교하고, 데이터 관측성 5대 축(Freshness·Volume·Distribution·Schema·Lineage)·Data Contract·ISO 8000 기반의 조기 이상탐지 및 데이터 늪 방지 체계를 설계하라. |
| A | [DB 동시성 제어와 회복]({{< relref "/docs/essay-notes/03_DataProcessing/db-concurrency-recovery" >}}) | ACID 트랜잭션 보장을 위한 동시성 제어(2PL·Strict 2PL·MVCC), ANSI SQL 4대 격리수준과 이상현상(Write Skew 포함), 그리고 Steal/No-Force 기반 ARIES 3단계 회복 알고리즘을 통합 설명하라. |
| A | [DB 성능·인덱스·옵티마이저]({{< relref "/docs/essay-notes/03_DataProcessing/db-performance-index-optimizer" >}}) | 비용 기반 옵티마이저(CBO)의 동작 원리와 3대 조인 기법, B+Tree·Bitmap·GIN/GiST·LSM-Tree 등 인덱스 구조, Clustering Factor·부분범위처리 및 Wait Event 기반 DB 성능 튜닝 체계를 설명하라. |
| B | [분산 DB 일관성·확장성 설계]({{< relref "/docs/essay-notes/03_DataProcessing/distributed-db-consistency-scalability" >}}) | CAP·PACELC 이론에 따른 일관성-가용성-지연 트레이드오프를 설명하고, **Quorum(`R+W>N`) 기반 다중 복제 읽기/쓰기**와 **Raft/Paxos 합의(Consensus) 알고리즘**을 명확히 구분한 뒤 샤딩·분산 확장 전략을 설계하라. |
| C | [DW·OLAP·차원 모델링]({{< relref "/docs/essay-notes/03_DataProcessing/dw-olap-dimensional-analytics" >}}) | OLTP와 OLAP의 워크로드 분리 원칙, Inmon vs Kimball DW 구축 방법론, Star·Snowflake·Galaxy 스키마, MOLAP·ROLAP·HOLAP, OLAP 다차원 연산 및 SCD(1·2·3·6) 이력관리 전략을 설명하라. |
| B | [ML 생명주기·모델 검증·드리프트]({{< relref "/docs/essay-notes/03_DataProcessing/ml-lifecycle-validation" >}}) | CRISP-DM과 SEMMA 방법론, 혼동행렬 기반 분류·회귀 성능지표(PR-AUC·ROC-AUC 포함), 편향-분산 트레이드오프·K-Fold 검증, Feature Store 및 운영 중 드리프트(PSI·KS-test) 대응 체계를 설계하라. |
| A | [벡터 DB·의미 검색·RAG 검색층]({{< relref "/docs/essay-notes/03_DataProcessing/vector-db-semantic-retrieval" >}}) | 엔터프라이즈 RAG 검색 품질을 결정하는 청킹 전략, ANN 인덱스(HNSW·IVF·PQ), 거리 척도(Cosine/L2/IP), Pre vs Post 필터링(ACL 보안), BM25+Dense 하이브리드 검색(RRF)·Reranker 및 평가 지표(Recall@K·MRR·NDCG)를 통합 설계하라. |
