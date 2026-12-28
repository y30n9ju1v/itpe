---
title: "데이터처리 앵커노트"
weight: 3
tags: ["앵커노트", "데이터처리", "백지훈련", "1교시"]
draft: false
---

# 데이터처리 — 3줄 앵커노트 (60개)

> **분포**: **A급 20개** · B급 21개 · C급 19개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 3어절(목적·수단·유형) ② 구성도(네모 3개) ③ 키워드 3개**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(완성형 정의 문장과 두음은 링노트에서 반복 암기)*

## A급 — 매일 2분 착화 (최우선) (20개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] AI 학습용 데이터 품질관리</strong></summary>

- **1. 정의 3어절**: `목적: 폐기·재활용` · `수단: 대규모성·다양성·대표성` · `유형: 활동`
- **2. 구성도 (네모 3개)**: `[기획]  →  [어노테이션]  →  [폐기·재활용]`
- **3. 키워드 (3개)**: `대규모성·다양성·대표성·레이블·균형성·시의성` · `Inter-Annotator Agreement` · `개념 드리프트`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/ai-training-data-quality" >}})

</details>

<details>
<summary><strong>02. [A] CNN과 RNN 비교</strong></summary>

- **1. 정의 3어절**: `목적: 신경망이 CNN이다` · `수단: 합성곱 연산` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[CNN]  ↔  [RNN]  →  [비교축: 핵심연산·데이터특성·주요한계]`
- **3. 키워드 (3개)**: `합성곱(Convolution)` · `Pooling` · `순환(Recurrence)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/cnn-vs-rnn" >}})

</details>

<details>
<summary><strong>03. [A] DB 동시성 제어 및 격리수준</strong></summary>

- **1. 정의 3어절**: `목적: 복귀 등 이상현상 방지` · `수단: 갱·현·모·이·격리수준` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[동시 트랜잭션]  →  [Lock·MVCC·격리수준]  →  [이상현상·충돌 방지]`
- **3. 키워드 (3개)**: `갱·현·모·이` · `격리수준(미·확·반·직)` · `2PL (Two-Phase Locking)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-concurrency-control" >}})

</details>

<details>
<summary><strong>04. [A] DB 무결성 제약조건 및 참조 무결성</strong></summary>

- **1. 정의 3어절**: `목적: 정확성·일관성 보장` · `수단: 도메인 무결성·개체 무결성` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[삽입·수정·삭제]  →  [도메인·개체·참조 제약]  →  [정확성·일관성 보장]`
- **3. 키워드 (3개)**: `도메인 무결성` · `개체 무결성` · `참조 무결성`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-integrity-constraints" >}})

</details>

<details>
<summary><strong>05. [A] DB 인덱스: 클러스터드 vs 논클러스터드</strong></summary>

- **1. 정의 3어절**: `목적: 자료구조이다` · `수단: B+Tree·물리적 정렬` · `유형: 구조`
- **2. 구성도 (네모 3개)**: `[클러스터드 인덱스]  ↔  [논클러스터드 인덱스]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `B+Tree` · `물리적 정렬` · `RID`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-index-structures" >}})

</details>

<details>
<summary><strong>06. [A] DB 파티셔닝 및 샤딩</strong></summary>

- **1. 정의 3어절**: `목적: 확장성·병렬처리` · `수단: 대용량 테이블을 논리적` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[대용량 테이블·DB]  →  [Partition / Shard Key 분산]  →  [확장성·병렬처리]`
- **3. 키워드 (3개)**: `수직/수평 파티셔닝` · `범·해·리·컴` · `샤드 키(Shard Key)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-partitioning-sharding" >}})

</details>

<details>
<summary><strong>07. [A] DB 회복 기법 및 ARIES</strong></summary>

