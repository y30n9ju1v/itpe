---
title: "데이터처리 앵커노트"
weight: 3
tags: ["앵커노트", "데이터처리", "백지훈련", "1교시"]
draft: false
---

# 데이터처리 — 3줄 앵커노트 (60개)

> **분포**: **A급 20개** · B급 21개 · C급 19개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 1줄 ② 구성도(네모 3개) ③ 키워드 3개**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요.

## A급 — 매일 2분 착화 (최우선) (20개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] AI 학습용 데이터 품질관리</strong></summary>

- **1. 정의 (1줄)**: AI 모델 성능이 학습 데이터에 직결된다는 GIGO 원칙에 따라, 훈련 데이터셋의 정확성·완전성·일관성·대표성·편향 없음을 생애주기 전반에서 체계적으로 검증·확보하는 품질관리 활동
- **2. 구성도 (네모 3개)**: `[기획]  →  [어노테이션]  →  [폐기·재활용]`
- **3. 키워드 (3개)**: `대규모성·다양성·대표성·레이블·균형성·시의성` · `Inter-Annotator Agreement` · `개념 드리프트`
- **두음 힌트**: 대·다·대·레·균·시 (AI 학습 데이터 6대 특성: 대규모성, 다양성, 대표성, 레이블 정확성, 균형성, 시의성)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/ai-training-data-quality" >}})

</details>

<details>
<summary><strong>02. [A] CNN과 RNN 비교</strong></summary>

- **1. 정의 (1줄)**: 합성곱 연산으로 이미지 등 격자형 데이터의 공간적·지역적 특징을 계층적으로 추출하는 신경망이 CNN이다.
- **2. 구성도 (네모 3개)**: `[CNN]  ↔  [RNN]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `합성곱(Convolution)` · `Pooling` · `순환(Recurrence)`
- **두음 힌트**: 공·시 (CNN·RNN 특화 축: CNN은 공간(Spatial), RNN은 시간(Temporal))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/cnn-vs-rnn" >}})

</details>

<details>
<summary><strong>03. [A] DB 동시성 제어 및 격리수준</strong></summary>

- **1. 정의 (1줄)**: 다중 트랜잭션 환경에서 갱신 분실·현황 파악 오류·모순성·연쇄 복귀 등 이상현상을 방지하는 동시성 제어 기술이다.
- **2. 구성도 (네모 3개)**: `[동시 트랜잭션]  →  [Lock·MVCC·격리수준]  →  [이상현상·충돌 방지]`
- **3. 키워드 (3개)**: `갱·현·모·이` · `격리수준(미·확·반·직)` · `2PL (Two-Phase Locking)`
- **두음 힌트**: 갱·현·모·이 (동시성 결여 시 4대 이상현상: 갱신 손실, 현황 파악 오류(Dirty Read), 모순성(Non-Repeatable Read)…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-concurrency-control" >}})

</details>

<details>
<summary><strong>04. [A] DB 무결성 제약조건 및 참조 무결성</strong></summary>

- **1. 정의 (1줄)**: 데이터베이스의 정확성·일관성·유효성을 DBMS 수준에서 강제 보장하는 규칙의 총칭이다.
- **2. 구성도 (네모 3개)**: `[삽입·수정·삭제]  →  [도메인·개체·참조 제약]  →  [정확성·일관성 보장]`
- **3. 키워드 (3개)**: `도메인 무결성` · `개체 무결성` · `참조 무결성`
- **두음 힌트**: 도·개·참·키·컬·사 (무결성 제약 6종: 도메인, 개체, 참조, 키, 컬럼, 사용자 정의)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-integrity-constraints" >}})

</details>

<details>
<summary><strong>05. [A] DB 인덱스: 클러스터드 vs 논클러스터드</strong></summary>

- **1. 정의 (1줄)**: 컬럼값과 레코드 위치를 매핑해 데이터베이스 검색 속도를 높이는 자료구조이다.
- **2. 구성도 (네모 3개)**: `[클러스터드 인덱스]  ↔  [논클러스터드 인덱스]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `B+Tree` · `물리적 정렬` · `RID`
- **두음 힌트**: 선·복·과·커 (인덱스 설계 4대 고려사항: 선택도, 복합 인덱스 컬럼 순서, 과다 생성 시 DML 저하, 커버링 인덱스)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-index-structures" >}})

</details>

<details>
<summary><strong>06. [A] DB 파티셔닝 및 샤딩</strong></summary>

- **1. 정의 (1줄)**: 단일 DBMS 내부에서 대용량 테이블을 논리적으로 분할해 관리·조회 효율을 높이는 기술이 파티셔닝이다.
- **2. 구성도 (네모 3개)**: `[대용량 테이블·DB]  →  [Partition / Shard Key 분산]  →  [확장성·병렬처리]`
- **3. 키워드 (3개)**: `수직/수평 파티셔닝` · `범·해·리·컴` · `샤드 키(Shard Key)`
- **두음 힌트**: 범·해·리·컴 (수평 파티셔닝 분할 기준 4종: 범위 Range, 해시 Hash, 리스트 List, 컴포지트 Composite)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-partitioning-sharding" >}})

</details>

<details>
<summary><strong>07. [A] DB 회복 기법 및 ARIES</strong></summary>

- **1. 정의 (1줄)**: 트랜잭션 수행 중 장애가 발생했을 때 비휘발성 로그와 WAL(Write-Ahead Logging) 원칙을 활용해 장애 이전의 일관된 상태(ACID 지속성)로 되돌리는 복구 기술과 표준 알고리즘(ARIES)이다.
- **2. 구성도 (네모 3개)**: `[WAL·체크포인트]  →  [Analysis·Redo·Undo]  →  [장애복구·일관성]`
- **3. 키워드 (3개)**: `WAL(Write-Ahead Logging)` · `Steal/No-Force 정책` · `ARIES 3단계(분·리·언)`
- **두음 힌트**: 분·리·언 (ARIES 회복 3단계 절차: 분석 Analysis ➔ 리도 Redo ➔ 언도 Undo)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-recovery-aries" >}})

