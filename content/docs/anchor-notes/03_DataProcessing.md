---
title: "데이터처리 앵커노트"
weight: 3
tags: ["앵커노트", "데이터처리", "백지훈련", "1교시"]
draft: false
---

# 데이터처리 — 3줄 앵커노트 (70개)

> **분포**: **A급 23개** · B급 26개 · C급 21개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 (1줄) ② 구성도 (네모 3개) ③ 키워드 (3개)**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(두음과 상세 답안은 링노트·서브노트 참고)*

## A급 — 매일 2분 착화 (최우선) (23개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details id="03_DataProcessing_ai-training-data-quality">
<summary><strong>01. [A] AI 학습용 데이터 품질관리</strong></summary>

- **1. 정의 (1줄)**: GIGO 원칙에 따라 AI 학습 데이터셋의 정확성·완전성·일관성·대표성·편향 없음을 생애주기 전반에서 체계적으로 검증·확보하는 품질관리 활동이다.
- **2. 구성도 (네모 3개)**: `[기획·수집]  →  [어노테이션]  →  [배포·폐기]`
- **3. 키워드 (3개)**: `6대 특성(대·다·대·레·균·시)` · `IAA(Cohen's Kappa)` · `개념 드리프트`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "9" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/ai-training-data-quality" >}})

</details>

<details id="03_DataProcessing_cnn-vs-rnn">
<summary><strong>02. [A] CNN과 RNN 비교</strong></summary>

- **1. 정의 (1줄)**: 합성곱 연산으로 이미지 등 격자형 데이터의 공간적·지역적 특징을 계층적으로 추출하는 신경망이 CNN이다.
- **2. 구성도 (네모 3개)**: `[CNN]  ↔  [RNN]  →  [비교축: 최신대체]`
- **3. 키워드 (3개)**: `합성곱(Convolution)` · `Pooling` · `순환(Recurrence)`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "9" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/cnn-vs-rnn" >}})

</details>

<details id="03_DataProcessing_db-concurrency-control">
<summary><strong>03. [A] DB 동시성 제어 및 격리수준</strong></summary>

- **1. 정의 (1줄)**: 동시성 제어는 트랜잭션 충돌을 관리하고, 격리수준은 동시 실행 중 허용되는 관찰과 이상 현상의 범위를 정한다.
- **2. 구성도 (네모 3개)**: `[동시 접근] → [격리수준과 잠금·MVCC] → [허용되는 이상 현상 확인]`
- **3. 키워드 (3개)**: `격리수준` · `잠금·MVCC` · `더티 리드·반복 불가능 읽기·팬텀`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-concurrency-control" >}})

</details>

<details id="03_DataProcessing_db-integrity-constraints">
<summary><strong>04. [A] DB 무결성 제약조건 및 참조 무결성</strong></summary>

- **1. 정의 (1줄)**: 무결성 제약은 열의 허용값, 행의 식별자, 테이블 간 참조 관계 등 선언한 규칙을 DBMS가 검사하도록 한다.
- **2. 구성도 (네모 3개)**: `[삽입·수정·삭제] → [도메인·개체·참조 제약 검사] → [반영·거부·참조 동작]`
- **3. 키워드 (3개)**: `도메인 무결성` · `개체 무결성` · `참조 무결성`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-integrity-constraints" >}})

</details>

<details id="03_DataProcessing_db-index-structures">
<summary><strong>05. [A] DB 인덱스: 클러스터드 vs 논클러스터드</strong></summary>

- **1. 정의 (1줄)**: SQL Server에서 클러스터형 인덱스의 리프는 데이터 행을 담고, 비클러스터형은 키와 행 위치자 등을 담는다.
- **2. 구성도 (네모 3개)**: `[클러스터드: 리프=데이터 행] ↔ [논클러스터드: 리프=행 위치자] / [비교축: 리프 구성·추가 조회]`
- **3. 키워드 (3개)**: `B+Tree` · `RID/PK 위치자` · `선택도(Selectivity)`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-index-structures" >}})

</details>

<details id="03_DataProcessing_db-partitioning-sharding">
<summary><strong>06. [A] DB 파티셔닝 및 샤딩</strong></summary>

- **1. 정의 (1줄)**: 단일 DBMS 내부에서 대용량 테이블을 논리적으로 분할해 관리·조회 효율을 높이는 기술이 파티셔닝이다.
- **2. 구성도 (네모 3개)**: `[대용량 테이블·DB]  →  [Partition / Shard Key 분산]  →  [확장성·병렬처리]`
- **3. 키워드 (3개)**: `수직/수평 파티셔닝` · `범·해·리·컴` · `샤드 키(Shard Key)`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-partitioning-sharding" >}})

</details>

<details id="03_DataProcessing_db-recovery-aries">
<summary><strong>07. [A] DB 회복 기법 및 ARIES</strong></summary>

- **1. 정의 (1줄)**: ARIES는 WAL과 체크포인트를 바탕으로 분석·재실행·취소를 수행하는 트랜잭션 회복 알고리즘이다.
- **2. 구성도 (네모 3개)**: `[WAL·체크포인트]  →  [Analysis·Redo·Undo]  →  [장애복구·일관성]`
- **3. 키워드 (3개)**: `WAL` · `Steal/No-Force` · `ARIES(분·리·언)`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-recovery-aries" >}})

</details>

<details id="03_DataProcessing_ml-basics-knn-kmeans-dbscan__3">
<summary><strong>08. [A] DBSCAN (밀도 기반 공간 군집화)</strong></summary>

- **1. 정의 (1줄)**: 반경(Eps) 내 최소 이웃 수(MinPts) 기준으로 데이터를 핵심점·경계점·노이즈점으로 분류해 밀도가 높은 영역을 연결하는 비지도 군집화이다.
- **2. 구성도 (네모 3개)**: `[반경(Eps)·최소점(MinPts)]  →  [핵심·경계·노이즈 분류]  →  [비구형 군집·이상치 탐지]`
- **3. 키워드 (3개)**: `Eps(반경)` · `MinPts(최소점수)` · `핵심점/경계점/노이즈점`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "8" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/ml-basics-knn-kmeans-dbscan" >}})

</details>

<details id="03_DataProcessing_nosql-types-modeling__3">
<summary><strong>09. [A] Graph DB (그래프 데이터베이스)</strong></summary>

