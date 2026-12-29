---
bookCollapseSection: true
title: "데이터처리"
---

# 데이터처리 서브노트 (60개)

> **분포**: **A급 20개** · B급 21개 · C급 19개 *(A급 우선 정렬)*

| 번호 | 등급 | 토픽명 | 정의 |
| :---: | :---: | :--- | :--- |
| 1 | **A** | [AI 학습용 데이터 품질관리]({{< relref "/docs/subnotes/03_DataProcessing/ai-training-data-quality" >}}) | GIGO 원칙에 따라 AI 학습 데이터셋의 정확성·완전성·일관성·대표성·편향 없음을 생애주기 전반에서 체계적으로 검증·확보하는 품질관리 활동이다. |
| 2 | **A** | [CNN과 RNN 비교]({{< relref "/docs/subnotes/03_DataProcessing/cnn-vs-rnn" >}}) | 합성곱 연산으로 이미지 등 격자형 데이터의 공간적·지역적 특징을 계층적으로 추출하는 신경망이 CNN이다. 반면 RNN은 순환 구조로 은닉 상태를 유지하며 순차 데이터의 시간적 의존성을 학습한다. |
| 3 | **A** | [DB 동시성 제어 및 격리수준]({{< relref "/docs/subnotes/03_DataProcessing/db-concurrency-control" >}}) | 다중 트랜잭션 환경에서 갱신손실·Dirty/Non-Repeatable/Phantom Read 이상현상을 방지하는 제어 기술과, 성능·정합성 트레이드오프를 조율하는 4단계 격리수준 표준이다. |
| 4 | **A** | [DB 무결성 제약조건 및 참조 무결성]({{< relref "/docs/subnotes/03_DataProcessing/db-integrity-constraints" >}}) | 데이터베이스의 정확성·일관성·유효성을 DBMS 수준에서 강제 보장하는 규칙의 총칭이다. 그중 참조 무결성은 외래키(FK)가 부모 기본키(PK)에 존재하거나 NULL이 되도록 제약해 고아 레코드를 방지한다. |
| 5 | **A** | [DB 인덱스: 클러스터드 vs 논클러스터드]({{< relref "/docs/subnotes/03_DataProcessing/db-index-structures" >}}) | 컬럼값과 행 위치를 매핑해 검색 속도를 높이는 자료구조로, 키 순서로 데이터 행을 보관하는 클러스터드와 별도 구조에 행 위치자(RID·PK)를 저장하는 논클러스터드 인덱스로 나뉜다. |
| 6 | **A** | [DB 파티셔닝 및 샤딩]({{< relref "/docs/subnotes/03_DataProcessing/db-partitioning-sharding" >}}) | 단일 DBMS 내부에서 대용량 테이블을 논리적으로 분할해 관리·조회 효율을 높이는 기술이 파티셔닝이다. 샤딩은 수평 확장(Scale-out)을 위해 데이터를 여러 독립 물리 노드에 분산 저장하는 기술이다. |
| 7 | **A** | [DB 회복 기법 및 ARIES]({{< relref "/docs/subnotes/03_DataProcessing/db-recovery-aries" >}}) | 트랜잭션 장애 시 WAL(Write-Ahead Logging) 원칙과 비휘발성 로그를 활용해 장애 이전의 일관된 상태(ACID 지속성)로 복구하는 기술과 표준 알고리즘(ARIES)이다. |
| 8 | **A** | [NoSQL 유형, 모델링 패턴, 인메모리/그래프 DB]({{< relref "/docs/subnotes/03_DataProcessing/nosql-types-modeling" >}}) | 비관계형 모델·분산 확장에 초점을 둔 NoSQL 4대 유형과 Query-Driven 모델링, ACID·수평확장을 결합한 NewSQL·인메모리·그래프 DB 체계이다. |
| 9 | **A** | [TEXT2SQL: 자연어의 SQL 변환]({{< relref "/docs/subnotes/03_DataProcessing/text2sql" >}}) | 사용자의 자연어 질의를 SQL 문장으로 자동 변환해 주는 기술이다. LLM 기반의 스키마 이해와 의도 파악을 통해 비전문가도 데이터베이스를 직접 조회하게 만드는 데이터 민주화(Data Democratization)의 핵심 기술이다. |
| 10 | **A** | [관계대수, SQL JOIN, 옵티마이저]({{< relref "/docs/subnotes/03_DataProcessing/sql-join-optimizer" >}}) | 릴레이션 연산을 정의하는 절차적 언어 관계대수와 SQL 논리·물리 JOIN 알고리즘, 그리고 선언형 SQL을 최소 비용 실행계획으로 변환하는 옵티마이저 체계이다. |
| 11 | **A** | [기계학습 기초와 KNN·K-means·DBSCAN 비교]({{< relref "/docs/subnotes/03_DataProcessing/ml-basics-knn-kmeans-dbscan" >}}) | 데이터에서 패턴을 학습해 예측·군집화하는 기계학습 체계로, K개 이웃 다수결 지도학습 K-NN과 중심 기반 K-means·밀도 기반 DBSCAN 비지도 군집화를 비교한다. |
| 12 | **A** | [기계학습 성능평가 지표]({{< relref "/docs/subnotes/03_DataProcessing/ml-performance-metrics" >}}) | 분류 모델의 실제·예측값을 TP·FP·FN·TN으로 집계한 혼동행렬을 기반으로 정밀도·재현율·F1-Score와 ROC·PR 곡선을 산출해 평가·튜닝하는 기법이다. |
| 13 | **A** | [데이터 품질관리 및 ISO 8000]({{< relref "/docs/subnotes/03_DataProcessing/data-quality-iso8000" >}}) | 데이터 자산의 신뢰성과 정합성을 유지하는 품질관리·거버넌스 체계로, 데이터 자체와 관리 프로세스를 평가하는 국제표준 ISO 8000을 기반으로 수행한다. |
| 14 | **A** | [벡터 데이터베이스와 HNSW/IVF 검색 알고리즘]({{< relref "/docs/subnotes/03_DataProcessing/vector-database-hnsw-ivf" >}}) | 고차원 실수 벡터(임베딩)를 저장하고 의미적 유사도 기준으로 **ANN(근사 최근접 이웃) 검색**을 수행하는 LLM 및 RAG 기반 AI 특화 데이터베이스 기술 |
| 15 | **A** | [분산 데이터베이스의 CAP 및 PACELC 이론]({{< relref "/docs/subnotes/03_DataProcessing/db-cap-pacelc" >}}) | CAP 정리는 네트워크 분할(P) 시 일관성(C)과 가용성(A) 중 하나를 택해야 한다는 이론이며, PACELC 정리는 평상시(E) 지연시간(L)과 일관성(C)의 트레이드오프까지 확장 명시한다. |
| 16 | **A** | [비지도 군집분석: SOM과 실루엣 계수]({{< relref "/docs/subnotes/03_DataProcessing/clustering-som-silhouette" >}}) | 경쟁 학습으로 고차원 데이터의 위상을 보존하며 2D 격자에 투영하는 비지도 신경망인 SOM과, 군집 내 응집도와 군집 간 분리도를 정량화해 클러스터링 품질을 평가하는 실루엣 계수를 다룬다. |
| 17 | **A** | [시계열 데이터 이상치 탐지]({{< relref "/docs/subnotes/03_DataProcessing/time-series-anomaly-detection" >}}) | 시간 순서대로 수집되는 데이터에서 정상 패턴을 벗어난 비정상 관측값을 실시간으로 식별하는 분석 기법이다. 설비 예지보전·금융 사기·네트워크 침입 탐지 등 신속한 이상 감지가 필요한 영역에 활용한다. |
| 18 | **A** | [시계열 분석: 정상성과 AR·MA·ARIMA]({{< relref "/docs/subnotes/03_DataProcessing/time-series-analysis-arima" >}}) | 연도·분기·월별 등 시간 순서로 관측된 자료를 정상성(Stationary) 가정 하에 분석해 미래를 예측하는 통계 기법이다. AR·MA·ARIMA 모형을 활용해 추세·계절·순환·불규칙 요인을 분해하고 모델링한다. |
| 19 | **A** | [정적 SQL과 동적 SQL]({{< relref "/docs/subnotes/03_DataProcessing/static-dynamic-sql" >}}) | 컴파일 시점에 SQL문이 확정되어 실행계획을 캐시·재사용하는 정적 SQL과, 런타임에 SQL 문자열을 조립·파싱해 실행하는 동적 SQL을 비교한다. 동적 SQL은 유연성이 높지만 성능과 SQL 인젝션 보안 위험이 상반된다. |
| 20 | **A** | [합성데이터 (Synthetic Data)]({{< relref "/docs/subnotes/03_DataProcessing/synthetic-data" >}}) | 실제 데이터를 직접 사용하지 않고 생성 모델로 원본의 통계적 분포와 상관관계를 모사해 인공적으로 생성한 데이터이다. 개인정보 보호 규제와 실데이터 확보 난제를 동시에 해결하는 대안으로 주목받는다. |
| 21 | B | [SVM: 마진 분류와 커널 트릭]({{< relref "/docs/subnotes/03_DataProcessing/svm-classification" >}}) | 클래스 간 마진(결정경계와 서포트 벡터의 거리)을 최대화하는 최적 초평면을 탐색하는 지도학습 이진 분류 알고리즘이다. 선형 분리가 어려운 데이터는 커널 트릭으로 고차원 공간에 매핑해 비선형 분류로 확장한다. |
| 22 | B | [k-fold 교차검증과 머신러닝 모델 평가 절차]({{< relref "/docs/subnotes/03_DataProcessing/kfold-cross-validation" >}}) | 전체 데이터를 k개 폴드로 나누어 각 폴드를 1회씩 검증셋, 나머지를 학습셋으로 k번 반복 평가해 일반화 성능을 안정적으로 추정하는 기법이다. 회귀(MAE·RMSE·R²) 및 분류(F1·ROC-AUC) 지표와 결합한다. |
| 23 | B | [공간 데이터베이스: 공간 연산자와 R-Tree 인덱스]({{< relref "/docs/subnotes/03_DataProcessing/spatial-database-gis" >}}) | 점·선·면 등 공간 객체(Geometry)와 위상관계를 OGC Simple Features 표준으로 저장·분석하는 전문 DB이다. OGC 공간 연산자와 MBR 계층 기반의 R-Tree·R+-Tree·R*-Tree 인덱스를 포함한다. |
| 24 | B | [공공데이터 품질인증]({{< relref "/docs/subnotes/03_DataProcessing/public-data-quality-certification" >}}) | 공공데이터법 제22조(공공데이터의 품질관리) 및 시행령 제17조에 근거해 행정안전부(NIA 위탁)가 공공기관 보유 데이터의 품질 수준을 심사·인증하는 제도이다. 공공데이터의 신뢰성과 민간·공공 활용성을 높이는 데 목적이 있다. |
| 25 | B | [기본 자료구조: 연결 리스트와 이진 탐색 트리]({{< relref "/docs/subnotes/03_DataProcessing/basic-data-structures" >}}) | 노드와 포인터로 동적 연결해 삽입·삭제가 O(1)인 선형 자료구조 연결리스트와, 왼쪽<부모<오른쪽 정렬 규칙으로 평균 O(log n) 고속 탐색을 지원하는 비선형 이진 탐색 트리(BST) |
| 26 | B | [데이터 가치평가]({{< relref "/docs/subnotes/03_DataProcessing/data-valuation" >}}) | 데이터 거래와 활용 시 자산의 경제적 가치를 비용·시장·수익·옵션 접근법으로 객관적으로 산정하는 평가 체계이다. 2022년 데이터산업진흥법 시행과 함께 데이터 거래 활성화를 위해 제도화되었다. |
| 27 | B | [데이터 레이크와 데이터 패브릭]({{< relref "/docs/subnotes/03_DataProcessing/data-lake-data-fabric" >}}) | 스키마 없이 원천 데이터를 대용량 저장하는 데이터 레이크와, 온프레미스·클라우드·하이브리드 등 이기종 환경의 데이터를 능동적 메타데이터와 AI·ML로 통합 관리·분석하는 데이터 패브릭 아키텍처이다. |
| 28 | B | [데이터 모델링 및 정규화]({{< relref "/docs/subnotes/03_DataProcessing/db-normalization" >}}) | 데이터 중복을 제거해 삽입·삭제·수정 이상현상을 방지하는 단계적 설계 기법이 정규화이다. 반대로 반정규화는 조회 성능과 개발 편의를 높이기 위해 무결성을 일부 양보하고 의도적으로 중복을 허용하는 기술이다. |
| 29 | B | [데이터 모델링: ERD, 슈퍼/서브타입, 식별자 관계]({{< relref "/docs/subnotes/03_DataProcessing/data-modeling-erd-relationship" >}}) | 업무 규칙을 개체·속성·관계의 ERD로 도출하고 PK·FK 기반 테이블로 변환하는 관계형 데이터 모델링이다. 슈퍼·서브타입 상속 구조 설계와 부모 PK가 자식 PK로 전이되는 식별자·비식별자 관계 선택을 포함한다. |
| 30 | B | [데이터 분석 Flow: EDA-전처리-모델링-평가]({{< relref "/docs/subnotes/03_DataProcessing/data-analysis-flow-eda" >}}) | 탐색적 데이터 분석(EDA)·전처리·모델링·평가가 순환 연결되어 인사이트와 비즈니스 가치를 창출하는 체계적 분석 프로세스이다. 지도·비지도학습 기법 선택과 모델 평가지표 활용을 포함한다. |
| 31 | B | [데이터 옵저버빌리티와 데이터 늪]({{< relref "/docs/subnotes/03_DataProcessing/data-observability-swamp" >}}) | 데이터 파이프라인의 상태·품질·흐름을 실시간으로 이해하고 진단하는 능력이 데이터 관측가능성이다. 반면 데이터 늪은 거버넌스 부재로 데이터 레이크가 품질·접근성·신뢰성을 잃어 활용 가치가 없어진 상태이다. |
| 32 | B | [데이터베이스 ANSI/SPARC 3단계 아키텍처]({{< relref "/docs/subnotes/03_DataProcessing/db-ansi-sparc-architecture" >}}) | 1975년 ANSI 산하 SPARC 위원회가 정의한 DBMS 표준 구조로, 데이터를 외부(사용자)·개념(전사)·내부(물리 저장)의 3단계로 추상화한다. 계층 간 사상(Mapping)으로 데이터 독립성을 보장한다. |
| 33 | B | [데이터옵스(DataOps)와 데브옵스(DevOps) 비교]({{< relref "/docs/subnotes/03_DataProcessing/dataops-vs-devops" >}}) | 데이터 수집부터 정제·분석·제공까지의 전체 데이터 파이프라인에 애자일·데브옵스·통계적 공정관리(SPC)를 적용해 데이터 전달 속도와 품질·거버넌스를 동시에 높이는 자동화 운영 방법론 |
| 34 | B | [랜덤 샘플링과 필터링 기법]({{< relref "/docs/subnotes/03_DataProcessing/sampling-filtering-techniques" >}}) | 빅데이터 스트림 급증으로 전체 처리가 어려운 환경에서 모집단 대표성을 확보하도록 동일 확률로 표본을 추출하는 랜덤 샘플링 기법이다. 활용 목적에 맞는 유의미한 데이터만 선별해 품질을 높이는 필터링 기법을 함께 다룬다. |
| 35 | B | [블룸 필터 (Bloom Filter)]({{< relref "/docs/subnotes/03_DataProcessing/bloom-filter" >}}) | 극소량의 메모리로 원소의 미포함은 확실히, 포함 여부는 가능성으로 판별하는 확률적 자료구조이다. 오탐(False Positive)은 발생할 수 있으나 이론상 미탐(False Negative)은 발생하지 않는다(단, 구현·삭제 변형 시 예외 유의). |
| 36 | B | [아웃라이어(이상치) 탐지]({{< relref "/docs/subnotes/03_DataProcessing/outlier-detection" >}}) | 통계적으로 평균 ±2σ(3σ) 범위를 벗어나는 등 다른 데이터와 현저히 다른 패턴을 보이는 관측값을 탐지하는 기법이다. 금융 사기나 장비 고장 감지처럼 이상치 자체가 분석 목표가 되는 영역에 활용한다. |
| 37 | B | [앙상블 기법: 배깅·부스팅·랜덤포레스트]({{< relref "/docs/subnotes/03_DataProcessing/ensemble-bagging-boosting-randomforest" >}}) | 다수의 예측 모형을 학습시켜 결과를 종합함으로써 단일 모형보다 신뢰성을 높이고 과적합을 줄이는 기계학습 기법이다. 데이터 샘플링 기반의 배깅·부스팅과 변수 샘플링을 결합한 랜덤포레스트가 대표적이다. |
| 38 | B | [연관 규칙 분석: 지지도·신뢰도·향상도]({{< relref "/docs/subnotes/03_DataProcessing/association-rule-analysis" >}}) | 트랜잭션 데이터에서 항목 간 동시 출현 패턴을 지지도·신뢰도·향상도로 정량화해 규칙을 도출하는 데이터마이닝 기법이다. 장바구니 분석과 상품 추천 시스템 등에 활용된다. |
| 39 | B | [오픈소스 DBMS 전환 및 마이그레이션]({{< relref "/docs/subnotes/03_DataProcessing/opensource-dbms-migration" >}}) | 비용 절감과 벤더 종속성 탈피를 위해 상용 DBMS(Oracle 등)를 오픈소스 DBMS(PostgreSQL, MySQL 등)로 전환하는 작업이다. SQL 방언과 데이터 타입 차이에 따른 이기종 전환 복잡성 관리가 핵심이다. |
| 40 | B | [이미지 데이터 어노테이션]({{< relref "/docs/subnotes/03_DataProcessing/data-annotation" >}}) | AI·ML 모델 학습을 위해 원시 이미지에 레이블·메타데이터·주석을 부착하는 데이터 전처리 작업이다. 분류·탐지·분할 등 컴퓨터 비전 모델의 정확도와 품질을 좌우하는 핵심 과정이다. |
| 41 | B | [확장성 해싱과 다차원 색인구조]({{< relref "/docs/subnotes/03_DataProcessing/hashing-multidimensional-index" >}}) | 전체 재해싱 없이 디렉토리와 버킷 분할만으로 해시 테이블을 동적 확장하는 기법이 확장성 해싱이다. 다차원 색인구조는 2차원 이상 공간 데이터나 고차원 벡터를 효율적으로 탐색하기 위한 색인 기법이다. |
| 42 | C | [CRUD 매트릭스 (데이터 모델링 상관 분석)]({{< relref "/docs/subnotes/03_DataProcessing/crud-matrix-data-modeling" >}}) | 데이터 모델링의 엔티티(행)와 업무 프로세스(열) 간 데이터 생성(C)·조회(R)·수정(U)·삭제(D) 관계를 표로 교차 검증해 모델 누락·불일치를 식별하고 시스템 범위를 확정하는 상관 분석 기법 |
| 43 | C | [DB 서버 용량 산정]({{< relref "/docs/subnotes/03_DataProcessing/db-capacity-planning" >}}) | 예상 업무량과 데이터 증가율을 분석해 CPU·메모리·디스크·네트워크가 SLA를 만족하는 최적 하드웨어 규모를 사전 산정하는 공학 프로세스이다. 건수·증가율·보존기간을 바탕으로 TPS, CPU, 메모리, 디스크 순으로 산출한다. |
| 44 | C | [ELK 스택 (Elasticsearch, Logstash, Kibana)]({{< relref "/docs/subnotes/03_DataProcessing/elk-stack-observability" >}}) | 분산 검색엔진 Elasticsearch, 로그 수집·변환 파이프라인 Logstash, 시각화 대시보드 Kibana를 결합해 대규모 시스템 로그와 비정형 데이터를 실시간 수집·검색·분석하는 오픈소스 플랫폼 |
| 45 | C | [LDW와 DW 다차원 모델링: Star/Snowflake Schema]({{< relref "/docs/subnotes/03_DataProcessing/dw-ldw-dimensional-modeling" >}}) | 기존 EDW와 하둡을 통합해 정형·비정형 데이터를 물리적 재배치 없이 조회하는 아키텍처가 LDW이다. 다차원 모델링은 사실 테이블과 차원 테이블 관계로 Star·Snowflake 스키마 등 OLAP 최적화 구조를 설계한다. |
| 46 | C | [LSM-Tree (Log-Structured Merge-Tree)]({{< relref "/docs/subnotes/03_DataProcessing/lsm-tree" >}}) | 쓰기 요청을 메모리 버퍼에 누적한 뒤 정렬된 디스크 파일로 일괄 병합해 랜덤 쓰기를 순차 쓰기로 전환하는 자료구조이다. 쓰기 처리량을 극대화해 Cassandra·RocksDB·LevelDB·HBase 등 NoSQL의 핵심 엔진으로 쓰인다. |
| 47 | C | [OLAP vs OLTP: 비교와 분리운영]({{< relref "/docs/subnotes/03_DataProcessing/olap-oltp-comparison" >}}) | 대량 데이터의 다차원 분석 뷰를 제공하는 OLAP과 실시간 거래 데이터를 정확히 처리하는 OLTP의 특성을 비교하는 체계이다. 서로 다른 워크로드와 성능 요구사항 때문에 운영 DB와 분석 DB(DW)를 분리 운영한다. |
| 48 | C | [과적합과 과소적합]({{< relref "/docs/subnotes/03_DataProcessing/overfitting-underfitting" >}}) | 훈련 데이터의 노이즈까지 암기해 새 데이터 일반화에 실패하는 과적합과, 모델이 너무 단순해 핵심 패턴조차 배우지 못하는 과소적합을 다룬다. 두 현상은 기계학습에서 편향과 분산 트레이드오프의 양극단을 이룬다. |
| 49 | C | [데이터 분석 거버넌스: CoA·준비도·성숙도]({{< relref "/docs/subnotes/03_DataProcessing/data-analysis-governance-maturity" >}}) | 전사 데이터 분석 정책·표준·조직·프로세스를 구축하는 관리 체계이다. CoA 중심의 5대 구성요소(프로세스·인력·조직·수준진단·교육)와 준비도(6기준)·성숙도(4단계) 진단 모델을 포함한다. |
| 50 | C | [데이터마이닝 방법론: CRISP-DM과 SEMMA]({{< relref "/docs/subnotes/03_DataProcessing/crisp-dm-semma" >}}) | 데이터마이닝 수행 과정을 표준화한 절차 모델로, SAS가 개발한 5단계 기술 중심의 SEMMA와 유럽 컨소시엄(SPSS, NCR)의 4레벨·6단계 비즈니스 중심 CRISP-DM이 대표적이다. |
| 51 | C | [데이터베이스 튜닝]({{< relref "/docs/subnotes/03_DataProcessing/db-performance-tuning" >}}) | 데이터베이스 성능 병목을 체계적으로 진단·제거해 최소 비용으로 최대 성능을 달성하는 최적화 활동이다. 조사·적용·검증의 3단계와 설계, 애플리케이션, 서버, 시스템의 4계층 우선순위 절차로 수행한다. |
| 52 | C | [분산 데이터베이스의 투명성]({{< relref "/docs/subnotes/03_DataProcessing/distributed-db-transparency" >}}) | 물리적으로 여러 노드에 분산된 데이터베이스를 사용자가 단일 중앙 DB처럼 인식·접근할 수 있도록 위치·분할·복제·병행·장애 등 분산 환경의 복잡성을 은닉하는 핵심 설계 속성 |
| 53 | C | [빅데이터 시각화]({{< relref "/docs/subnotes/03_DataProcessing/bigdata-visualization" >}}) | 대용량·다양·고속의 빅데이터를 차트·그래프·지도·대시보드 등 직관적 시각 형태로 표현해 숨겨진 패턴과 이상 징후를 빠르게 파악하고 데이터 기반 의사결정을 지원하는 분석·표현 기술 |
| 54 | C | [빅데이터 플랫폼 아키텍처: 람다·카파·하둡·카프카]({{< relref "/docs/subnotes/03_DataProcessing/bigdata-platform-lambda-kappa-kafka" >}}) | 대용량·다양·고속 데이터를 처리 엔진 조합(폴리글랏 프로세싱)으로 다루는 빅데이터 플랫폼 체계이다. 배치와 스트림을 병행하는 람다, 스트림 단일의 카파 아키텍처와 하둡(HDFS)·카프카를 포괄한다. |
| 55 | C | [소셜 네트워크 분석(SNA): 속성과 Centrality]({{< relref "/docs/subnotes/03_DataProcessing/sna-social-network-analysis" >}}) | 사회연결망 이론을 바탕으로 소셜 네트워크의 형태·연결 구조·연결 강도를 계량화해 분석하는 비정형 데이터마이닝 기법이다. 중심성 지표 등을 통해 특정 구성원과 네트워크 전체의 영향력을 도출한다. |
| 56 | C | [스택과 큐: 입출력 원리와 순환큐 구현]({{< relref "/docs/subnotes/03_DataProcessing/stack-queue-linear-structures" >}}) | 한쪽 끝(Top)에서 삽입·삭제하는 후입선출(LIFO) 스택과, Rear 삽입·Front 삭제의 선입선출(FIFO) 큐를 다루는 선형 자료구조이다. 순환 큐는 모듈러 연산으로 선형 큐의 가공 오버플로우를 해결한다. |
| 57 | C | [연합학습과 전이학습]({{< relref "/docs/subnotes/03_DataProcessing/federated-transfer-learning" >}}) | 원본 데이터를 이동하지 않고 로컬 학습 가중치만 서버로 집계해 통합 모델을 만드는 분산 학습이 연합학습이다. 전이학습은 기존 모델의 가중치를 관련 타겟 태스크에 재사용해 적은 데이터로 고성능을 달성한다. |
| 58 | C | [의사결정나무: 형성절차와 지니·엔트로피 지수]({{< relref "/docs/subnotes/03_DataProcessing/decision-tree-gini-entropy" >}}) | 속성별 분할 기준으로 데이터를 재귀 분할하는 지도학습 기법이다. CART는 분류에 지니 지수·회귀에 오차 기준을, C4.5는 엔트로피에서 도출한 정보이득률을 사용한다. |
| 59 | C | [추천 시스템 (콘텐츠 기반·협업 필터링·행렬분해)]({{< relref "/docs/subnotes/03_DataProcessing/recommender-system-cf-mf" >}}) | 사용자의 과거 행동 이력(클릭·구매·평점)과 아이템 속성을 분석해 개인에게 가장 적합한 상품·콘텐츠를 예측·제시하는 기계학습 기반 개인화 추천 시스템 |
| 60 | C | [텍스트 마이닝과 오피니언 마이닝: 비정형 데이터 분석]({{< relref "/docs/subnotes/03_DataProcessing/text-mining-opinion-mining" >}}) | 비정형 텍스트에서 자연어처리(NLP)로 패턴과 정보를 추출하는 텍스트 마이닝과, 긍·부정 감성 판별에 특화된 오피니언 마이닝을 다룬다. 귀납적(데이터 주도) 데이터마이닝과 연역적(가설 주도) 통계분석의 차이도 포함한다. |