</details>

<details>
<summary><strong>08. [A] NoSQL 유형, 모델링 패턴, 인메모리/그래프 DB</strong></summary>

- **1. 정의 (1줄)**: NoSQL은 비관계형 데이터 모델과 분산 확장에 초점을 둔 DB군으로, 일관성·트랜잭션 수준은 제품별로 다르다.
- **2. 구성도 (네모 3개)**: `[비정형·대규모 데이터]  →  [Key-Value·문서·컬럼·그래프]  →  [패턴별 모델링]`
- **3. 키워드 (3개)**: `ACID vs BASE` · `Document/Key-Value/Column-family/Graph` · `Query-Driven 모델링`
- **두음 힌트**: 도·키·컬·그 (NoSQL 4대 유형: 도큐먼트 Document, 키밸류 Key-Value, 컬럼패밀리 Column-family, 그래프 Graph)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/nosql-types-modeling" >}})

</details>

<details>
<summary><strong>09. [A] TEXT2SQL: 자연어의 SQL 변환</strong></summary>

- **1. 정의 (1줄)**: 사용자의 자연어 질의를 SQL 문장으로 자동 변환해 주는 기술이다.
- **2. 구성도 (네모 3개)**: `[자연어 질의]  →  [SQL 쿼리 생성]  →  [결과 반환]`
- **3. 키워드 (3개)**: `LLM` · `스키마 인식` · `의도 파악`
- **두음 힌트**: 스·의·생·검 (TEXT2SQL 4대 구성요소: 스키마 인식, 의도 파악, 생성, 검증·실행)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/text2sql" >}})

</details>

<details>
<summary><strong>10. [A] 관계대수, SQL JOIN, 옵티마이저</strong></summary>

- **1. 정의 (1줄)**: 릴레이션 연산을 정의하는 절차적 질의 언어 관계대수와, 이를 구현한 SQL 논리 JOIN 및 NL·SM·Hash 물리 조인 알고리즘 체계이다.
- **2. 구성도 (네모 3개)**: `[관계대수]  →  [SQL 파싱]  →  [실행 계획]`
- **3. 키워드 (3개)**: `순수관계연산(σ/π/⋈/÷)` · `일반집합연산(∪/∩/-/×)` · `논리적 JOIN`
- **두음 힌트**: 셀·프·조·디 (4대 순수관계연산: 셀렉션 σ, 프로젝션 π, 조인 ⋈, 디비전 ÷)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/sql-join-optimizer" >}})

</details>

<details>
<summary><strong>11. [A] 기계학습 기초와 KNN·K-means·DBSCAN 비교</strong></summary>

- **1. 정의 (1줄)**: 데이터에서 스스로 패턴을 학습해 예측·분류·군집화를 수행하는 기계학습의 대표 알고리즘 체계이다.
- **2. 구성도 (네모 3개)**: `[KNN: 지도 분류]  ↔  [K-means·DBSCAN: 군집]  →  [데이터별 선택]`
- **3. 키워드 (3개)**: `지도/비지도/강화학습` · `K-NN` · `K-means`
- **두음 힌트**: 지·비·강 (학습데이터 제공방식 3분류: 지도학습, 비지도학습, 강화학습)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/ml-basics-knn-kmeans-dbscan" >}})

</details>

<details>
<summary><strong>12. [A] 기계학습 성능평가 지표</strong></summary>

- **1. 정의 (1줄)**: 분류 모델의 예측 성능을 객관적으로 평가하기 위해 실제값과 예측값을 교차 집계한 혼동행렬을 정의한다.
- **2. 구성도 (네모 3개)**: `[혼동행렬 TP·FP·FN·TN]  →  [정밀도·재현율·F1]  →  [ROC·AUC 평가]`
- **3. 키워드 (3개)**: `Confusion Matrix` · `정확도` · `정밀도`
- **두음 힌트**: 정·재·에프·특 (분류 모델 4대 평가 지표: 정밀도 Precision, 재현율 Recall, F1-Score, 특이도 Specificity)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/ml-performance-metrics" >}})

</details>

<details>
<summary><strong>13. [A] 데이터 품질관리 및 ISO 8000</strong></summary>

- **1. 정의 (1줄)**: 기업의 데이터 자산이 신뢰성과 정합성을 유지하도록 관리하는 품질관리 활동과 비즈니스 거버넌스 체계이다.
- **2. 구성도 (네모 3개)**: `[비즈니스 데이터 요건]  →  [데이터 프로파일링]  →  [데이터 가치 증대 및 신뢰성 확보]`
- **3. 키워드 (3개)**: `품질 차원(유·일·정·유·일·접)` · `ISO 8000 (구·의·적)` · `데이터 프로파일링`
- **두음 힌트**: 정·완·일·유·유·적 (데이터 값 품질 6대 차원: 정확성, 완전성, 일관성, 유효성, 유일성, 적시성)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-quality-iso8000" >}})

</details>

<details>
<summary><strong>14. [A] 벡터 데이터베이스와 HNSW/IVF 검색 알고리즘</strong></summary>