- **1. 정의 (1줄)**: 그래프 DB는 노드와 관계를 직접 모델링해 여러 단계로 연결된 데이터를 탐색하는 데이터베이스다.
- **2. 구성도 (네모 3개)**: `[노드·관계·속성] → [관계 따라 탐색] → [다단계 관계 분석]`
- **3. 키워드 (3개)**: `노드·관계` · `속성 그래프` · `그래프 순회`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/nosql-types-modeling" >}})

</details>

<details id="03_DataProcessing_ml-basics-knn-kmeans-dbscan__2">
<summary><strong>10. [A] K-means (K-평균 군집화)</strong></summary>

- **1. 정의 (1줄)**: K-means는 K개 중심에 데이터를 할당하고 중심을 반복 갱신해 군집 내 제곱오차를 줄이는 군집 알고리즘이다.
- **2. 구성도 (네모 3개)**: `[군집 수 K·초기중심점]  →  [할당·Centroid 반복갱신]  →  [SSE 최소화·Elbow 선정]`
- **3. 키워드 (3개)**: `중심점(Centroid)` · `SSE 최소화` · `엘보우(Elbow) 기법`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "8" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/ml-basics-knn-kmeans-dbscan" >}})

</details>

<details id="03_DataProcessing_ml-basics-knn-kmeans-dbscan__1">
<summary><strong>11. [A] KNN (K-최근접 이웃 알고리즘)</strong></summary>

- **1. 정의 (1줄)**: KNN은 가장 가까운 K개 학습 데이터의 다수결이나 평균으로 분류·회귀하는 지도학습 기법이다.
- **2. 구성도 (네모 3개)**: `[Lazy Learning·스케일링]  →  [거리기반 K개 이웃탐색]  →  [다수결(분류)·평균(회귀)]`
- **3. 키워드 (3개)**: `Lazy Learning` · `유클리드/맨해튼 거리` · `하이퍼파라미터 K`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "8" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/ml-basics-knn-kmeans-dbscan" >}})

</details>

<details id="03_DataProcessing_sql-join-optimizer__2">
<summary><strong>12. [A] SQL 물리 조인 알고리즘 (NL·Sort-Merge·Hash Join)</strong></summary>

- **1. 정의 (1줄)**: 물리 조인은 NL의 반복 조회, Sort-Merge의 정렬·병합, Hash의 해시 구축·탐색으로 행을 결합한다.
- **2. 구성도 (네모 3개)**: `[NL: 외부 행마다 내부 조회] / [Sort-Merge: 정렬 후 병합] / [Hash: 해시 구축·탐색]`
- **3. 키워드 (3개)**: `입력 행 수·인덱스` · `정렬·병합` · `동등 조건·해시`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/sql-join-optimizer" >}})

</details>

<details id="03_DataProcessing_sql-join-optimizer__3">
<summary><strong>13. [A] SQL 옵티마이저 (RBO vs CBO)</strong></summary>

- **1. 정의 (1줄)**: 사용자가 작성한 선언형 SQL을 분석해 가장 적은 비용으로 실행할 최적 실행계획(Execution Plan)을 생성하는 DBMS 핵심 엔진이다.
- **2. 구성도 (네모 3개)**: `[RBO: 고정 규칙기반]  ↔  [CBO: 통계·비용기반]  →  [비교축: 기준·카디널리티·계획]`
- **3. 키워드 (3개)**: `RBO(규칙기반)` · `CBO(비용기반)` · `통계정보/카디널리티 추정`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/sql-join-optimizer" >}})

</details>

<details id="03_DataProcessing_text2sql">
<summary><strong>14. [A] TEXT2SQL: 자연어의 SQL 변환</strong></summary>

- **1. 정의 (1줄)**: 사용자의 자연어 질의를 SQL 문장으로 자동 변환해 주는 기술이다.
- **2. 구성도 (네모 3개)**: `[자연어 질의]  →  [SQL 생성]  →  [결과 반환]`
- **3. 키워드 (3개)**: `LLM` · `스키마 인식` · `의도 파악`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "10" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/text2sql" >}})

</details>

<details id="03_DataProcessing_ml-performance-metrics">
<summary><strong>15. [A] 기계학습 성능평가 지표</strong></summary>

- **1. 정의 (1줄)**: 혼동행렬로 특정 임곗값의 정밀도·재현율·F1을 계산하고, ROC 곡선과 AUC로 임곗값 전반의 판별력을 평가한다.
- **2. 구성도 (네모 3개)**: `[실제값·예측 점수] → [고정 임곗값: 혼동행렬·F1] ↔ [임곗값 변화: ROC·AUC]`
- **3. 키워드 (3개)**: `혼동행렬(TP/FP/FN/TN)` · `정밀도·재현율·F1` · `ROC-AUC`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "8" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/ml-performance-metrics" >}})

</details>

<details id="03_DataProcessing_data-quality-iso8000">
<summary><strong>16. [A] 데이터 품질관리 및 ISO 8000</strong></summary>

- **1. 정의 (1줄)**: 데이터 자산의 신뢰성과 정합성을 유지하는 품질관리·거버넌스 체계로, 데이터 자체와 관리 프로세스를 평가하는 국제표준 ISO 8000을 기반으로 수행한다.
- **2. 구성도 (네모 3개)**: `[데이터 표준]  →  [옵저버빌리티]  →  [정제·거버넌스]`
- **3. 키워드 (3개)**: `ISO 8000(구·의·적)` · `품질 6차원` · `데이터 프로파일링`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-quality-iso8000" >}})

</details>

<details id="03_DataProcessing_vector-database-hnsw-ivf">
<summary><strong>17. [A] 벡터 데이터베이스와 HNSW/IVF 검색 알고리즘</strong></summary>

- **1. 정의 (1줄)**: 벡터 DB는 임베딩을 저장하고 HNSW·IVF 등으로 유사한 벡터를 근사 검색한다.
- **2. 구성도 (네모 3개)**: `[HNSW: 계층 그래프 탐색] ↔ [IVF: 가까운 버킷 탐색] / [비교축: 인덱스 구조·탐색 범위]`
- **3. 키워드 (3개)**: `ANN` · `HNSW` · `IVF`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "10" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/vector-database-hnsw-ivf" >}})