- **1. 정의 3어절**: `목적: 로그와 WAL 원칙 활용` · `수단: 비휘발성 로그와 WAL 원칙` · `유형: 알고리즘`
- **2. 구성도 (네모 3개)**: `[WAL·체크포인트]  →  [Analysis·Redo·Undo]  →  [장애복구·일관성]`
- **3. 키워드 (3개)**: `WAL(Write-Ahead Logging)` · `Steal/No-Force 정책` · `ARIES 3단계(분·리·언)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-recovery-aries" >}})

</details>

<details>
<summary><strong>08. [A] NoSQL 유형, 모델링 패턴, 인메모리/그래프 DB</strong></summary>

- **1. 정의 3어절**: `목적: 패턴별 모델링` · `수단: 일관성·트랜잭션 수준은 제품별` · `유형: 모델`
- **2. 구성도 (네모 3개)**: `[비정형·대규모 데이터]  →  [Key-Value·문서·컬럼·그래프]  →  [패턴별 모델링]`
- **3. 키워드 (3개)**: `ACID vs BASE` · `Document/Key-Value/Column-family/Graph` · `Query-Driven 모델링`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/nosql-types-modeling" >}})

</details>

<details>
<summary><strong>09. [A] TEXT2SQL: 자연어의 SQL 변환</strong></summary>

- **1. 정의 3어절**: `목적: 결과 반환` · `수단: LLM·스키마 인식` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[자연어 질의]  →  [SQL 쿼리 생성]  →  [결과 반환]`
- **3. 키워드 (3개)**: `LLM` · `스키마 인식` · `의도 파악`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/text2sql" >}})

</details>

<details>
<summary><strong>10. [A] 관계대수, SQL JOIN, 옵티마이저</strong></summary>

- **1. 정의 3어절**: `목적: 실행 계획` · `수단: 순수관계연산·일반집합연산` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[관계대수]  →  [SQL 파싱]  →  [실행 계획]`
- **3. 키워드 (3개)**: `순수관계연산(σ/π/⋈/÷)` · `일반집합연산(∪/∩/-/×)` · `논리적 JOIN`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/sql-join-optimizer" >}})

</details>

<details>
<summary><strong>11. [A] 기계학습 기초와 KNN·K-means·DBSCAN 비교</strong></summary>

- **1. 정의 3어절**: `목적: 기계학습의 대표 알고리즘 체계이다` · `수단: 지도/비지도/강화학습·K-NN` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[KNN: 지도 분류]  ↔  [K-means·DBSCAN: 군집]  →  [데이터별 선택]`
- **3. 키워드 (3개)**: `지도/비지도/강화학습` · `K-NN` · `K-means`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/ml-basics-knn-kmeans-dbscan" >}})

</details>

<details>
<summary><strong>12. [A] 기계학습 성능평가 지표</strong></summary>

- **1. 정의 3어절**: `목적: 예측 성능을 객관적으로 평가하기` · `수단: 예측 성능을 객관적` · `유형: 모델`
- **2. 구성도 (네모 3개)**: `[혼동행렬 TP·FP·FN·TN]  →  [정밀도·재현율·F1]  →  [ROC·AUC 평가]`
- **3. 키워드 (3개)**: `Confusion Matrix` · `정확도` · `정밀도`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/ml-performance-metrics" >}})

</details>

<details>
<summary><strong>13. [A] 데이터 품질관리 및 ISO 8000</strong></summary>