- **1. 정의 (1줄)**: 고차원 실수 벡터(임베딩)를 저장하고 의미적 유사도 기준으로 ANN(근사 최근접 이웃) 검색을 수행하는 LLM 및 RAG 기반 AI 특화 데이터베이스 기술
- **2. 구성도 (네모 3개)**: `[HNSW]  ↔  [IVF]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `ANN` · `HNSW` · `IVF`
- **두음 힌트**: 코·유·내 (유사도 메트릭: 코사인 유사도, 유클리드 거리, 내적)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/vector-database-hnsw-ivf" >}})

</details>

<details>
<summary><strong>15. [A] 분산 데이터베이스의 CAP 및 PACELC 이론</strong></summary>

- **1. 정의 (1줄)**: 분산 데이터베이스에서 네트워크 분할 시 일관성과 가용성 중 하나를 선택해야 한다는 이론이 CAP 정리이다.
- **2. 구성도 (네모 3개)**: `[Partition 발생: A↔C]  →  [Else 정상: L↔C]  →  [시스템 트레이드오프]`
- **3. 키워드 (3개)**: `일·가·분` · `PC/EC vs PA/EL` · `Eventual Consistency`
- **두음 힌트**: 일·가·분 (CAP 정리의 3대 핵심 속성: 데이터 일관성 Consistency, 시스템 가용성 Availability…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-cap-pacelc" >}})

</details>

<details>
<summary><strong>16. [A] 비지도 군집분석: SOM과 실루엣 계수</strong></summary>

- **1. 정의 (1줄)**: 경쟁 학습으로 고차원 데이터의 위상을 보존하며 2D 격자에 투영하는 비지도 신경망인 SOM과, 군집 내 응집도와 군집 간 분리도를 정량화해 클러스터링 품질을 평가하는 실루엣 계수를 다룬다.
- **2. 구성도 (네모 3개)**: `[SOM]  ↔  [MLP/BP 신경망]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `BMU(Best Matching Unit)` · `경쟁 학습` · `위상 보존`
- **두음 힌트**: 초·경·협·수 (SOM 학습 4단계: 초기화, 경쟁(BMU 선정), 협력(이웃 갱신), 수렴)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/clustering-som-silhouette" >}})

</details>

<details>
<summary><strong>17. [A] 시계열 데이터 이상치 탐지</strong></summary>

- **1. 정의 (1줄)**: 시간 순서대로 수집되는 데이터에서 정상 패턴을 벗어난 비정상 관측값을 실시간으로 식별하는 분석 기법이다.
- **2. 구성도 (네모 3개)**: `[정상패턴 학습]  →  [실측값 vs 예측·복원값 잔차비교]  →  [스트리밍 온라인학습/슬라이딩윈도우]`
- **3. 키워드 (3개)**: `점/문맥적/집단적 이상치` · `개념드리프트` · `STL분해`
- **두음 힌트**: 점·문·집·개 (시계열 이상치 4대 유형: 점이상치, 문맥적이상치, 집단적이상치, 개념드리프트)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/time-series-anomaly-detection" >}})

</details>

<details>
<summary><strong>18. [A] 시계열 분석: 정상성과 AR·MA·ARIMA</strong></summary>

- **1. 정의 (1줄)**: 연도·분기·월별 등 시간 순서로 관측된 자료를 정상성(Stationary) 가정 하에 분석해 미래를 예측하는 통계 기법이다.
- **2. 구성도 (네모 3개)**: `[AR 모형]  ↔  [MA 모형]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `정상성(Stationary)` · `AR(자기회귀)` · `MA(이동평균)`
- **두음 힌트**: A·M·A (시계열 3대 모형: AR(자기회귀), MA(이동평균), ARIMA(자기회귀누적이동평균))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/time-series-analysis-arima" >}})

</details>

<details>
<summary><strong>19. [A] 정적 SQL과 동적 SQL</strong></summary>

- **1. 정의 (1줄)**: 컴파일 시점에 SQL문이 확정되어 실행계획을 캐시·재사용하는 정적 SQL과, 런타임에 SQL 문자열을 조립·파싱해 실행하는 동적 SQL을 비교한다.
- **2. 구성도 (네모 3개)**: `[정적 SQL]  ↔  [동적 SQL]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `PreparedStatement` · `EXECUTE IMMEDIATE` · `실행 계획 재사용`
- **두음 힌트**: 컴·런 (SQL 확정 시점: 정적 SQL은 컴파일 시, 동적 SQL은 런타임 시)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/static-dynamic-sql" >}})

</details>

<details>
<summary><strong>20. [A] 합성데이터 (Synthetic Data)</strong></summary>

- **1. 정의 (1줄)**: 실제 데이터를 직접 사용하지 않고 생성 모델로 원본의 통계적 분포와 상관관계를 모사해 인공적으로 생성한 데이터이다.
- **2. 구성도 (네모 3개)**: `[실데이터 분포·상관관계 학습]  →  [합성데이터 생성]  →  [AI학습데이터 활용]`
- **3. 키워드 (3개)**: `GAN` · `VAE` · `확산모델(Diffusion)`
- **두음 힌트**: G·V·확·규·L (합성데이터 5대 생성기법: GAN, VAE, 확산모델, 규칙/에이전트 시뮬레이션, LLM기반 생성)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/synthetic-data" >}})

</details>

## B급 — 주 2~3회 확장 (21개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>21. [B] SVM: 마진 분류와 커널 트릭</strong></summary>

- **1. 정의 (1줄)**: 클래스 간 마진(결정경계와 서포트 벡터의 거리)을 최대화하는 최적 초평면을 탐색하는 지도학습 이진 분류 알고리즘이다.
- **2. 구성도 (네모 3개)**: `[하드 마진]  ↔  [소프트 마진]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `마진(Margin)` · `서포트 벡터` · `하드/소프트 마진`
- **두음 힌트**: 하·소 (선형 SVM 마진 분류 2가지: 하드 마진, 소프트 마진)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/svm-classification" >}})

</details>

<details>
<summary><strong>22. [B] k-fold 교차검증과 머신러닝 모델 평가 절차</strong></summary>

- **1. 정의 (1줄)**: 전체 데이터를 k개 폴드로 나누어 각 폴드를 1회씩 검증셋, 나머지를 학습셋으로 k번 반복 평가해 일반화 성능을 안정적으로 추정하는 기법이다.
- **2. 구성도 (네모 3개)**: `[일반 k-fold]  ↔  [Stratified k-fold]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `k-fold` · `Stratified k-fold` · `Leave-One-Out`
- **두음 힌트**: S·L·T (k-fold 변형 기법 3종: Stratified k-fold, Leave-One-Out, Time Series Split)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/kfold-cross-validation" >}})

</details>

<details>
<summary><strong>23. [B] 공간 데이터베이스: 공간 연산자와 R-Tree 인덱스</strong></summary>