</details>

<details id="03_DataProcessing_db-cap-pacelc">
<summary><strong>18. [A] 분산 데이터베이스의 CAP 및 PACELC 이론</strong></summary>

- **1. 정의 (1줄)**: CAP는 네트워크 분할 시 일관성과 가용성의 절충을, PACELC는 정상 시 지연과 일관성의 절충까지 설명한다.
- **2. 구성도 (네모 3개)**: `[Partition 발생: A↔C]  →  [Else 정상: L↔C]  →  [시스템 트레이드오프]`
- **3. 키워드 (3개)**: `일·가·분` · `PA/EL vs PC/EC` · `결과적 일관성(Eventual)`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-cap-pacelc" >}})

</details>

<details id="03_DataProcessing_clustering-som-silhouette">
<summary><strong>19. [A] 비지도 군집분석: SOM과 실루엣 계수</strong></summary>

- **1. 정의 (1줄)**: SOM은 입력의 위상을 보존해 격자에 투영하고, 실루엣 계수는 군집 내 응집도와 군집 간 분리도를 평가한다.
- **2. 구성도 (네모 3개)**: `[입력 벡터] → [SOM: BMU 선정·이웃 갱신] → [군집 평가: 실루엣 계수]`
- **3. 키워드 (3개)**: `BMU` · `이웃 가중치 갱신` · `실루엣: 군집 내 a / 최근접 타 군집 b`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "8" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/clustering-som-silhouette" >}})

</details>

<details id="03_DataProcessing_time-series-anomaly-detection">
<summary><strong>20. [A] 시계열 데이터 이상치 탐지</strong></summary>

- **1. 정의 (1줄)**: 시간 순서대로 수집되는 데이터에서 정상 패턴을 벗어난 비정상 관측값을 실시간으로 식별하는 분석 기법이다.
- **2. 구성도 (네모 3개)**: `[정상패턴 학습]  →  [스트리밍·슬라이딩윈도우·온라인학습]  →  [실시간 알림·재학습]`
- **3. 키워드 (3개)**: `점/문맥적/집단적 이상치` · `개념드리프트` · `STL분해`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/time-series-anomaly-detection" >}})

</details>

<details id="03_DataProcessing_time-series-analysis-arima">
<summary><strong>21. [A] 시계열 분석: 정상성과 AR·MA·ARIMA</strong></summary>

- **1. 정의 (1줄)**: ARIMA는 차분으로 정상성을 확보한 시계열에서 과거 관측값과 오차를 이용해 미래 값을 예측하는 모형이다.
- **2. 구성도 (네모 3개)**: `[비정상 시계열] → [I(d): 차분·정상성 확인] → [AR(p): 과거값 / MA(q): 과거오차]`
- **3. 키워드 (3개)**: `정상성·차분` · `AR(p)·PACF` · `MA(q)·ACF`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/time-series-analysis-arima" >}})

</details>

<details id="03_DataProcessing_static-dynamic-sql">
<summary><strong>22. [A] 정적 SQL과 동적 SQL</strong></summary>

- **1. 정의 (1줄)**: 정적 SQL은 문장 구조가 미리 정해지고, 동적 SQL은 실행 시점에 문장 구조를 결정한다.
- **2. 구성도 (네모 3개)**: `[정적: 사전에 문장 확정] ↔ [동적: 실행 중 문장 결정] / [비교축: 결정 시점·유연성]`
- **3. 키워드 (3개)**: `PreparedStatement` · `EXECUTE IMMEDIATE` · `실행 계획 재사용`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/static-dynamic-sql" >}})

</details>

<details id="03_DataProcessing_synthetic-data">
<summary><strong>23. [A] 합성데이터 (Synthetic Data)</strong></summary>

- **1. 정의 (1줄)**: 실제 데이터를 직접 사용하지 않고 생성 모델로 원본의 통계적 분포와 상관관계를 모사해 인공적으로 생성한 데이터이다.
- **2. 구성도 (네모 3개)**: `[실데이터 분포 학습]  →  [합성데이터 생성]  →  [AI 학습 활용]`
- **3. 키워드 (3개)**: `GAN` · `VAE` · `확산모델(Diffusion)`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "9" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/synthetic-data" >}})

</details>

## B급 — 주 2~3회 확장 (26개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details id="03_DataProcessing_data-modeling-erd-relationship__1">
<summary><strong>24. [B] ERD 및 관계형 데이터 모델</strong></summary>

- **1. 정의 (1줄)**: ERD는 개체·속성·관계를 표현하고, 관계형 모델은 이를 테이블과 키·무결성 제약으로 구체화한다.
- **2. 구성도 (네모 3개)**: `[개체·속성·관계(ERD)]  →  [개념→논리→물리 변환]  →  [릴레이션·PK/FK 무결성]`
- **3. 키워드 (3개)**: `개체/속성/관계` · `카디널리티(1:1/1:N/M:N)` · `PK/FK`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-modeling-erd-relationship" >}})

</details>

<details id="03_DataProcessing_nosql-types-modeling__2">
<summary><strong>25. [B] NewSQL 및 인메모리 DB</strong></summary>

- **1. 정의 (1줄)**: NewSQL은 분산 확장과 SQL 트랜잭션을 결합하고, 인메모리 DB는 주 데이터를 메모리에 둔다. 두 특성은 함께 구현할 수 있다.
- **2. 구성도 (네모 3개)**: `[NewSQL: ACID+수평확장]  ↔  [인메모리: RAM·초저지연]  →  [비교축: 영속성·일관성·용도]`
- **3. 키워드 (3개)**: `NewSQL` · `ACID+수평확장` · `인메모리 DB(Redis)`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/nosql-types-modeling" >}})

</details>

<details id="03_DataProcessing_svm-classification">
<summary><strong>26. [B] SVM: 마진 분류와 커널 트릭</strong></summary>

- **1. 정의 (1줄)**: 클래스 간 마진(결정경계와 서포트 벡터의 거리)을 최대화하는 최적 초평면을 탐색하는 지도학습 이진 분류 알고리즘이다.
- **2. 구성도 (네모 3개)**: `[학습 데이터] → [서포트 벡터·최대 마진] → [커널로 비선형 분류]`
- **3. 키워드 (3개)**: `마진(Margin)` · `서포트 벡터` · `하드/소프트 마진`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "8" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/svm-classification" >}})