- **1. 정의 3어절**: `목적: 데이터 가치 증대 및 신뢰성 확보` · `수단: 품질 차원·ISO 8000` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[비즈니스 데이터 요건]  →  [데이터 프로파일링]  →  [데이터 가치 증대 및 신뢰성 확보]`
- **3. 키워드 (3개)**: `품질 차원(유·일·정·유·일·접)` · `ISO 8000 (구·의·적)` · `데이터 프로파일링`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-quality-iso8000" >}})

</details>

<details>
<summary><strong>14. [A] 벡터 데이터베이스와 HNSW/IVF 검색 알고리즘</strong></summary>

- **1. 정의 3어절**: `목적: 고차원 실수 벡터 저장` · `수단: ANN·HNSW` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[HNSW]  ↔  [IVF]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `ANN` · `HNSW` · `IVF`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/vector-database-hnsw-ivf" >}})

</details>

<details>
<summary><strong>15. [A] 분산 데이터베이스의 CAP 및 PACELC 이론</strong></summary>

- **1. 정의 3어절**: `목적: 가용성 중 하나 선택` · `수단: 일·가·분·PC/EC vs PA/EL` · `유형: 정리`
- **2. 구성도 (네모 3개)**: `[Partition 발생: A↔C]  →  [Else 정상: L↔C]  →  [시스템 트레이드오프]`
- **3. 키워드 (3개)**: `일·가·분` · `PC/EC vs PA/EL` · `Eventual Consistency`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-cap-pacelc" >}})

</details>

<details>
<summary><strong>16. [A] 비지도 군집분석: SOM과 실루엣 계수</strong></summary>

- **1. 정의 3어절**: `목적: 군집 간 분리도 정량화` · `수단: BMU·경쟁 학습` · `유형: 분석기법`
- **2. 구성도 (네모 3개)**: `[SOM]  ↔  [MLP/BP 신경망]  →  [비교축: 목적]`
- **3. 키워드 (3개)**: `BMU(Best Matching Unit)` · `경쟁 학습` · `위상 보존`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/clustering-som-silhouette" >}})

</details>

<details>
<summary><strong>17. [A] 시계열 데이터 이상치 탐지</strong></summary>

- **1. 정의 3어절**: `목적: 스트리밍 온라인학습/슬라이딩윈도우` · `수단: 비정상 관측값을 실시간` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[정상패턴 학습]  →  [실측값 vs 예측·복원값 잔차비교]  →  [스트리밍 온라인학습/슬라이딩윈도우]`
- **3. 키워드 (3개)**: `점/문맥적/집단적 이상치` · `개념드리프트` · `STL분해`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/time-series-anomaly-detection" >}})

</details>

<details>
<summary><strong>18. [A] 시계열 분석: 정상성과 AR·MA·ARIMA</strong></summary>

- **1. 정의 3어절**: `목적: 하에 분석해 미래 예측` · `수단: 시간 순서` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[AR 모형]  ↔  [MA 모형]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `정상성(Stationary)` · `AR(자기회귀)` · `MA(이동평균)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/time-series-analysis-arima" >}})

</details>

<details>
<summary><strong>19. [A] 정적 SQL과 동적 SQL</strong></summary>

- **1. 정의 3어절**: `목적: 런타임에 SQL 문자열 조립·파싱` · `수단: PreparedStatem·EXECUTE` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[정적 SQL]  ↔  [동적 SQL]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `PreparedStatement` · `EXECUTE IMMEDIATE` · `실행 계획 재사용`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/static-dynamic-sql" >}})

</details>

<details>
<summary><strong>20. [A] 합성데이터 (Synthetic Data)</strong></summary>

- **1. 정의 3어절**: `목적: 통계적 분포와 상관관계 모사` · `수단: 않고 생성 모델` · `유형: 분포`
- **2. 구성도 (네모 3개)**: `[실데이터 분포·상관관계 학습]  →  [합성데이터 생성]  →  [AI학습데이터 활용]`
- **3. 키워드 (3개)**: `GAN` · `VAE` · `확산모델(Diffusion)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/synthetic-data" >}})

</details>

## B급 — 주 2~3회 확장 (21개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>21. [B] SVM: 마진 분류와 커널 트릭</strong></summary>