- **1. 정의 (1줄)**: 점·선·면 등 공간 객체(Geometry)와 위상관계를 OGC Simple Features 표준으로 저장·분석하는 전문 DB이다.
- **2. 구성도 (네모 3개)**: `[공간 객체·좌표]  →  [R-Tree 필터·공간연산]  →  [GIS 질의·분석]`
- **3. 키워드 (3개)**: `OGC Simple Features` · `Geometry` · `MBR`
- **두음 힌트**: 점·선·면 (OGC Simple Features 공간 객체 계층: 점(Point), 선(LineString), 면(Polygon))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/spatial-database-gis" >}})

</details>

<details>
<summary><strong>24. [B] 공공데이터 품질인증</strong></summary>

- **1. 정의 (1줄)**: 공공데이터법 제22조(공공데이터의 품질관리) 및 시행령 제17조에 근거해 행정안전부(NIA 위탁)가 공공기관 보유 데이터의 품질 수준을 심사·인증하는 제도이다.
- **2. 구성도 (네모 3개)**: `[신청]  →  [인증서 발급]  →  [개방수준]`
- **3. 키워드 (3개)**: `공공데이터법 제22조·시행령 제17조` · `데이터산업법 제20조(DQ인증)` · `NIA`
- **두음 힌트**: 정·완·일·유·유·적 (품질 심사 6개 영역: 정확성, 완전성, 일관성, 유효성, 유일성, 적시성)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/public-data-quality-certification" >}})

</details>

<details>
<summary><strong>25. [B] 기본 자료구조: 연결 리스트와 이진 탐색 트리</strong></summary>

- **1. 정의 (1줄)**: 노드와 포인터로 동적 연결해 삽입·삭제가 O(1)인 선형 자료구조 연결리스트와, 왼쪽<부모<오른쪽 정렬 규칙으로 평균 O(log n) 고속 탐색을 지원하는 비선형 이진 탐색 트리(BST)
- **2. 구성도 (네모 3개)**: `[배열 리스트]  ↔  [연결 리스트]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `단순·이중·원형 연결(단·이·원)` · `포인터` · `중위 순회`
- **두음 힌트**: 단·이·원 (연결 리스트 3종: 단순 연결, 이중 연결, 원형 연결)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/basic-data-structures" >}})

</details>

<details>
<summary><strong>26. [B] 데이터 가치평가</strong></summary>

- **1. 정의 (1줄)**: 데이터 거래와 활용 시 자산의 경제적 가치를 비용·시장·수익·옵션 접근법으로 객관적으로 산정하는 평가 체계이다.
- **2. 구성도 (네모 3개)**: `[데이터 범위·권리 식별]  →  [비용·수익·시장가치 산정]  →  [거래·자산·투자 의사결정]`
- **3. 키워드 (3개)**: `비경합성` · `데이터산업진흥법` · `비용/시장/수익/옵션 접근법`
- **두음 힌트**: 비·시·수·옵 (가치평가 4대 모델: 비용 접근법, 시장 접근법, 수익 접근법, 옵션 가치법)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-valuation" >}})

</details>

<details>
<summary><strong>27. [B] 데이터 레이크와 데이터 패브릭</strong></summary>

- **1. 정의 (1줄)**: 스키마 없이 원천 데이터를 대용량 저장하는 데이터 레이크와, 온프레미스·클라우드·하이브리드 등 이기종 환경의 데이터를 능동적 메타데이터와 AI·ML로 통합 관리·분석하는 데이터 패브릭 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[데이터 레이크]  ↔  [데이터 패브릭]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `Schema on Read` · `Data Swamp` · `데이터 카탈로그`
- **두음 힌트**: 카·통·가·거·지·AI (데이터 패브릭 6대 구성요소: 카탈로그, 통합, 가상화, 거버넌스, 지식그래프, AI/ML 엔진)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-lake-data-fabric" >}})

</details>

<details>
<summary><strong>28. [B] 데이터 모델링 및 정규화</strong></summary>

- **1. 정의 (1줄)**: 데이터 중복을 제거해 삽입·삭제·수정 이상현상을 방지하는 단계적 설계 기법이 정규화이다.
- **2. 구성도 (네모 3개)**: `[비정규·함수종속]  →  [1NF·2NF·3NF·BCNF]  ↔  [성능 위한 반정규화]`
- **3. 키워드 (3개)**: `이상현상` · `함수적 종속성(FD)` · `결정자/종속자`
- **두음 힌트**: 삽·삭·수 (데이터베이스 3대 이상현상: 삽입 이상, 삭제 이상, 수정 이상)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-normalization" >}})

</details>

<details>
<summary><strong>29. [B] 데이터 모델링: ERD, 슈퍼/서브타입, 식별자 관계</strong></summary>

- **1. 정의 (1줄)**: 업무 규칙을 개체·속성·관계의 ERD로 도출하고 PK·FK 기반 테이블로 변환하는 관계형 데이터 모델링이다.
- **2. 구성도 (네모 3개)**: `[업무규칙]  →  [엔티티·관계·슈퍼/서브타입]  →  [ERD·식별자 모델]`
- **3. 키워드 (3개)**: `ERD` · `카디널리티` · `PK/FK 전이`
- **두음 힌트**: 개·속·관 (ERD 3대 구성요소: 개체 Entity, 속성 Attribute, 관계 Relationship)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-modeling-erd-relationship" >}})

</details>

<details>
<summary><strong>30. [B] 데이터 분석 Flow: EDA-전처리-모델링-평가</strong></summary>

- **1. 정의 (1줄)**: 탐색적 데이터 분석(EDA)·전처리·모델링·평가가 순환 연결되어 인사이트와 비즈니스 가치를 창출하는 체계적 분석 프로세스이다.
- **2. 구성도 (네모 3개)**: `[데이터 EDA]  →  [데이터 전처리]  →  [분석 모델링]`
- **3. 키워드 (3개)**: `EDA` · `데이터 전처리` · `지도학습/비지도학습`
- **두음 힌트**: E·전·모·평 (데이터 분석 Flow 4단계: EDA, 전처리, 모델링, 평가)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-analysis-flow-eda" >}})

</details>

<details>
<summary><strong>31. [B] 데이터 옵저버빌리티와 데이터 늪</strong></summary>

- **1. 정의 (1줄)**: 데이터 파이프라인의 상태·품질·흐름을 실시간으로 이해하고 진단하는 능력이 데이터 관측가능성이다.
- **2. 구성도 (네모 3개)**: `[데이터 파이프라인]  →  [신선도·분포·계보·품질 관측]  →  [데이터 늪 예방]`
- **3. 키워드 (3개)**: `Five Pillars` · `데이터 다운타임` · `데이터 카탈로그`
- **두음 힌트**: 프·디·볼·스·리 (데이터 옵저버빌리티 5대 지표(Five Pillars): 프레시니스(신선도), 디스트리뷰션(분포), 볼륨, 스키마, 리니지(계보))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-observability-swamp" >}})

</details>

<details>
<summary><strong>32. [B] 데이터베이스 ANSI/SPARC 3단계 아키텍처</strong></summary>

- **1. 정의 (1줄)**: 1975년 ANSI 산하 SPARC 위원회가 정의한 DBMS 표준 구조로, 데이터를 외부(사용자)·개념(전사)·내부(물리 저장)의 3단계로 추상화한다.
- **2. 구성도 (네모 3개)**: `[사용자 A/B/C]  →  [개념 단계]  →  [물리적 저장 장치]`
- **3. 키워드 (3개)**: `외부 스키마(View)` · `개념 스키마` · `내부 스키마`
- **두음 힌트**: 외·개·내 (ANSI/SPARC 3단계 스키마: 외부 스키마 External, 개념 스키마 Conceptual, 내부 스키마 Internal)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-ansi-sparc-architecture" >}})

</details>

<details>
<summary><strong>33. [B] 데이터옵스(DataOps)와 데브옵스(DevOps) 비교</strong></summary>

- **1. 정의 (1줄)**: 데이터 수집부터 정제·분석·제공까지의 전체 데이터 파이프라인에 애자일·데브옵스·통계적 공정관리(SPC)를 적용해 데이터 전달 속도와 품질·거버넌스를 동시에 높이는 자동화 운영 방법론
- **2. 구성도 (네모 3개)**: `[DevOps]  ↔  [DataOps]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `DataOps` · `DevOps` · `통계적 공정관리(SPC)`
- **두음 힌트**: 애·데·통 (DataOps 3대 방법론 결합: 애자일 개발, 데브옵스 자동화, 통계적 공정관리 SPC)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/dataops-vs-devops" >}})