</details>

<details id="03_DataProcessing_kfold-cross-validation">
<summary><strong>27. [B] k-fold 교차검증과 머신러닝 모델 평가 절차</strong></summary>

- **1. 정의 (1줄)**: 전체 데이터를 k개 폴드로 나누어 각 폴드를 1회씩 검증셋, 나머지를 학습셋으로 k번 반복 평가해 일반화 성능을 안정적으로 추정하는 기법이다.
- **2. 구성도 (네모 3개)**: `[데이터를 k개 폴드로 분할] → [k−1개 학습·1개 검증 교대] → [k회 검증 지표 평균]`
- **3. 키워드 (3개)**: `k-fold` · `Stratified k-fold` · `Leave-One-Out`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "8" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/kfold-cross-validation" >}})

</details>

<details id="03_DataProcessing_spatial-database-gis">
<summary><strong>28. [B] 공간 데이터베이스: 공간 연산자와 R-Tree 인덱스</strong></summary>

- **1. 정의 (1줄)**: 점·선·면 등 공간 객체(Geometry)와 위상관계를 OGC Simple Features 표준으로 저장·분석하는 전문 DB이다.
- **2. 구성도 (네모 3개)**: `[공간 객체·좌표]  →  [R-Tree 필터·공간연산]  →  [GIS 질의·분석]`
- **3. 키워드 (3개)**: `OGC Simple Features` · `Geometry` · `MBR`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/spatial-database-gis" >}})

</details>

<details id="03_DataProcessing_public-data-quality-certification">
<summary><strong>29. [B] 공공데이터 품질인증</strong></summary>

- **1. 정의 (1줄)**: 공공데이터 품질인증은 기관이 보유한 DB의 품질과 기관의 품질관리 체계를 함께 심사해 우수 기관에 인증을 부여하는 제도다.
- **2. 구성도 (네모 3개)**: `[대상 기관·DB 선정] → [데이터 품질·관리 체계 심사] → [기관 인증·개선]`
- **3. 키워드 (3개)**: `공공데이터법 제22조 품질관리` · `기관 단위 심사` · `데이터산업법상 품질인증과 구분`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/public-data-quality-certification" >}})

</details>

<details id="03_DataProcessing_basic-data-structures">
<summary><strong>30. [B] 기본 자료구조: 연결 리스트와 이진 탐색 트리</strong></summary>

- **1. 정의 (1줄)**: 연결 리스트는 삽입 위치와 필요한 노드를 알면 O(1)에 링크를 바꾼다. 이진 탐색 트리의 탐색은 높이 h에 대해 O(h)다.
- **2. 구성도 (네모 3개)**: `[연결 리스트: 순차 탐색] ↔ [BST: 키 비교·분기] → [균형 여부와 연산 비용]`
- **3. 키워드 (3개)**: `노드 연결` · `BST 정렬 규칙` · `균형 시 탐색 O(log n)`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/basic-data-structures" >}})

</details>

<details id="03_DataProcessing_data-valuation">
<summary><strong>31. [B] 데이터 가치평가</strong></summary>

- **1. 정의 (1줄)**: 데이터 거래와 활용 시 자산의 경제적 가치를 비용·시장·수익·옵션 접근법으로 객관적으로 산정하는 평가 체계이다.
- **2. 구성도 (네모 3개)**: `[데이터 범위·권리 식별]  →  [비용·수익·시장가치 산정]  →  [거래·자산·투자 의사결정]`
- **3. 키워드 (3개)**: `비경합성` · `데이터산업진흥법` · `비용/시장/수익/옵션 접근법`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-valuation" >}})

</details>

<details id="03_DataProcessing_data-lake-data-fabric">
<summary><strong>32. [B] 데이터 레이크와 데이터 패브릭</strong></summary>

- **1. 정의 (1줄)**: 데이터 레이크는 원천 데이터를 모아 저장하고, 데이터 패브릭은 메타데이터로 분산 데이터를 연결·관리한다.
- **2. 구성도 (네모 3개)**: `[레이크: 원천 데이터 저장] ↔ [패브릭: 메타데이터 기반 연결] / [비교축: 저장·통합 관리]`
- **3. 키워드 (3개)**: `Schema on Read` · `Data Swamp` · `데이터 카탈로그`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-lake-data-fabric" >}})

</details>

<details id="03_DataProcessing_db-normalization">
<summary><strong>33. [B] 데이터 모델링 및 정규화</strong></summary>

- **1. 정의 (1줄)**: 데이터 중복을 제거해 삽입·삭제·수정 이상현상을 방지하는 단계적 설계 기법이 정규화이다.
- **2. 구성도 (네모 3개)**: `[비정규·함수종속]  →  [1NF·2NF·3NF·BCNF]  ↔  [성능 위한 반정규화]`
- **3. 키워드 (3개)**: `이상현상` · `함수적 종속성(FD)` · `결정자/종속자`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-normalization" >}})

</details>

<details id="03_DataProcessing_data-analysis-flow-eda">
<summary><strong>34. [B] 데이터 분석 Flow: EDA-전처리-모델링-평가</strong></summary>

- **1. 정의 (1줄)**: 탐색적 데이터 분석(EDA)·전처리·모델링·평가가 순환 연결되어 인사이트와 비즈니스 가치를 창출하는 체계적 분석 프로세스이다.
- **2. 구성도 (네모 3개)**: `[데이터 EDA]  →  [데이터 전처리]  →  [분석 모델링]`
- **3. 키워드 (3개)**: `EDA` · `데이터 전처리` · `지도학습/비지도학습`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-analysis-flow-eda" >}})

</details>

<details id="03_DataProcessing_data-observability-swamp">
<summary><strong>35. [B] 데이터 옵저버빌리티와 데이터 늪</strong></summary>

- **1. 정의 (1줄)**: 데이터 파이프라인의 상태·품질·흐름을 실시간으로 이해하고 진단하는 능력이 데이터 관측가능성이다.
- **2. 구성도 (네모 3개)**: `[데이터 파이프라인]  →  [신선도·분포·계보·품질 관측]  →  [데이터 늪 예방]`
- **3. 키워드 (3개)**: `Five Pillars` · `데이터 다운타임` · `데이터 카탈로그`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-observability-swamp" >}})