- **1. 정의 3어절**: `목적: 최적 초평면 탐색` · `수단: 마진·서포트 벡터` · `유형: 알고리즘`
- **2. 구성도 (네모 3개)**: `[하드 마진]  ↔  [소프트 마진]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `마진(Margin)` · `서포트 벡터` · `하드/소프트 마진`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/svm-classification" >}})

</details>

<details>
<summary><strong>22. [B] k-fold 교차검증과 머신러닝 모델 평가 절차</strong></summary>

- **1. 정의 3어절**: `목적: 기법이다` · `수단: 데이터를 k개 폴드` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[일반 k-fold]  ↔  [Stratified k-fold]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `k-fold` · `Stratified k-fold` · `Leave-One-Out`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/kfold-cross-validation" >}})

</details>

<details>
<summary><strong>23. [B] 공간 데이터베이스: 공간 연산자와 R-Tree 인덱스</strong></summary>

- **1. 정의 3어절**: `목적: GIS 질의·분석` · `수단: Simple Features 표준` · `유형: 표준`
- **2. 구성도 (네모 3개)**: `[공간 객체·좌표]  →  [R-Tree 필터·공간연산]  →  [GIS 질의·분석]`
- **3. 키워드 (3개)**: `OGC Simple Features` · `Geometry` · `MBR`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/spatial-database-gis" >}})

</details>

<details>
<summary><strong>24. [B] 공공데이터 품질인증</strong></summary>

- **1. 정의 3어절**: `목적: 데이터의 품질 수준 심사·인증` · `수단: 공공데이터법 제22조·데이터산업법 제20조` · `유형: 제도`
- **2. 구성도 (네모 3개)**: `[신청]  →  [인증서 발급]  →  [개방수준]`
- **3. 키워드 (3개)**: `공공데이터법 제22조·시행령 제17조` · `데이터산업법 제20조(DQ인증)` · `NIA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/public-data-quality-certification" >}})

</details>

<details>
<summary><strong>25. [B] 기본 자료구조: 연결 리스트와 이진 탐색 트리</strong></summary>

- **1. 정의 3어절**: `목적: 고속 탐색 지원` · `수단: 노드와 포인터` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[배열 리스트]  ↔  [연결 리스트]  →  [비교축: 메모리·적합]`
- **3. 키워드 (3개)**: `단순·이중·원형 연결(단·이·원)` · `포인터` · `중위 순회`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/basic-data-structures" >}})

</details>

<details>
<summary><strong>26. [B] 데이터 가치평가</strong></summary>

- **1. 정의 3어절**: `목적: 거래·자산·투자 의사결정` · `수단: 가치를 비용·시장·수익·옵션 접근법` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[데이터 범위·권리 식별]  →  [비용·수익·시장가치 산정]  →  [거래·자산·투자 의사결정]`
- **3. 키워드 (3개)**: `비경합성` · `데이터산업진흥법` · `비용/시장/수익/옵션 접근법`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-valuation" >}})

</details>

<details>
<summary><strong>27. [B] 데이터 레이크와 데이터 패브릭</strong></summary>

- **1. 정의 3어절**: `목적: 데이터 레이크와` · `수단: 능동적 메타데이터와 AI·ML` · `유형: 아키텍처`
- **2. 구성도 (네모 3개)**: `[데이터 레이크]  ↔  [데이터 패브릭]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `Schema on Read` · `Data Swamp` · `데이터 카탈로그`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-lake-data-fabric" >}})

</details>

<details>
<summary><strong>28. [B] 데이터 모델링 및 정규화</strong></summary>

- **1. 정의 3어절**: `목적: 단계적 설계 기법이 정규화이다` · `수단: 이상현상·함수적 종속성` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[비정규·함수종속]  →  [1NF·2NF·3NF·BCNF]  ↔  [성능 위한 반정규화]`
- **3. 키워드 (3개)**: `이상현상` · `함수적 종속성(FD)` · `결정자/종속자`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-normalization" >}})

</details>

<details>
<summary><strong>29. [B] 데이터 모델링: ERD, 슈퍼/서브타입, 식별자 관계</strong></summary>

- **1. 정의 3어절**: `목적: ERD·식별자 모델` · `수단: 규칙을 개체·속성·관계의 ERD` · `유형: 모델`
- **2. 구성도 (네모 3개)**: `[업무규칙]  →  [엔티티·관계·슈퍼/서브타입]  →  [ERD·식별자 모델]`
- **3. 키워드 (3개)**: `ERD` · `카디널리티` · `PK/FK 전이`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-modeling-erd-relationship" >}})

</details>

<details>
<summary><strong>30. [B] 데이터 분석 Flow: EDA-전처리-모델링-평가</strong></summary>