</details>

<details>
<summary><strong>34. [B] 랜덤 샘플링과 필터링 기법</strong></summary>

- **1. 정의 (1줄)**: 빅데이터 스트림 급증으로 전체 처리가 어려운 환경에서 모집단 대표성을 확보하도록 동일 확률로 표본을 추출하는 랜덤 샘플링 기법이다.
- **2. 구성도 (네모 3개)**: `[층별 샘플링]  ↔  [집락 샘플링]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `단순랜덤샘플링` · `계통샘플링` · `층별샘플링`
- **두음 힌트**: 단·계·2·층·집 (랜덤 샘플링 5대 유형: 단순랜덤, 계통, 2단계, 층별, 집락 샘플링)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/sampling-filtering-techniques" >}})

</details>

<details>
<summary><strong>35. [B] 블룸 필터 (Bloom Filter)</strong></summary>

- **1. 정의 (1줄)**: 극소량의 메모리로 원소의 미포함은 확실히, 포함 여부는 가능성으로 판별하는 확률적 자료구조이다.
- **2. 구성도 (네모 3개)**: `[원소·k개 해시]  →  [비트배열 설정·조회]  →  [부재 확정·오탐 허용]`
- **3. 키워드 (3개)**: `비트배열(Bit Array)` · `k개 해시함수` · `False Positive`
- **두음 힌트**: 무·오·불 (표준 블룸 필터 3대 특성: 무 False Negative 없음, 오탐(False Positive) 가능…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/bloom-filter" >}})

</details>

<details>
<summary><strong>36. [B] 아웃라이어(이상치) 탐지</strong></summary>

- **1. 정의 (1줄)**: 통계적으로 평균 ±2σ(3σ) 범위를 벗어나는 등 다른 데이터와 현저히 다른 패턴을 보이는 관측값을 탐지하는 기법이다.
- **2. 구성도 (네모 3개)**: `[데이터 관측값]  →  [밀도 기반]  →  [보존·별도 모델링 or 제거]`
- **3. 키워드 (3개)**: `전역/맥락/군집 이상치` · `IQR` · `Z-score`
- **두음 힌트**: 전·맥·군 (아웃라이어 3대 유형: 전역 이상치, 맥락 이상치, 군집 이상치)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/outlier-detection" >}})

</details>

<details>
<summary><strong>37. [B] 앙상블 기법: 배깅·부스팅·랜덤포레스트</strong></summary>

- **1. 정의 (1줄)**: 다수의 예측 모형을 학습시켜 결과를 종합함으로써 단일 모형보다 신뢰성을 높이고 과적합을 줄이는 기계학습 기법이다.
- **2. 구성도 (네모 3개)**: `[훈련데이터·약학습기]  →  [Bagging·Boosting]  →  [결합 예측·일반화]`
- **3. 키워드 (3개)**: `Bootstrap` · `Majority Voting` · `가중치 반영`
- **두음 힌트**: 훈·집·결·앙 (앙상블 학습절차 4단계: 훈련집합 도출, 집합별 모델 학습, 결과 조합, 앙상블 도출)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/ensemble-bagging-boosting-randomforest" >}})

</details>

<details>
<summary><strong>38. [B] 연관 규칙 분석: 지지도·신뢰도·향상도</strong></summary>

- **1. 정의 (1줄)**: 트랜잭션 데이터에서 항목 간 동시 출현 패턴을 지지도·신뢰도·향상도로 정량화해 규칙을 도출하는 데이터마이닝 기법이다.
- **2. 구성도 (네모 3개)**: `[지지도]  →  [신뢰도]  →  [향상도]`
- **3. 키워드 (3개)**: `Support` · `Confidence` · `Lift`
- **두음 힌트**: 지·신·향 (연관 규칙 3대 지표: 지지도 Support, 신뢰도 Confidence, 향상도 Lift)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/association-rule-analysis" >}})

</details>

<details>
<summary><strong>39. [B] 오픈소스 DBMS 전환 및 마이그레이션</strong></summary>

- **1. 정의 (1줄)**: 비용 절감과 벤더 종속성 탈피를 위해 상용 DBMS(Oracle 등)를 오픈소스 DBMS(PostgreSQL, MySQL 등)로 전환하는 작업이다.
- **2. 구성도 (네모 3개)**: `[현황분석 AS-IS]  →  [데이터 이전]  →  [안정화·모니터링]`
- **3. 키워드 (3개)**: `벤더 종속성(Lock-in)` · `PL/SQL→PL/pgSQL` · `AWS SCT/pgloader/Ora2Pg`
- **두음 힌트**: 비·벤·성·공 (전환 배경 4가지: 비용 절감, 벤더 종속성 탈피, 오픈소스 성숙도, 공공부문 정책)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/opensource-dbms-migration" >}})

</details>

<details>
<summary><strong>40. [B] 이미지 데이터 어노테이션</strong></summary>

- **1. 정의 (1줄)**: AI·ML 모델 학습을 위해 원시 이미지에 레이블·메타데이터·주석을 부착하는 데이터 전처리 작업이다.
- **2. 구성도 (네모 3개)**: `[원시 이미지]  →  [IAA 측정]  →  [AI 모델 학습 데이터셋]`
- **3. 키워드 (3개)**: `바운딩 박스` · `시맨틱/인스턴스 분할` · `키포인트`
- **두음 힌트**: 분·바·폴·시·인·키·3D (이미지 어노테이션 7유형: 분류, 바운딩박스, 폴리곤, 시맨틱분할, 인스턴스분할, 키포인트, 3D어노테이션)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-annotation" >}})

</details>

<details>
<summary><strong>41. [B] 확장성 해싱과 다차원 색인구조</strong></summary>

- **1. 정의 (1줄)**: 전체 재해싱 없이 디렉토리와 버킷 분할만으로 해시 테이블을 동적 확장하는 기법이 확장성 해싱이다.
- **2. 구성도 (네모 3개)**: `[정적 해싱]  ↔  [확장성 해싱]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `전역/지역 깊이` · `버킷 분할` · `디렉토리 확장`
- **두음 힌트**: 디·버·전·지 (확장성 해싱 4대 구성요소: 디렉토리, 버킷, 전역 깊이, 지역 깊이)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/hashing-multidimensional-index" >}})