</details>

<details id="03_DataProcessing_db-ansi-sparc-architecture">
<summary><strong>36. [B] 데이터베이스 ANSI/SPARC 3단계 아키텍처</strong></summary>

- **1. 정의 (1줄)**: 1975년 ANSI 산하 SPARC 위원회가 정의한 DBMS 표준 구조로, 데이터를 외부(사용자)·개념(전사)·내부(물리 저장)의 3단계로 추상화한다.
- **2. 구성도 (네모 3개)**: `[사용자 A/B/C]  →  [개념 단계]  →  [물리적 저장 장치]`
- **3. 키워드 (3개)**: `외부 스키마(View)` · `개념 스키마` · `내부 스키마`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-ansi-sparc-architecture" >}})

</details>

<details id="03_DataProcessing_dataops-vs-devops">
<summary><strong>37. [B] 데이터옵스(DataOps)와 데브옵스(DevOps) 비교</strong></summary>

- **1. 정의 (1줄)**: DataOps는 수집·변환·제공 파이프라인에 자동 시험과 지속적인 관측을 적용해 데이터 변경과 품질을 관리한다.
- **2. 구성도 (네모 3개)**: `[DevOps]  ↔  [DataOps]  →  [비교축: 대상/핵심·검증]`
- **3. 키워드 (3개)**: `DataOps` · `DevOps` · `통계적 공정관리(SPC)`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/dataops-vs-devops" >}})

</details>

<details id="03_DataProcessing_sampling-filtering-techniques">
<summary><strong>38. [B] 랜덤 샘플링과 필터링 기법</strong></summary>

- **1. 정의 (1줄)**: 샘플링은 모집단의 일부를 표본으로 뽑고, 필터링은 조건에 맞는 데이터를 선별한다.
- **2. 구성도 (네모 3개)**: `[대량 데이터] → { [샘플링: 무작위·층화] ｜ [필터링: 규칙·모델] }`
- **3. 키워드 (3개)**: `단순무작위 추출` · `층화 추출` · `규칙·모델 필터링`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/sampling-filtering-techniques" >}})

</details>

<details id="03_DataProcessing_ensemble-bagging-boosting-randomforest__1">
<summary><strong>39. [B] 배깅 (Bagging) 및 랜덤포레스트 (Random Forest)</strong></summary>

- **1. 정의 (1줄)**: 배깅은 복원추출 표본별 모델의 예측을 합쳐 분산을 줄인다. 랜덤 포레스트는 각 분기에서 후보 특성도 무작위로 고른다.
- **2. 구성도 (네모 3개)**: `[부트스트랩·피처무작위]  →  [병렬 학습·다수결결합]  →  [분산(과적합) 감소]`
- **3. 키워드 (3개)**: `Bootstrap(복원추출)` · `병렬 학습` · `분산 감소`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "8" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/ensemble-bagging-boosting-randomforest" >}})

</details>

<details id="03_DataProcessing_ensemble-bagging-boosting-randomforest__2">
<summary><strong>40. [B] 부스팅 (Boosting: AdaBoost·GBM·XGBoost·LightGBM)</strong></summary>

- **1. 정의 (1줄)**: 부스팅은 약한 학습기를 순차적으로 더해 이전 모델의 오차를 보완한다. AdaBoost는 표본 가중치를, GBM은 손실의 기울기를 이용한다.
- **2. 구성도 (네모 3개)**: `[현재 앙상블] → [표본 재가중 또는 음의 기울기 학습] → [새 학습기 결합]`
- **3. 키워드 (3개)**: `순차(직렬) 학습` · `오차 가중치/잔차 학습` · `편향 감소`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "8" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/ensemble-bagging-boosting-randomforest" >}})

</details>

<details id="03_DataProcessing_bloom-filter">
<summary><strong>41. [B] 블룸 필터 (Bloom Filter)</strong></summary>

- **1. 정의 (1줄)**: 극소량의 메모리로 원소의 미포함은 확실히, 포함 여부는 가능성으로 판별하는 확률적 자료구조이다.
- **2. 구성도 (네모 3개)**: `[원소·k개 해시]  →  [비트배열 설정·조회]  →  [부재 확정·오탐 허용]`
- **3. 키워드 (3개)**: `비트배열(Bit Array)` · `k개 해시함수` · `False Positive`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/bloom-filter" >}})

</details>

<details id="03_DataProcessing_bigdata-platform-lambda-kappa-kafka__1">
<summary><strong>42. [B] 빅데이터 람다 · 카파 아키텍처</strong></summary>

- **1. 정의 (1줄)**: 대규모 데이터를 저지연·고정확으로 처리하기 위한 대표 아키텍처 패턴이다.
- **2. 구성도 (네모 3개)**: `[람다: 배치·스피드·서빙]  ↔  [카파: 단일 로그스트림]  →  [비교축: 계층·재처리·복잡도]`
- **3. 키워드 (3개)**: `6V` · `Lambda(배·스·서)` · `Kappa`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/bigdata-platform-lambda-kappa-kafka" >}})

</details>

<details id="03_DataProcessing_data-modeling-erd-relationship__2">
<summary><strong>43. [B] 슈퍼타입 / 서브타입 데이터 모델링</strong></summary>

- **1. 정의 (1줄)**: 공통 속성은 상위 슈퍼타입에, 고유 속성은 하위 서브타입에 분리해 상속 구조를 표현하는 논리 모델링 기법이다.
- **2. 구성도 (네모 3개)**: `[공통(슈퍼)·고유(서브)]  →  [변별자·배타/포함 제약]  →  [싱글·플러스·개별 변환]`
- **3. 키워드 (3개)**: `변별자(Discriminator)` · `배타적/포함적` · `완전/부분 제약`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-modeling-erd-relationship" >}})

</details>

<details id="03_DataProcessing_data-modeling-erd-relationship__3">
<summary><strong>44. [B] 식별자 관계 vs 비식별자 관계</strong></summary>