- **1. 정의 3어절**: `목적: 인사이트와 비즈니스 가치 창출` · `수단: EDA·데이터 전처리` · `유형: 프로세스`
- **2. 구성도 (네모 3개)**: `[데이터 EDA]  →  [데이터 전처리]  →  [분석 모델링]`
- **3. 키워드 (3개)**: `EDA` · `데이터 전처리` · `지도학습/비지도학습`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-analysis-flow-eda" >}})

</details>

<details>
<summary><strong>31. [B] 데이터 옵저버빌리티와 데이터 늪</strong></summary>

- **1. 정의 3어절**: `목적: 데이터 늪 예방` · `수단: Five Pillars·데이터 다운타임` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[데이터 파이프라인]  →  [신선도·분포·계보·품질 관측]  →  [데이터 늪 예방]`
- **3. 키워드 (3개)**: `Five Pillars` · `데이터 다운타임` · `데이터 카탈로그`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-observability-swamp" >}})

</details>

<details>
<summary><strong>32. [B] 데이터베이스 ANSI/SPARC 3단계 아키텍처</strong></summary>

- **1. 정의 3어절**: `목적: 물리적 저장 장치` · `수단: 데이터를 외부·개념·내부의 3단계` · `유형: 아키텍처`
- **2. 구성도 (네모 3개)**: `[사용자 A/B/C]  →  [개념 단계]  →  [물리적 저장 장치]`
- **3. 키워드 (3개)**: `외부 스키마(View)` · `개념 스키마` · `내부 스키마`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-ansi-sparc-architecture" >}})

</details>

<details>
<summary><strong>33. [B] 데이터옵스(DataOps)와 데브옵스(DevOps) 비교</strong></summary>

- **1. 정의 3어절**: `목적: 파이프라인에 애자일 적용` · `수단: 데이터 파이프라인에 애자일·데브옵스` · `유형: 방법론`
- **2. 구성도 (네모 3개)**: `[DevOps]  ↔  [DataOps]  →  [비교축: 대상/핵심·검증]`
- **3. 키워드 (3개)**: `DataOps` · `DevOps` · `통계적 공정관리(SPC)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/dataops-vs-devops" >}})

</details>

<details>
<summary><strong>34. [B] 랜덤 샘플링과 필터링 기법</strong></summary>

- **1. 정의 3어절**: `목적: 동일 확률로 표본 추출` · `수단: 빅데이터 스트림 급증` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[층별 샘플링]  ↔  [집락 샘플링]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `단순랜덤샘플링` · `계통샘플링` · `층별샘플링`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/sampling-filtering-techniques" >}})

</details>

<details>
<summary><strong>35. [B] 블룸 필터 (Bloom Filter)</strong></summary>

- **1. 정의 3어절**: `목적: 부재 확정·오탐 허용` · `수단: 포함 여부는 가능성` · `유형: 구조`
- **2. 구성도 (네모 3개)**: `[원소·k개 해시]  →  [비트배열 설정·조회]  →  [부재 확정·오탐 허용]`
- **3. 키워드 (3개)**: `비트배열(Bit Array)` · `k개 해시함수` · `False Positive`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/bloom-filter" >}})

</details>

<details>
<summary><strong>36. [B] 아웃라이어(이상치) 탐지</strong></summary>

- **1. 정의 3어절**: `목적: 패턴을 보이는 관측값 탐지` · `수단: 전역/맥락/군집 이상치·IQR` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[데이터 관측값]  →  [밀도 기반]  →  [보존·별도 모델링 or 제거]`
- **3. 키워드 (3개)**: `전역/맥락/군집 이상치` · `IQR` · `Z-score`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/outlier-detection" >}})

</details>

<details>
<summary><strong>37. [B] 앙상블 기법: 배깅·부스팅·랜덤포레스트</strong></summary>

- **1. 정의 3어절**: `목적: 결합 예측·일반화` · `수단: Bootstrap·Majority` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[훈련데이터·약학습기]  →  [Bagging·Boosting]  →  [결합 예측·일반화]`
- **3. 키워드 (3개)**: `Bootstrap` · `Majority Voting` · `가중치 반영`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/ensemble-bagging-boosting-randomforest" >}})