</details>

## C급 — 시험 직전 확인 (19개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>42. [C] CRUD 매트릭스 (데이터 모델링 상관 분석)</strong></summary>

- **1. 정의 (1줄)**: 데이터 모델링의 엔티티(행)와 업무 프로세스(열) 간 데이터 생성(C)·조회(R)·수정(U)·삭제(D) 관계를 표로 교차 검증해 모델 누락·불일치를 식별하고 시스템 범위를 확정하는 상관 분석 기법
- **2. 구성도 (네모 3개)**: `[엔티티 × 단위 프로세스]  →  [작성 원칙]  →  [오류 검증 규칙]`
- **3. 키워드 (3개)**: `CRUD 매트릭스` · `상관 분석` · `엔티티-프로세스 검증`
- **두음 힌트**: 생·읽·갱·삭 (4대 데이터 조작: Create 생성, Read 조회, Update 수정, Delete 삭제)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/crud-matrix-data-modeling" >}})

</details>

<details>
<summary><strong>43. [C] DB 서버 용량 산정</strong></summary>

- **1. 정의 (1줄)**: 예상 업무량과 데이터 증가율을 분석해 CPU·메모리·디스크·네트워크가 SLA를 만족하는 최적 하드웨어 규모를 사전 산정하는 공학 프로세스이다.
- **2. 구성도 (네모 3개)**: `[사용자·TPS·데이터량]  →  [CPU·메모리·디스크 산정]  →  [여유율·최종 사양]`
- **3. 키워드 (3개)**: `업무량(Workload) 분석` · `SLA` · `TPS`
- **두음 힌트**: 업·성·서·여·결 (하드웨어 용량 산정 5단계: 업무량 분석 ➔ 성능목표(SLA) 정의 ➔ 서버별 용량 산정 ➔ 여유율·피크계수 적용 ➔ 결과 검토)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-capacity-planning" >}})

</details>

<details>
<summary><strong>44. [C] ELK 스택 (Elasticsearch, Logstash, Kibana)</strong></summary>

- **1. 정의 (1줄)**: 분산 검색엔진 Elasticsearch, 로그 수집·변환 파이프라인 Logstash, 시각화 대시보드 Kibana를 결합해 대규모 시스템 로그와 비정형 데이터를 실시간 수집·검색·분석하는 오픈소스 플랫폼
- **2. 구성도 (네모 3개)**: `[서버/앱 로그]  →  [Logstash]  →  [Kibana]`
- **3. 키워드 (3개)**: `ELK Stack` · `Elasticsearch` · `Logstash`
- **두음 힌트**: 비·로·엘·키 (Elastic Stack 4단계 흐름: 비츠 경량수집 ➔ 로그스태시 정제 ➔ 엘라스틱서치 색인 ➔ 키바나 시각화)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/elk-stack-observability" >}})

</details>

<details>
<summary><strong>45. [C] LDW와 DW 다차원 모델링: Star/Snowflake Schema</strong></summary>