- **1. 정의 (1줄)**: 식별 관계에서는 부모 키가 자식 기본키의 일부이고, 비식별 관계에서는 외래키로만 참조된다.
- **2. 구성도 (네모 3개)**: `[식별자: PK전이·실선]  ↔  [비식별자: 일반FK·점선]  →  [비교축: 종속성·키비대화·조인]`
- **3. 키워드 (3개)**: `PK 전이` · `실선(식별자) vs 점선(비식별자)` · `복합키 비대화`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-modeling-erd-relationship" >}})

</details>

<details id="03_DataProcessing_outlier-detection">
<summary><strong>45. [B] 아웃라이어(이상치) 탐지</strong></summary>

- **1. 정의 (1줄)**: 통계적으로 평균 ±2σ(3σ) 범위를 벗어나는 등 다른 데이터와 현저히 다른 패턴을 보이는 관측값을 탐지하는 기법이다.
- **2. 구성도 (네모 3개)**: `[데이터 관측값]  →  [밀도 기반]  →  [보존·별도 모델링 or 제거]`
- **3. 키워드 (3개)**: `전역/맥락/군집 이상치` · `IQR` · `Z-score`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/outlier-detection" >}})

</details>

<details id="03_DataProcessing_association-rule-analysis">
<summary><strong>46. [B] 연관 규칙 분석: 지지도·신뢰도·향상도</strong></summary>

- **1. 정의 (1줄)**: 트랜잭션 데이터에서 항목 간 동시 출현 패턴을 지지도·신뢰도·향상도로 정량화해 규칙을 도출하는 데이터마이닝 기법이다.
- **2. 구성도 (네모 3개)**: `[지지도]  →  [신뢰도]  →  [향상도]`
- **3. 키워드 (3개)**: `Support` · `Confidence` · `Lift`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "9" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/association-rule-analysis" >}})

</details>

<details id="03_DataProcessing_opensource-dbms-migration">
<summary><strong>47. [B] 오픈소스 DBMS 전환 및 마이그레이션</strong></summary>

- **1. 정의 (1줄)**: 비용 절감과 벤더 종속성 탈피를 위해 상용 DBMS(Oracle 등)를 오픈소스 DBMS(PostgreSQL, MySQL 등)로 전환하는 작업이다.
- **2. 구성도 (네모 3개)**: `[현황분석 AS-IS]  →  [데이터 이전]  →  [안정화·모니터링]`
- **3. 키워드 (3개)**: `벤더 종속성(Lock-in)` · `PL/SQL→PL/pgSQL` · `AWS SCT/pgloader/Ora2Pg`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/opensource-dbms-migration" >}})

</details>

<details id="03_DataProcessing_data-annotation">
<summary><strong>48. [B] 이미지 데이터 어노테이션</strong></summary>

- **1. 정의 (1줄)**: AI·ML 모델 학습을 위해 원시 이미지에 레이블·메타데이터·주석을 부착하는 데이터 전처리 작업이다.
- **2. 구성도 (네모 3개)**: `[원시 이미지]  →  [IAA 측정]  →  [AI 모델 학습 데이터셋]`
- **3. 키워드 (3개)**: `바운딩 박스` · `시맨틱/인스턴스 분할` · `키포인트`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "9" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-annotation" >}})

</details>

<details id="03_DataProcessing_hashing-multidimensional-index">
<summary><strong>49. [B] 확장성 해싱과 다차원 색인구조</strong></summary>

- **1. 정의 (1줄)**: 확장성 해싱은 디렉터리·버킷을 확장하고, 다차원 색인은 여러 좌표로 범위·근접 질의를 지원한다.
- **2. 구성도 (네모 3개)**: `[질의 유형] → { [동등 검색: 해시 버킷 분할] ｜ [공간 범위 검색: R-Tree·MBR] }`
- **3. 키워드 (3개)**: `전역·지역 깊이` · `버킷 분할` · `R-Tree·MBR`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/hashing-multidimensional-index" >}})

</details>

## C급 — 시험 직전 확인 (21개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details id="03_DataProcessing_crud-matrix-data-modeling">
<summary><strong>50. [C] CRUD 매트릭스 (데이터 모델링 상관 분석)</strong></summary>

- **1. 정의 (1줄)**: CRUD 매트릭스는 업무와 데이터 개체를 교차해 생성·조회·수정·삭제 책임과 누락을 확인하는 표다.
- **2. 구성도 (네모 3개)**: `[엔티티 × 단위 프로세스]  →  [작성 원칙]  →  [오류 검증 규칙]`
- **3. 키워드 (3개)**: `CRUD 매트릭스` · `상관 분석` · `엔티티-프로세스 검증`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/crud-matrix-data-modeling" >}})

</details>

<details id="03_DataProcessing_db-capacity-planning">
<summary><strong>51. [C] DB 서버 용량 산정</strong></summary>

- **1. 정의 (1줄)**: 예상 업무량과 데이터 증가율을 분석해 CPU·메모리·디스크·네트워크가 SLA를 만족하는 최적 하드웨어 규모를 사전 산정하는 공학 프로세스이다.
- **2. 구성도 (네모 3개)**: `[사용자·TPS·데이터량]  →  [CPU·메모리·디스크 산정]  →  [여유율·최종 사양]`
- **3. 키워드 (3개)**: `업무량(Workload) 분석` · `SLA` · `TPS`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-capacity-planning" >}})

</details>

<details id="03_DataProcessing_elk-stack-observability">
<summary><strong>52. [C] ELK 스택 (Elasticsearch, Logstash, Kibana)</strong></summary>

- **1. 정의 (1줄)**: ELK는 Logstash로 로그를 수집·변환하고 Elasticsearch에 색인한 뒤 Kibana로 검색·시각화하는 구성이다.
- **2. 구성도 (네모 3개)**: `[서버/앱 로그]  →  [Logstash]  →  [Kibana]`
- **3. 키워드 (3개)**: `ELK Stack` · `Elasticsearch` · `Logstash`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/elk-stack-observability" >}})

</details>

<details id="03_DataProcessing_dw-ldw-dimensional-modeling">
<summary><strong>53. [C] LDW와 DW 다차원 모델링: Star/Snowflake Schema</strong></summary>

- **1. 정의 (1줄)**: LDW는 분산 데이터를 논리적으로 통합하고, 다차원 DW는 사실과 차원을 별·눈송이 스키마로 구성한다.
- **2. 구성도 (네모 3개)**: `[LDW: 논리 통합] ｜ [Star: 차원 직접 연결] ↔ [Snowflake: 차원 정규화]`
- **3. 키워드 (3개)**: `LDW` · `Data Virtualization` · `Star Schema`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/dw-ldw-dimensional-modeling" >}})