</details>

<details>
<summary><strong>38. [B] 연관 규칙 분석: 지지도·신뢰도·향상도</strong></summary>

- **1. 정의 3어절**: `목적: 지지도·신뢰도 도출` · `수단: 출현 패턴을 지지도·신뢰도·향상도` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[지지도]  →  [신뢰도]  →  [향상도]`
- **3. 키워드 (3개)**: `Support` · `Confidence` · `Lift`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/association-rule-analysis" >}})

</details>

<details>
<summary><strong>39. [B] 오픈소스 DBMS 전환 및 마이그레이션</strong></summary>

- **1. 정의 3어절**: `목적: 절감과 벤더 종속성 탈피` · `수단: DBMS를 오픈소스 DBMS` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[현황분석 AS-IS]  →  [데이터 이전]  →  [안정화·모니터링]`
- **3. 키워드 (3개)**: `벤더 종속성(Lock-in)` · `PL/SQL→PL/pgSQL` · `AWS SCT/pgloader/Ora2Pg`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/opensource-dbms-migration" >}})

</details>

<details>
<summary><strong>40. [B] 이미지 데이터 어노테이션</strong></summary>

- **1. 정의 3어절**: `목적: AI·ML 모델 학습` · `수단: 바운딩 박스·시맨틱/인스턴스 분할` · `유형: 모델`
- **2. 구성도 (네모 3개)**: `[원시 이미지]  →  [IAA 측정]  →  [AI 모델 학습 데이터셋]`
- **3. 키워드 (3개)**: `바운딩 박스` · `시맨틱/인스턴스 분할` · `키포인트`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-annotation" >}})

</details>

<details>
<summary><strong>41. [B] 확장성 해싱과 다차원 색인구조</strong></summary>

- **1. 정의 3어절**: `목적: 기법이 확장성 해싱이다` · `수단: 디렉토리와 버킷 분할만` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[정적 해싱]  ↔  [확장성 해싱]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `전역/지역 깊이` · `버킷 분할` · `디렉토리 확장`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/hashing-multidimensional-index" >}})

</details>

## C급 — 시험 직전 확인 (19개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>42. [C] CRUD 매트릭스 (데이터 모델링 상관 분석)</strong></summary>

- **1. 정의 3어절**: `목적: 검증해 모델 누락·불일치 식별` · `수단: 생성·조회·수정·삭제 관계를 표` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[엔티티 × 단위 프로세스]  →  [작성 원칙]  →  [오류 검증 규칙]`
- **3. 키워드 (3개)**: `CRUD 매트릭스` · `상관 분석` · `엔티티-프로세스 검증`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/crud-matrix-data-modeling" >}})

</details>

<details>
<summary><strong>43. [C] DB 서버 용량 산정</strong></summary>

- **1. 정의 3어절**: `목적: 업무량과 데이터 증가율 분석` · `수단: 업무량 분석·SLA` · `유형: 프로세스`
- **2. 구성도 (네모 3개)**: `[사용자·TPS·데이터량]  →  [CPU·메모리·디스크 산정]  →  [여유율·최종 사양]`
- **3. 키워드 (3개)**: `업무량(Workload) 분석` · `SLA` · `TPS`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-capacity-planning" >}})

</details>

<details>
<summary><strong>44. [C] ELK 스택 (Elasticsearch, Logstash, Kibana)</strong></summary>

- **1. 정의 3어절**: `목적: 시각화 대시보드 결합` · `수단: ELK Stack·Elasticsearch` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[서버/앱 로그]  →  [Logstash]  →  [Kibana]`
- **3. 키워드 (3개)**: `ELK Stack` · `Elasticsearch` · `Logstash`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/elk-stack-observability" >}})

</details>

<details>
<summary><strong>45. [C] LDW와 DW 다차원 모델링: Star/Snowflake Schema</strong></summary>