- **1. 정의 (1줄)**: 기존 EDW와 하둡을 통합해 정형·비정형 데이터를 물리적 재배치 없이 조회하는 아키텍처가 LDW이다.
- **2. 구성도 (네모 3개)**: `[Star Schema]  ↔  [Snowflake Schema]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `LDW` · `Data Virtualization` · `Star Schema`
- **두음 힌트**: 저·기·운 (LDW 3대 구성요소 그룹: 저장/처리, 기준 데이터, 운영)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/dw-ldw-dimensional-modeling" >}})

</details>

<details>
<summary><strong>46. [C] LSM-Tree (Log-Structured Merge-Tree)</strong></summary>

- **1. 정의 (1줄)**: 쓰기 요청을 메모리 버퍼에 누적한 뒤 정렬된 디스크 파일로 일괄 병합해 랜덤 쓰기를 순차 쓰기로 전환하는 자료구조이다.
- **2. 구성도 (네모 3개)**: `[순차 Write·MemTable]  →  [SSTable·Compaction]  →  [Read 병합·조회]`
- **3. 키워드 (3개)**: `MemTable` · `WAL` · `SSTable`
- **두음 힌트**: M·W·S·C (LSM-Tree 4대 구성요소: MemTable, WAL, SSTable, Compaction)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/lsm-tree" >}})

</details>

<details>
<summary><strong>47. [C] OLAP vs OLTP: 비교와 분리운영</strong></summary>

- **1. 정의 (1줄)**: 대량 데이터의 다차원 분석 뷰를 제공하는 OLAP과 실시간 거래 데이터를 정확히 처리하는 OLTP의 특성을 비교하는 체계이다.
- **2. 구성도 (네모 3개)**: `[OLTP]  ↔  [OLAP]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `Drill Down/Up` · `Slice/Dice` · `ACID`
- **두음 힌트**: D·P·S·D (OLAP 4대 조작: Drill Down/Up, Pivot, Slice, Dice)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/olap-oltp-comparison" >}})

</details>

<details>
<summary><strong>48. [C] 과적합과 과소적합</strong></summary>

- **1. 정의 (1줄)**: 훈련 데이터의 노이즈까지 암기해 새 데이터 일반화에 실패하는 과적합과, 모델이 너무 단순해 핵심 패턴조차 배우지 못하는 과소적합을 다룬다.
- **2. 구성도 (네모 3개)**: `[과적합]  ↔  [과소적합]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `편향(Bias)` · `분산(Variance)` · `규제(L1/L2)`
- **두음 힌트**: 규·드·조·데·앙·교 (과적합 해결책 6가지: 규제(L1/L2), 드롭아웃, 조기 종료, 데이터 증강, 앙상블, 교차 검증)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/overfitting-underfitting" >}})

</details>

<details>
<summary><strong>49. [C] 데이터 분석 거버넌스: CoA·준비도·성숙도</strong></summary>

- **1. 정의 (1줄)**: 전사 데이터 분석 정책·표준·조직·프로세스를 구축하는 관리 체계이다.
- **2. 구성도 (네모 3개)**: `[CoA·조직]  ↔  [분석 Process]  ↔  [People·Data·Tech 역량]`
- **3. 키워드 (3개)**: `CoA(Center of Analytics)` · `분석 준비도` · `분석 성숙도`
- **두음 힌트**: 프·인·조·진·교 (분석 거버넌스 5대 구성요소: 프로세스, 인력, 조직, 수준진단, 교육)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-analysis-governance-maturity" >}})

</details>

<details>
<summary><strong>50. [C] 데이터마이닝 방법론: CRISP-DM과 SEMMA</strong></summary>

- **1. 정의 (1줄)**: 데이터마이닝 수행 과정을 표준화한 절차 모델로, SAS가 개발한 5단계 기술 중심의 SEMMA와 유럽 컨소시엄(SPSS, NCR)의 4레벨·6단계 비즈니스 중심 CRISP-DM이 대표적이다.
- **2. 구성도 (네모 3개)**: `[SEMMA]  ↔  [CRISP-DM]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `SEMMA` · `CRISP-DM` · `계층적 프로세스 모델`
- **두음 힌트**: S·E·M·M·A (SEMMA 5단계: Sample, Explore, Modify, Model, Assess)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/crisp-dm-semma" >}})

</details>

<details>
<summary><strong>51. [C] 데이터베이스 튜닝</strong></summary>

- **1. 정의 (1줄)**: 데이터베이스 성능 병목을 체계적으로 진단·제거해 최소 비용으로 최대 성능을 달성하는 최적화 활동이다.
- **2. 구성도 (네모 3개)**: `[병목·슬로우쿼리 탐지]  →  [SQL·인덱스·설계·환경 튜닝]  →  [응답시간·TPS 개선]`
- **3. 키워드 (3개)**: `슬로우 쿼리` · `대기 이벤트` · `실행 계획(EXPLAIN)`
- **두음 힌트**: 조·이·평 (DB 튜닝 3단계: 조사(병목·원인분석) ➔ 이행(설계·적용) ➔ 평가(효과검증))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-performance-tuning" >}})

</details>

<details>
<summary><strong>52. [C] 분산 데이터베이스의 투명성</strong></summary>

- **1. 정의 (1줄)**: 물리적으로 여러 노드에 분산된 데이터베이스를 사용자가 단일 중앙 DB처럼 인식·접근할 수 있도록 위치·분할·복제·병행·장애 등 분산 환경의 복잡성을 은닉하는 핵심 설계 속성
- **2. 구성도 (네모 3개)**: `[사용자 단일 쿼리]  →  [서울/부산/대구 사이트 분산 저장]  →  [단일 DB처럼 응답]`
- **3. 키워드 (3개)**: `위치 투명성` · `분할 투명성` · `복제 투명성`
- **두음 힌트**: 위·분·복·병·장·성·확 (분산 DB 투명성 7종: 위치, 분할, 복제, 병행, 장애, 성능, 확장)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/distributed-db-transparency" >}})

</details>

<details>
<summary><strong>53. [C] 빅데이터 시각화</strong></summary>