</details>

<details id="03_DataProcessing_lsm-tree">
<summary><strong>54. [C] LSM-Tree (Log-Structured Merge-Tree)</strong></summary>

- **1. 정의 (1줄)**: 쓰기 요청을 메모리 버퍼에 누적한 뒤 정렬된 디스크 파일로 일괄 병합해 랜덤 쓰기를 순차 쓰기로 전환하는 자료구조이다.
- **2. 구성도 (네모 3개)**: `[순차 Write·MemTable]  →  [SSTable·Compaction]  →  [Read 병합·조회]`
- **3. 키워드 (3개)**: `MemTable` · `WAL` · `SSTable`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/lsm-tree" >}})

</details>

<details id="03_DataProcessing_nosql-types-modeling__1">
<summary><strong>55. [C] NoSQL 4대 유형 및 Query-Driven 모델링</strong></summary>

- **1. 정의 (1줄)**: 비관계형 데이터 모델과 분산 확장에 초점을 둔 DB군으로 도큐먼트·키밸류·컬럼패밀리·그래프 4대 유형이 있다.
- **2. 구성도 (네모 3개)**: `[문서·KV·컬럼·그래프]  →  [조회중심(Query-Driven)]  →  [샤딩·수평확장·유연스키마]`
- **3. 키워드 (3개)**: `제품별 일관성/트랜잭션` · `Document/Key-Value/Column-family/Graph` · `Query-Driven`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/nosql-types-modeling" >}})

</details>

<details id="03_DataProcessing_olap-oltp-comparison">
<summary><strong>56. [C] OLAP vs OLTP: 비교와 분리운영</strong></summary>

- **1. 정의 (1줄)**: OLTP는 개별 거래의 정확한 처리에, OLAP는 집계 데이터의 다차원 분석에 초점을 둔다.
- **2. 구성도 (네모 3개)**: `[거래 기록: OLTP] → [추출·변환·적재] → [시간·지역별 집계: OLAP]`
- **3. 키워드 (3개)**: `Drill Down/Up` · `Slice/Dice` · `ACID`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/olap-oltp-comparison" >}})

</details>

<details id="03_DataProcessing_overfitting-underfitting">
<summary><strong>57. [C] 과적합과 과소적합</strong></summary>

- **1. 정의 (1줄)**: 훈련 데이터의 노이즈까지 암기해 새 데이터 일반화에 실패하는 과적합과, 모델이 너무 단순해 핵심 패턴조차 배우지 못하는 과소적합을 다룬다.
- **2. 구성도 (네모 3개)**: `[과적합: 학습 오차↓·검증 오차↑] ↔ [과소적합: 둘 다↑] / [비교축: 분산·편향]`
- **3. 키워드 (3개)**: `편향(Bias)` · `분산(Variance)` · `규제(L1/L2)`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "8" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/overfitting-underfitting" >}})

</details>

<details id="03_DataProcessing_sql-join-optimizer__1">
<summary><strong>58. [C] 관계대수 (Relational Algebra)</strong></summary>

- **1. 정의 (1줄)**: 관계형 데이터베이스에서 릴레이션으로부터 원하는 데이터를 추출하는 절차적 질의 언어이다.
- **2. 구성도 (네모 3개)**: `[릴레이션 입력]  →  [순수(σ·π·⋈·÷)·집합연산]  →  [절차적 질의 결과]`
- **3. 키워드 (3개)**: `절차적 언어` · `순수관계연산(σ/π/⋈/÷)` · `일반집합연산(∪/∩/-/×)`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/sql-join-optimizer" >}})

</details>

<details id="03_DataProcessing_data-analysis-governance-maturity">
<summary><strong>59. [C] 데이터 분석 거버넌스: CoA·준비도·성숙도</strong></summary>

- **1. 정의 (1줄)**: 전사 데이터 분석 정책·표준·조직·프로세스를 구축하는 관리 체계이다.
- **2. 구성도 (네모 3개)**: `[CoA·조직]  ↔  [분석 Process]  ↔  [People·Data·Tech 역량]`
- **3. 키워드 (3개)**: `CoA(Center of Analytics)` · `분석 준비도` · `분석 성숙도`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "6" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/data-analysis-governance-maturity" >}})

</details>

<details id="03_DataProcessing_crisp-dm-semma">
<summary><strong>60. [C] 데이터마이닝 방법론: CRISP-DM과 SEMMA</strong></summary>

- **1. 정의 (1줄)**: CRISP-DM은 업무 이해부터 전개까지, SEMMA는 표본 추출부터 모델 평가까지 안내하는 데이터마이닝 절차다.
- **2. 구성도 (네모 3개)**: `[CRISP-DM: 업무 이해~전개] ↔ [SEMMA: 표본 추출~평가] / [비교축: 시작점·전개 범위]`
- **3. 키워드 (3개)**: `SEMMA` · `CRISP-DM` · `계층적 프로세스 모델`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/crisp-dm-semma" >}})

</details>

<details id="03_DataProcessing_db-performance-tuning">
<summary><strong>61. [C] 데이터베이스 튜닝</strong></summary>

- **1. 정의 (1줄)**: 데이터베이스 성능 병목을 체계적으로 진단·제거해 최소 비용으로 최대 성능을 달성하는 최적화 활동이다.
- **2. 구성도 (네모 3개)**: `[병목·슬로우쿼리 탐지]  →  [SQL·인덱스·설계·환경 튜닝]  →  [응답시간·TPS 개선]`
- **3. 키워드 (3개)**: `슬로우 쿼리` · `대기 이벤트` · `실행 계획(EXPLAIN)`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/db-performance-tuning" >}})

</details>

<details id="03_DataProcessing_distributed-db-transparency">
<summary><strong>62. [C] 분산 데이터베이스의 투명성</strong></summary>