- **1. 정의 3어절**: `목적: 기존 EDW와 하둡 통합` · `수단: LDW·Data` · `유형: 아키텍처`
- **2. 구성도 (네모 3개)**: `[Star Schema]  ↔  [Snowflake Schema]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `LDW` · `Data Virtualization` · `Star Schema`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/dw-ldw-dimensional-modeling" >}})

</details>

<details>
<summary><strong>46. [C] LSM-Tree (Log-Structured Merge-Tree)</strong></summary>

- **1. 정의 3어절**: `목적: Read 병합·조회` · `수단: 정렬된 디스크 파일` · `유형: 구조`
- **2. 구성도 (네모 3개)**: `[순차 Write·MemTable]  →  [SSTable·Compaction]  →  [Read 병합·조회]`
- **3. 키워드 (3개)**: `MemTable` · `WAL` · `SSTable`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/lsm-tree" >}})

</details>

<details>
<summary><strong>47. [C] OLAP vs OLTP: 비교와 분리운영</strong></summary>

- **1. 정의 3어절**: `목적: OLTP의 특성 비교` · `수단: Drill Down/Up·Slice/Dice` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[OLTP]  ↔  [OLAP]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `Drill Down/Up` · `Slice/Dice` · `ACID`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/olap-oltp-comparison" >}})

</details>

<details>
<summary><strong>48. [C] 과적합과 과소적합</strong></summary>

- **1. 정의 3어절**: `목적: 과적합과` · `수단: 편향·분산` · `유형: 패턴`
- **2. 구성도 (네모 3개)**: `[과적합]  ↔  [과소적합]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `편향(Bias)` · `분산(Variance)` · `규제(L1/L2)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/overfitting-underfitting" >}})

</details>

<details>
<summary><strong>49. [C] 데이터 분석 거버넌스: CoA·준비도·성숙도</strong></summary>

- **1. 정의 3어절**: `목적: 관리 체계이다` · `수단: CoA·분석 준비도` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[CoA·조직]  ↔  [분석 Process]  ↔  [People·Data·Tech 역량]`
- **3. 키워드 (3개)**: `CoA(Center of Analytics)` · `분석 준비도` · `분석 성숙도`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-analysis-governance-maturity" >}})

</details>

<details>
<summary><strong>50. [C] 데이터마이닝 방법론: CRISP-DM과 SEMMA</strong></summary>

- **1. 정의 3어절**: `목적: 데이터마이닝 수행 과정을 표준화한 절차` · `수단: SEMMA·CRISP-DM` · `유형: 방법론`
- **2. 구성도 (네모 3개)**: `[SEMMA]  ↔  [CRISP-DM]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `SEMMA` · `CRISP-DM` · `계층적 프로세스 모델`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/crisp-dm-semma" >}})

</details>

<details>
<summary><strong>51. [C] 데이터베이스 튜닝</strong></summary>

- **1. 정의 3어절**: `목적: 비용으로 최대 성능 달성` · `수단: 슬로우 쿼리·대기 이벤트` · `유형: 활동`
- **2. 구성도 (네모 3개)**: `[병목·슬로우쿼리 탐지]  →  [SQL·인덱스·설계·환경 튜닝]  →  [응답시간·TPS 개선]`
- **3. 키워드 (3개)**: `슬로우 쿼리` · `대기 이벤트` · `실행 계획(EXPLAIN)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-performance-tuning" >}})

</details>

<details>
<summary><strong>52. [C] 분산 데이터베이스의 투명성</strong></summary>

- **1. 정의 3어절**: `목적: 분산 환경의 복잡성 은닉` · `수단: 물리적` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[사용자 단일 쿼리]  →  [서울/부산/대구 사이트 분산 저장]  →  [단일 DB처럼 응답]`
- **3. 키워드 (3개)**: `위치 투명성` · `분할 투명성` · `복제 투명성`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/distributed-db-transparency" >}})

</details>

<details>
<summary><strong>53. [C] 빅데이터 시각화</strong></summary>

- **1. 정의 3어절**: `목적: 데이터 기반 의사결정 지원` · `수단: 직관적 시각 형태` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[목적·데이터 이해]  →  [차트·공간·관계 시각화]  →  [검증·인사이트 전달]`
- **3. 키워드 (3개)**: `탐색적/설명적 시각화` · `막대·선·산점도·히트맵·트리맵` · `Tableau/Power BI`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/bigdata-visualization" >}})