- **1. 정의 (1줄)**: 대용량·다양·고속의 빅데이터를 차트·그래프·지도·대시보드 등 직관적 시각 형태로 표현해 숨겨진 패턴과 이상 징후를 빠르게 파악하고 데이터 기반 의사결정을 지원하는 분석·표현 기술
- **2. 구성도 (네모 3개)**: `[목적·데이터 이해]  →  [차트·공간·관계 시각화]  →  [검증·인사이트 전달]`
- **3. 키워드 (3개)**: `탐색적/설명적 시각화` · `막대·선·산점도·히트맵·트리맵` · `Tableau/Power BI`
- **두음 힌트**: 목·수·유·구·검 (시각화 5단계 절차: 목적정의, 수집·전처리, 유형선택, 구현, 검증·배포)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/bigdata-visualization" >}})

</details>

<details>
<summary><strong>54. [C] 빅데이터 플랫폼 아키텍처: 람다·카파·하둡·카프카</strong></summary>

- **1. 정의 (1줄)**: 대용량·다양·고속 데이터를 처리 엔진 조합(폴리글랏 프로세싱)으로 다루는 빅데이터 플랫폼 체계이다.
- **2. 구성도 (네모 3개)**: `[배치·스트림 데이터]  →  [Lambda·Kappa·Kafka 처리]  →  [저장·분석·서비스]`
- **3. 키워드 (3개)**: `Polyglot Processing` · `Lambda Architecture` · `Kappa Architecture`
- **두음 힌트**: 배·스·서 (람다 아키텍처 3레이어: 배치 레이어, 스피드 레이어, 서빙 레이어)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/bigdata-platform-lambda-kappa-kafka" >}})

</details>

<details>
<summary><strong>55. [C] 소셜 네트워크 분석(SNA): 속성과 Centrality</strong></summary>

- **1. 정의 (1줄)**: 사회연결망 이론을 바탕으로 소셜 네트워크의 형태·연결 구조·연결 강도를 계량화해 분석하는 비정형 데이터마이닝 기법이다.
- **2. 구성도 (네모 3개)**: `[Density 분석]  ↔  [Centrality 분석]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `Density` · `Neighbor` · `Centrality`
- **두음 힌트**: 응·구·명·범·중 (SNA 5대 속성: 응집력 Cohesion, 구조적 동위성 Equivalence, 명성 Prominence, 범위 Range, 중계 Brokerage)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/sna-social-network-analysis" >}})

</details>

<details>
<summary><strong>56. [C] 스택과 큐: 입출력 원리와 순환큐 구현</strong></summary>

- **1. 정의 (1줄)**: 한쪽 끝(Top)에서 삽입·삭제하는 후입선출(LIFO) 스택과, Rear 삽입·Front 삭제의 선입선출(FIFO) 큐를 다루는 선형 자료구조이다.
- **2. 구성도 (네모 3개)**: `[Stack: LIFO]  ↔  [Queue: FIFO]  →  [순환큐·연결구조 구현]`
- **3. 키워드 (3개)**: `LIFO` · `FIFO` · `Push/Pop`
- **두음 힌트**: LIFO·FIFO (스택은 Last In First Out, 큐는 First In First Out)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/stack-queue-linear-structures" >}})

</details>

<details>
<summary><strong>57. [C] 연합학습과 전이학습</strong></summary>

- **1. 정의 (1줄)**: 원본 데이터를 이동하지 않고 로컬 학습 가중치만 서버로 집계해 통합 모델을 만드는 분산 학습이 연합학습이다.
- **2. 구성도 (네모 3개)**: `[연합학습]  ↔  [전이학습]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `FedAvg` · `차등 프라이버시` · `Secure Aggregation`
- **두음 힌트**: 배·로·전·집·반 (연합학습 5단계: 모델 배포, 로컬 학습, 파라미터 전송, 집계, 반복)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/federated-transfer-learning" >}})

</details>

<details>
<summary><strong>58. [C] 의사결정나무: 형성절차와 지니·엔트로피 지수</strong></summary>

- **1. 정의 (1줄)**: 속성별 분할 기준으로 데이터를 재귀 분할하는 지도학습 기법이다.
- **2. 구성도 (네모 3개)**: `[CART]  ↔  [C4.5]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `분리기준` · `가지치기` · `Gini Index`
- **두음 힌트**: 형·가·타·해 (의사결정나무 형성 4단계: 형성, 가지치기, 타당성 평가, 해석 및 예측)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/decision-tree-gini-entropy" >}})

</details>

<details>
<summary><strong>59. [C] 추천 시스템 (콘텐츠 기반·협업 필터링·행렬분해)</strong></summary>

- **1. 정의 (1줄)**: 사용자의 과거 행동 이력(클릭·구매·평점)과 아이템 속성을 분석해 개인에게 가장 적합한 상품·콘텐츠를 예측·제시하는 기계학습 기반 개인화 추천 시스템
- **2. 구성도 (네모 3개)**: `[사용자·아이템 행동]  →  [콘텐츠·협업·행렬분해]  →  [개인화 추천]`
- **3. 키워드 (3개)**: `콘텐츠 기반 필터링(CBF)` · `협업 필터링(CF)` · `행렬분해(SVD/ALS)`
- **두음 힌트**: 콘·협·하 (추천 3대 방식: 콘텐츠 기반, 협업 필터링 CF, 하이브리드)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/recommender-system-cf-mf" >}})

</details>

<details>
<summary><strong>60. [C] 텍스트 마이닝과 오피니언 마이닝: 비정형 데이터 분석</strong></summary>

- **1. 정의 (1줄)**: 비정형 텍스트에서 자연어처리(NLP)로 패턴과 정보를 추출하는 텍스트 마이닝과, 긍·부정 감성 판별에 특화된 오피니언 마이닝을 다룬다.
- **2. 구성도 (네모 3개)**: `[텍스트 마이닝]  ↔  [오피니언 마이닝]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `NLP` · `TF-IDF` · `형태소 분석`
- **두음 힌트**: 수·전·의·의·패·정 (텍스트 마이닝 분석절차 6단계: 수집, 전처리, 의미변환, 의미추출, 패턴분석, 정보표현·평가)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/03_DataProcessing/text-mining-opinion-mining" >}})

</details>