- **1. 정의 (1줄)**: 분산 DB의 투명성은 위치·분할·복제 등 물리적 분산의 세부 사항을 감춰 사용자가 하나의 논리적 DB로 접근하게 하는 성질이다.
- **2. 구성도 (네모 3개)**: `[사용자 단일 쿼리]  →  [서울/부산/대구 사이트 분산 저장]  →  [단일 DB처럼 응답]`
- **3. 키워드 (3개)**: `위치 투명성` · `분할 투명성` · `복제 투명성`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/distributed-db-transparency" >}})

</details>

<details id="03_DataProcessing_bigdata-visualization">
<summary><strong>63. [C] 빅데이터 시각화</strong></summary>

- **1. 정의 (1줄)**: 빅데이터 시각화는 분석 목적에 맞게 데이터를 집계해 분포·추세·관계·이상치를 도표나 지도로 보여 주는 기법이다.
- **2. 구성도 (네모 3개)**: `[목적·데이터 이해]  →  [차트·공간·관계 시각화]  →  [검증·인사이트 전달]`
- **3. 키워드 (3개)**: `탐색적/설명적 시각화` · `막대·선·산점도·히트맵·트리맵` · `Tableau/Power BI`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "7" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/bigdata-visualization" >}})

</details>

<details id="03_DataProcessing_sna-social-network-analysis">
<summary><strong>64. [C] 소셜 네트워크 분석(SNA): 속성과 Centrality</strong></summary>

- **1. 정의 (1줄)**: 사회연결망 이론을 바탕으로 소셜 네트워크의 형태·연결 구조·연결 강도를 계량화해 분석하는 비정형 데이터마이닝 기법이다.
- **2. 구성도 (네모 3개)**: `[노드·엣지 관계망] → [밀도: 연결 정도 / 중심성: 노드 중요도] → [구조·영향력 해석]`
- **3. 키워드 (3개)**: `밀도(Density)` · `연결 중심성(Degree)` · `근접·매개 중심성`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "9" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/sna-social-network-analysis" >}})

</details>

<details id="03_DataProcessing_stack-queue-linear-structures">
<summary><strong>65. [C] 스택과 큐: 입출력 원리와 순환큐 구현</strong></summary>

- **1. 정의 (1줄)**: 한쪽 끝(Top)에서 삽입·삭제하는 후입선출(LIFO) 스택과, Rear 삽입·Front 삭제의 선입선출(FIFO) 큐를 다루는 선형 자료구조이다.
- **2. 구성도 (네모 3개)**: `[Stack: LIFO]  ↔  [Queue: FIFO]  →  [순환큐·연결구조 구현]`
- **3. 키워드 (3개)**: `LIFO` · `FIFO` · `Push/Pop`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/stack-queue-linear-structures" >}})

</details>

<details id="03_DataProcessing_federated-transfer-learning">
<summary><strong>66. [C] 연합학습과 전이학습</strong></summary>

- **1. 정의 (1줄)**: 원본 데이터를 이동하지 않고 로컬 학습 가중치만 서버로 집계해 통합 모델을 만드는 분산 학습이 연합학습이다.
- **2. 구성도 (네모 3개)**: `[연합학습]  ↔  [전이학습]  →  [비교축: 목적·핵심이슈]`
- **3. 키워드 (3개)**: `FedAvg` · `차등 프라이버시` · `Secure Aggregation`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "9" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/federated-transfer-learning" >}})

</details>

<details id="03_DataProcessing_decision-tree-gini-entropy">
<summary><strong>67. [C] 의사결정나무: 형성절차와 지니·엔트로피 지수</strong></summary>

- **1. 정의 (1줄)**: 속성별 분할 기준으로 데이터를 재귀 분할하는 지도학습 기법이다.
- **2. 구성도 (네모 3개)**: `[CART]  ↔  [C4.5]  →  [비교축: 분할·목표·기준]`
- **3. 키워드 (3개)**: `분리기준` · `가지치기` · `Gini Index`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "8" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/decision-tree-gini-entropy" >}})

</details>

<details id="03_DataProcessing_recommender-system-cf-mf">
<summary><strong>68. [C] 추천 시스템 (콘텐츠 기반·협업 필터링·행렬분해)</strong></summary>

- **1. 정의 (1줄)**: 사용자의 과거 행동 이력(클릭·구매·평점)과 아이템 속성을 분석해 개인에게 가장 적합한 상품·콘텐츠를 예측·제시하는 기계학습 기반 개인화 추천 시스템
- **2. 구성도 (네모 3개)**: `[사용자·아이템 행동]  →  [콘텐츠·협업·행렬분해]  →  [개인화 추천]`
- **3. 키워드 (3개)**: `콘텐츠 기반 필터링(CBF)` · `협업 필터링(CF)` · `행렬분해(SVD/ALS)`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "9" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/recommender-system-cf-mf" >}})

</details>

<details id="03_DataProcessing_text-mining-opinion-mining">
<summary><strong>69. [C] 텍스트 마이닝과 오피니언 마이닝: 비정형 데이터 분석</strong></summary>

- **1. 정의 (1줄)**: 비정형 텍스트에서 자연어처리(NLP)로 패턴과 정보를 추출하는 텍스트 마이닝과, 긍·부정 감성 판별에 특화된 오피니언 마이닝을 다룬다.
- **2. 구성도 (네모 3개)**: `[텍스트 마이닝]  ↔  [오피니언 마이닝]  →  [비교축: 출력·활용]`
- **3. 키워드 (3개)**: `NLP` · `TF-IDF` · `형태소 분석`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "9" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/text-mining-opinion-mining" >}})

</details>

<details id="03_DataProcessing_bigdata-platform-lambda-kappa-kafka__2">
<summary><strong>70. [C] 하둡 (HDFS) · 아파치 카프카</strong></summary>

- **1. 정의 (1줄)**: 하둡의 HDFS는 파일을 블록 단위로 분산 저장하고, 카프카는 이벤트를 토픽의 파티션에 기록해 여러 소비자에게 전달한다.
- **2. 구성도 (네모 3개)**: `[Kafka(Pub/Sub·파티션)]  →  [실시간 이벤트 스트리밍]  →  [HDFS(대용량 분산저장)]`
- **3. 키워드 (3개)**: `HDFS NameNode/DataNode` · `Kafka Producer/Broker/Consumer` · `Partition`
- **관련 교재**: {{< book-chapter "03_DataProcessing" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/03_DataProcessing/bigdata-platform-lambda-kappa-kafka" >}})

</details>