</details>

<details>
<summary><strong>54. [C] 빅데이터 플랫폼 아키텍처: 람다·카파·하둡·카프카</strong></summary>

- **1. 정의 3어절**: `목적: 저장·분석·서비스` · `수단: Polyglot·Lambda` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[배치·스트림 데이터]  →  [Lambda·Kappa·Kafka 처리]  →  [저장·분석·서비스]`
- **3. 키워드 (3개)**: `Polyglot Processing` · `Lambda Architecture` · `Kappa Architecture`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/bigdata-platform-lambda-kappa-kafka" >}})

</details>

<details>
<summary><strong>55. [C] 소셜 네트워크 분석(SNA): 속성과 Centrality</strong></summary>

- **1. 정의 3어절**: `목적: 형태·연결 구조·연결 강도 계량화` · `수단: 사회연결망 이론` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[Density 분석]  ↔  [Centrality 분석]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `Density` · `Neighbor` · `Centrality`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/sna-social-network-analysis" >}})

</details>

<details>
<summary><strong>56. [C] 스택과 큐: 입출력 원리와 순환큐 구현</strong></summary>

- **1. 정의 3어절**: `목적: 후입선출 스택과` · `수단: LIFO·FIFO` · `유형: 구조`
- **2. 구성도 (네모 3개)**: `[Stack: LIFO]  ↔  [Queue: FIFO]  →  [순환큐·연결구조 구현]`
- **3. 키워드 (3개)**: `LIFO` · `FIFO` · `Push/Pop`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/stack-queue-linear-structures" >}})

</details>

<details>
<summary><strong>57. [C] 연합학습과 전이학습</strong></summary>

- **1. 정의 3어절**: `목적: 분산 학습이 연합학습이다` · `수단: 학습 가중치만 서버` · `유형: 모델`
- **2. 구성도 (네모 3개)**: `[연합학습]  ↔  [전이학습]  →  [비교축: 목적·핵심이슈]`
- **3. 키워드 (3개)**: `FedAvg` · `차등 프라이버시` · `Secure Aggregation`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/federated-transfer-learning" >}})

</details>

<details>
<summary><strong>58. [C] 의사결정나무: 형성절차와 지니·엔트로피 지수</strong></summary>

- **1. 정의 3어절**: `목적: 지도학습 기법이다` · `수단: 분리기준·가지치기` · `유형: 기법`
- **2. 구성도 (네모 3개)**: `[CART]  ↔  [C4.5]  →  [비교축: 분할·목표·기준]`
- **3. 키워드 (3개)**: `분리기준` · `가지치기` · `Gini Index`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/decision-tree-gini-entropy" >}})

</details>

<details>
<summary><strong>59. [C] 추천 시스템 (콘텐츠 기반·협업 필터링·행렬분해)</strong></summary>

- **1. 정의 3어절**: `목적: 이력과 아이템 속성 분석` · `수단: 콘텐츠 기반 필터링·협업 필터링` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[사용자·아이템 행동]  →  [콘텐츠·협업·행렬분해]  →  [개인화 추천]`
- **3. 키워드 (3개)**: `콘텐츠 기반 필터링(CBF)` · `협업 필터링(CF)` · `행렬분해(SVD/ALS)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/recommender-system-cf-mf" >}})

</details>

<details>
<summary><strong>60. [C] 텍스트 마이닝과 오피니언 마이닝: 비정형 데이터 분석</strong></summary>

- **1. 정의 3어절**: `목적: 텍스트 마이닝과` · `수단: NLP·TF-IDF` · `유형: 패턴`
- **2. 구성도 (네모 3개)**: `[텍스트 마이닝]  ↔  [오피니언 마이닝]  →  [비교축: 출력·활용]`
- **3. 키워드 (3개)**: `NLP` · `TF-IDF` · `형태소 분석`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/text-mining-opinion-mining" >}})

</details>
