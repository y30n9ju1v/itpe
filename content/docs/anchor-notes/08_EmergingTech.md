---
title: "신기술 앵커노트"
weight: 8
tags: ["앵커노트", "신기술", "백지훈련", "1교시"]
draft: false
---

# 신기술 — 3줄 앵커노트 (44개)

> **분포**: **A급 12개** · B급 16개 · C급 16개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 1줄 ② 구성도(네모 3개) ③ 키워드 3개**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요.

## A급 — 매일 2분 착화 (최우선) (12개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] AI 기반 디지털 전환(AX) 및 AI 디지털교과서</strong></summary>

- **1. 정의 (1줄)**: 인공지능을 핵심 동력으로 비즈니스 모델과 조직을 전면 재편하는 AI 전환(AX)과, 학생 개인별 학습 수준에 맞춰 최적화된 학습 경험을 제공하는 지능형 교육 플랫폼인 AI 디지털교과서이다.
- **2. 구성도 (네모 3개)**: `[업무·교육 데이터]  →  [AI 플랫폼·모델·서비스 전환]  →  [개인화·생산성·가치]`
- **3. 키워드 (3개)**: `DX vs AX` · `Data Lake/Lakehouse` · `AutoML`
- **두음 힌트**: 진·비·데·파·스·거 (AX 6단계 추진 절차: AI 성숙도 진단 → 비전/KPI 수립 → 데이터기반 구축 → AI 파일럿 → 스케일업 → AI 거버넌스 체계)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-transformation-digital-textbook" >}})

</details>

<details>
<summary><strong>02. [A] AI 리스크·윤리·거버넌스 표준 (AI RMF·GPAI·ISO 42001·AI윤리기준·AI신뢰성)</strong></summary>

- **1. 정의 (1줄)**: AI 리스크 관리를 위한 NIST AI RMF, EU GPAI 규제, ISO/IEC 42001(AIMS)과 2020 AI 윤리기준(3원칙·10요건)·2026 AI 윤리원칙(3가치·7원칙), 거버넌스 규제모형, AI 신뢰성 7대 속성을 포괄하는 체계이다.
- **2. 구성도 (네모 3개)**: `[AI 생애주기·위험]  →  [NIST RMF·ISO 42001·윤리원칙]  →  [신뢰·책임·규제준수]`
- **3. 키워드 (3개)**: `적대적 공격/데이터 포이즈닝` · `G·M·M·M` · `7대 신뢰가능 AI 특성`
- **두음 힌트**: 보·프·사 (AI 리스크 3대 범주: 보안 리스크(적대적공격/포이즈닝), 프라이버시 리스크(모델역전/추론공격), 사회적 리스크(편향/딥페이크))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-risk-governance-standards" >}})

</details>

<details>
<summary><strong>03. [A] AI 학습 하드웨어 (GPU·TPU) 및 멀티 GPU 분산학습</strong></summary>

- **1. 정의 (1줄)**: 병렬 부동소수점 연산에 특화된 범용 프로세서 GPU와 텐서 연산 전용 ASIC인 TPU의 특성을 비교하고, 단일 GPU 한계를 넘는 대형 모델을 여러 GPU에 분산 학습시키는 멀티 GPU 기술이다.
- **2. 구성도 (네모 3개)**: `[AI 학습 워크로드]  →  [GPU·TPU·멀티GPU 병렬화]  →  [처리량·확장성·전력효율]`
- **3. 키워드 (3개)**: `CUDA Core vs Systolic Array` · `FLOPS/Watt` · `데이터/모델/파이프라인/텐서 병렬화`
- **두음 힌트**: CUDA·시스톨릭 (GPU vs TPU 연산 단위 대비: GPU=CUDA Core(범용), TPU=시스톨릭 Array(텐서 전용 파이프라인))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-hardware-gpu-tpu-multigpu" >}})

</details>

<details>
<summary><strong>04. [A] LLM 경량화(sLLM·양자화), 추론 성능 지표(TTFT·TPOT) 및 Paged Attention</strong></summary>

- **1. 정의 (1줄)**: 양자화·프루닝·증류는 모델 크기·연산량을 줄이고, LoRA/QLoRA는 미세조정 비용을 낮춘다.
- **2. 구성도 (네모 3개)**: `[대형 LLM·KV Cache]  →  [양자화·증류·Paged Attention]  →  [TTFT·TPOT·비용 개선]`
- **3. 키워드 (3개)**: `가중치 양자화` · `TurboQuant(KV 캐시)` · `LoRA/QLoRA(PEFT)`
- **두음 힌트**: 양·프·증 / 로 (모델 압축: 양자화·프루닝·지식증류 / 효율적 미세조정: 로라 LoRA·QLoRA)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/llm-lightweight-inference-performance" >}})

</details>

<details>
<summary><strong>05. [A] LLM 정렬 학습(RLHF·RAFT), 프롬프트 엔지니어링 및 하네스 엔지니어링</strong></summary>

- **1. 정의 (1줄)**: 인간 선호에 맞춰 LLM을 정렬하는 RLHF, 동명이의어인 RAFT(보상 순위 기반 정렬 vs RAG 문맥 통합 파인튜닝), 입력 설계로 출력을 유도하는 프롬프트 엔지니어링, 에이전트 실행환경을 설계하는 하네스 엔지니어링이다.
- **2. 구성도 (네모 3개)**: `[기초 LLM]  →  [SFT·RLHF·RAFT·Prompt]  →  [정렬된 모델·Agent Harness]`
- **3. 키워드 (3개)**: `S·R·P(RLHF)` · `RAFT(2가지 정의)` · `CoT/ToT`
- **두음 힌트**: S·R·P (RLHF 3단계 파이프라인: SFT 지도 학습 초기 파인튜닝 ➔ RM 보상 모델 학습 ➔ PPO 강화학습 정책 최적화)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/llm-alignment-prompt-engineering" >}})

</details>

<details>
<summary><strong>06. [A] Transformer, Self-Attention, MoE</strong></summary>

- **1. 정의 (1줄)**: 모든 토큰 쌍의 관계를 병렬 계산하는 Self-Attention 기반 Transformer, 입력별 일부 전문가만 활성화해 효율을 높이는 MoE, 두 어텐션 맵의 차(差)로 공통 노이즈를 상쇄하는 차등 트랜스포머이다.
- **2. 구성도 (네모 3개)**: `[Token·QKV]  →  [Self-Attention·MoE Router]  →  [문맥표현·효율적 추론]`
- **3. 키워드 (3개)**: `Q·K·V` · `Attention(QKᵀ/√dk)` · `Multi-Head Attention`
- **두음 힌트**: Q·K·V (Self-Attention 3대 학습 가중치 행렬: Query 찾고자 하는 정보, Key 정보의 인덱스, Value 실제 전달 내용)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/transformer-self-attention-moe" >}})

</details>

<details>
<summary><strong>07. [A] 멀티모달 LLM, VAE 생성모델 및 학습데이터 품질검증</strong></summary>

- **1. 정의 (1줄)**: 텍스트·이미지·음성·영상을 통합 처리하는 멀티모달 LLM, 잠재공간 확률분포 샘플링으로 데이터를 생성하는 VAE, 그리고 생성형 AI 학습데이터를 검증하는 TTA 멀티모달 데이터 품질표준이다.
- **2. 구성도 (네모 3개)**: `[텍스트·이미지·음성]  →  [멀티모달 정렬·VAE 생성]  →  [출력·데이터 품질검증]`
- **3. 키워드 (3개)**: `Cross-Attention` · `프로젝션 레이어` · `CLIP`
- **두음 힌트**: 인·크·프·디 (멀티모달 LLM 4대 구성요소: 인코더(모달리티별 임베딩), 크로스어텐션, 프로젝션 레이어(공통 공간 정렬), 디코더(텍스트 생성))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/multimodal-llm-generative-model-quality" >}})

</details>

<details>
<summary><strong>08. [A] 에이전틱 AI, MCP 및 다중 에이전트 시스템(MAS)</strong></summary>

- **1. 정의 (1줄)**: 스스로 계획을 세우고 도구를 활용해 자율적으로 목표를 달성하는 에이전틱 AI, AI와 외부 도구를 연결하는 표준 프로토콜 MCP, 그리고 복수 에이전트가 협업하는 다중 에이전트 시스템(MAS)이다.
- **2. 구성도 (네모 3개)**: `[목표·Context]  →  [Agent 계획·MCP Tool·MAS 협업]  →  [실행·관찰·재계획]`
- **3. 키워드 (3개)**: `자·도·장·계·적` · `ReAct/CoT` · `JSON-RPC 2.0`
- **두음 힌트**: 자·도·장·계·적 (에이전틱 AI 5대 핵심 특성: 자율성, 도구사용, 장기기억, 계획수립(ReAct/CoT), 적응성)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/agentic-ai-mcp-multiagent" >}})

</details>

<details>
<summary><strong>09. [A] 인공지능 영향평가(AI Impact Assessment) 총론과 수행 단계</strong></summary>

- **1. 정의 (1줄)**: AI 시스템의 개발·도입 전과 운영 중 발생할 수 있는 인권·안전·편향·사회적 부작용 위험을 사전 식별하고 완화 방안을 수립하는 제도로, 개인정보 영향평가(PIA)의 사전 예방 구조를 확장한 개념이다.
- **2. 구성도 (네모 3개)**: `[개인정보 영향평가]  ↔  [AI 영향평가]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `고위험 AI(의료·채용·신용평가·공공행정)` · `PIA 확장` · `자동화된 의사결정`
- **두음 힌트**: 예·신·순·책 (AI 영향평가 4대 목적: 위험 사전예방, 신뢰성 확보, 규제순응, 책임성 강화)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-impact-assessment" >}})

</details>

<details>
<summary><strong>10. [A] 인공지능기본법 및 생성형 AI 이용자 보호 가이드라인</strong></summary>

- **1. 정의 (1줄)**: 최초 시행(2026.1.22) 후 개정 통합본(2026.7.21 시행)으로 운영되는 국내 AI 기본 법제 인공지능기본법과, 생성형 AI 서비스 이용자 피해를 예방하기 위한 이용자 보호 가이드라인이다.
- **2. 구성도 (네모 3개)**: `[AI 사업자·고영향 AI]  →  [투명성·안전성·이용자 보호의무]  →  [신뢰·권리구제]`
- **3. 키워드 (3개)**: `국가 AI 정책` · `고영향 인공지능` · `위험관리`
- **두음 힌트**: 위·고·감·문·영 (고영향 AI 사업자 5대 조치: 위험관리방안, 이용자 고지·설명, 사람의 관리·감독, 안전·신뢰 문서화, 영향평가 노력)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-basic-law-user-protection" >}})

</details>

<details>
<summary><strong>11. [A] 자율주행(ADAS/ADS), AI 안전표준(ISO/PAS 8800) 및 자율운항선박</strong></summary>

- **1. 정의 (1줄)**: 운전자 주체의 ADAS와 시스템 주체의 ADS(SAE J3016 레벨 구분), 자율주행 AI 특유 위험을 다루는 안전표준 ISO/PAS 8800, 그리고 IMO가 정의한 해상 자율운항선박(MASS) 자율화 등급 체계이다.
- **2. 구성도 (네모 3개)**: `[센서·운항환경]  →  [인지·판단·제어 + 안전표준]  →  [차량·선박 자율운항]`
- **3. 키워드 (3개)**: `SAE J3016 Level0~5` · `AEB/LKAS/ACC` · `ASIL`
- **두음 힌트**: 인·판·제 (ADS 3단계 핵심 처리 구성: 인지 Perception(카메라/LiDAR/RADAR) ➔ 판단 Planning(경로계획) ➔ 제어 Control(조향/가감…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/autonomous-driving-navigation-safety" >}})

</details>

<details>
<summary><strong>12. [A] 정서 인공지능 (Affective AI)</strong></summary>

- **1. 정의 (1줄)**: MIT 미디어랩의 Affective Computing 연구에서 출발해, 표정·음성·텍스트·생체신호를 분석함으로써 인간의 감정을 인식하고 상황에 맞게 반응하는 인공지능 기술이다.
- **2. 구성도 (네모 3개)**: `[표정·음성·텍스트·생체신호]  →  [정서 인식·추론·생성]  →  [공감형 서비스·윤리통제]`
- **3. 키워드 (3개)**: `감정인식` · `Valence-Arousal` · `Ekman 6대 감정`
- **두음 힌트**: 수·추·인·반 (정서 AI 4대 처리단계: 표정·음성·텍스트·생체신호 수집 ➔ 얼굴랜드마크·피치 등 추출 ➔ CNN/RNN 감정 인식·분류 ➔ 시스템 반응·적응)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/affective-ai" >}})

</details>

## B급 — 주 2~3회 확장 (16개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>13. [B] AIaaS 및 공공부문 SaaS 이용 가이드라인</strong></summary>

- **1. 정의 (1줄)**: AI 인프라와 모델을 클라우드 서비스 형태로 제공하는 AIaaS와, 공공기관이 SaaS를 안전하게 도입할 수 있도록 위험관리 및 SLA 기준을 규정한 공공부문 SaaS 이용 가이드라인이다.
- **2. 구성도 (네모 3개)**: `[기관 데이터·AI 수요]  →  [AIaaS·SaaS·보안등급 선택]  →  [신속 도입·책임 통제]`
- **3. 키워드 (3개)**: `API·ML·에(AIaaS 3계층)` · `MLaaS` · `Foundation Model API`
- **두음 힌트**: API·ML·에 (AIaaS 3대 계층: AI API 호출, MLaaS(학습·배포 플랫폼), 에이전트 서비스 호스팅)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/aiaas-public-saas-guideline" >}})

</details>

<details>
<summary><strong>14. [B] IT 관련 법규 및 공공 정책</strong></summary>

- **1. 정의 (1줄)**: 데이터 활용과 사생활 보호의 조화를 도모하는 개인정보보호법(가명정보)과, 중소 SW 기업의 동반성장 및 대기업 참여 제한을 규정하는 소프트웨어진흥법 등 국가 IT 법·제도 프레임워크이다.
- **2. 구성도 (네모 3개)**: `[데이터·SW 사업활동]  →  [개인정보보호법·SW진흥법 통제]  →  [활용·권리·공정경쟁]`
- **3. 키워드 (3개)**: `익·가·개` · `통·과·공` · `안전조치의무 (추가정보 분리)`
- **두음 힌트**: 익·가·개 (개인정보 식별 통제 분류 3단계: 복원 불가 익명정보 ➔ 추가 정보 결합 시 복원 가능 가명정보 ➔ 고유한 개인정보)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/it-regulations-policies" >}})

</details>

<details>
<summary><strong>15. [B] OPC UA 산업용 통신 표준</strong></summary>

- **1. 정의 (1줄)**: Microsoft DCOM 기반 기존 OPC의 Windows 의존성과 보안 취약점을 극복하기 위해, TCP/IP 기반으로 플랫폼·벤더 중립성을 확보한 차세대 산업자동화 통신 프로토콜(IEC 62541)이다.
- **2. 구성도 (네모 3개)**: `[센서·PLC·SCADA·MES]  →  [OPC UA 정보모델·보안통신]  →  [벤더중립 수직·수평통합]`
- **3. 키워드 (3개)**: `IEC 62541` · `X.509 인증서/TLS` · `통합 정보모델`
- **두음 힌트**: 디·티 (OPC 진화 2단계: 기존 OPC=디COM 기반(Windows전용) → OPC UA=티CP/IP 기반(크로스플랫폼))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/opc-ua-industrial-protocol" >}})

</details>

<details>
<summary><strong>16. [B] PLM 특성 및 LLM 훈련 과정</strong></summary>

- **1. 정의 (1줄)**: 대규모 비라벨 텍스트의 자기지도학습으로 언어 패턴을 사전 습득한 PLM(BERT·GPT·T5)에, 사전학습·지도미세조정(SFT)·인간피드백 강화학습(RLHF) 3단계를 거쳐 범용 대화·추론 LLM을 완성하는 훈련 과정이다.
- **2. 구성도 (네모 3개)**: `[대규모 비라벨 텍스트]  →  [Pretrain·SFT·RLHF]  →  [정렬된 범용 LLM]`
- **3. 키워드 (3개)**: `자기지도학습` · `MLM/CLM` · `Pre-training/SFT/RLHF`
- **두음 힌트**: M·C (PLM 학습 목표 2대 방식: MLM(BERT, 양방향 마스킹), CLM(GPT, 단방향 자기회귀))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/plm-to-llm-training" >}})

</details>

<details>
<summary><strong>17. [B] VPP향 AI 최적화 기술 (강화학습·GNN·시계열 딥러닝)</strong></summary>

- **1. 정의 (1줄)**: 보상 최대화 정책을 학습하는 강화학습, 비유클리드 그래프 구조를 학습하는 GNN, 시간 패턴으로 미래를 예측하는 시계열 딥러닝을 결합해 가상발전소(VPP)의 전력 수급을 최적화하는 AI 융합 기술이다.
- **2. 구성도 (네모 3개)**: `[전력·기상·계통 데이터]  →  [시계열 예측·GNN·RL]  →  [VPP 수급·비용 최적화]`
- **3. 키워드 (3개)**: `Q-Learning/DQN/PPO` · `메시지패싱(GCN/GAT/GraphSAGE)` · `LSTM/TFT/Informer`
- **두음 힌트**: 에·환·상·행·보·정 (강화학습 6대 구성요소: 에이전트, 환경, 상태, 행동, 보상, 정책)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/vpp-ai-optimization-rl-gnn-timeseries" >}})

</details>

<details>
<summary><strong>18. [B] 디지털 치료기기 (DTx, Digital Therapeutics)</strong></summary>

- **1. 정의 (1줄)**: 질병의 예방·관리·치료를 위해 모바일 앱·VR 등 소프트웨어로 근거 기반 치료적 개입을 제공하는 의료기기이다.
- **2. 구성도 (네모 3개)**: `[질환·임상근거]  →  [DTx SW 개발·임상·허가]  →  [예방·관리·치료]`
- **3. 키워드 (3개)**: `SaMD` · `임상적 유효성` · `RCT`
- **두음 힌트**: 예·관·치 (DTx 3대 분류: 예방형(금연·절주앱), 관리형(만성질환 자가관리), 치료형(CBT-i·ADHD 치료게임))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/digital-therapeutics" >}})

</details>

<details>
<summary><strong>19. [B] 머신 언러닝(Machine Unlearning): 필요성, 기법, 발전 방안</strong></summary>

- **1. 정의 (1줄)**: 학습이 완료된 모델에서 특정 데이터나 그 영향을 완전 재학습(Full Retraining)보다 낮은 비용으로 제거해, 처음부터 해당 데이터를 학습하지 않은 것과 동등한 상태로 재구성하는 기술이다.
- **2. 구성도 (네모 3개)**: `[삭제요청 데이터 Df]  →  [Exact·Approximate Unlearning]  →  [영향 제거 모델 M′]`
- **3. 키워드 (3개)**: `GDPR 잊힐 권리` · `개인정보 삭제권` · `SISA`
- **두음 힌트**: 법·보·저·비 (머신 언러닝 4대 필요성: 법적요구(잊힐권리·삭제권), 보안요구(포이즈닝·백도어 제거), 저작권요구(무단수집 데이터 영향 제거)…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/machine-unlearning" >}})

</details>

<details>
<summary><strong>20. [B] 메타버스 및 IoT 디지털 트윈</strong></summary>

- **1. 정의 (1줄)**: 실시간 데이터로 물리 자산을 가상 공간에 대칭 재현하는 디지털 트윈(CPS)과, 데이터 발생지(Edge) 인근에서 분산 연산을 수행해 극저지연을 보장하는 엣지 컴퓨팅 기술이다.
- **2. 구성도 (네모 3개)**: `[물리 센서·IoT]  →  [Edge 처리·Digital Twin 시뮬레이션]  →  [예측·최적제어]`
- **3. 키워드 (3개)**: `물·가·연` · `CPS 루프(Actuator 제어)` · `BIM/GIS·What-if 시뮬레이션`
- **두음 힌트**: 물·가·연 (디지털 트윈 구현 3대 핵심 모델 요소: 현실의 물리 실체, 가상의 가상 모델, 실시간 동기화 연결성)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/digitaltwin-edge" >}})

</details>

<details>
<summary><strong>21. [B] 몬테카를로 트리탐색(MCTS) 및 AI의 근본적 한계(차원의 저주·모라벡의 역설·ANI/AGI)</strong></summary>

- **1. 정의 (1줄)**: 무작위 시뮬레이션으로 게임 트리를 탐색하는 MCTS, 고차원 데이터에서 성능이 떨어지는 차원의 저주, 감각·운동이 AI에게 어려운 모라벡의 역설, 특화 AI(ANI)에서 범용 AI(AGI)로 이어지는 발전 단계론이다.
- **2. 구성도 (네모 3개)**: `[AI 탐색·고차원 문제]  →  [MCTS·차원의 저주·모라벡 역설]  →  [ANI 한계·AGI 과제]`
- **3. 키워드 (3개)**: `UCT 수식(탐색-활용균형)` · `정책/가치 네트워크(AlphaGo)` · `공간 희소성(Sparsity)`
- **두음 힌트**: 선·확·시·역 (MCTS 4단계 반복 구조: 선택(Selection, UCT최대) → 확장(Expansion) → 시뮬레이션(Rollout) → 역전파(Backpropa…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/mcts-ai-fundamental-limits" >}})

</details>

<details>
<summary><strong>22. [B] 블록체인 분산 합의 알고리즘</strong></summary>

- **1. 정의 (1줄)**: 중앙 신뢰기관 없이 분산 노드 간 거래 무결성에 합의하는 분산 합의 알고리즘(작·지·대·비)과, 확장성·보안성·탈중앙화를 동시에 충족하기 어려운 한계를 해결하는 트릴레마 극복 기술이다.
- **2. 구성도 (네모 3개)**: `[분산 노드·거래]  →  [PoW·PoS·BFT 합의]  →  [일관 원장·트릴레마]`
- **3. 키워드 (3개)**: `PoW / PoS / DPoS` · `PBFT ($3f+1$)` · `블록체인 트릴레마`
- **두음 힌트**: 작·지·대·비 (4대 핵심 분산 합의 알고리즘: 작업증명 PoW, 지분증명 PoS, 대표위임지분증명 DPoS, 비잔틴장애허용 비PBFT)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/blockchain-consensus" >}})

</details>

<details>
<summary><strong>23. [B] 앰비언트 컴퓨팅 (Ambient Computing)</strong></summary>

- **1. 정의 (1줄)**: 사용자가 기기를 직접 조작하거나 명령하지 않아도 주변 환경에 스며든 센서·AI·네트워크가 상황과 맥락을 스스로 인지·추론해, 필요한 서비스를 보이지 않게(Invisible) 자동 제공하는 차세대 컴퓨팅 패러다임이다.
- **2. 구성도 (네모 3개)**: `[환경 센서·IoT]  →  [자율 판단·오케스트레이션]  →  [무의식적 서비스 자동 실행]`
- **3. 키워드 (3개)**: `앰비언트 컴퓨팅` · `상황인지(Context-Aware)` · `Invisible UI`
- **두음 힌트**: 무·상·자·초 (앰비언트 4대 특징: 사용자 무의식, 상황인지 Context-Aware, 자율동작, 초연결)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/ambient-computing" >}})

</details>

<details>
<summary><strong>24. [B] 인공지능 및 거대언어모델, RAG</strong></summary>

- **1. 정의 (1줄)**: Transformer 기반으로 대규모 언어를 이해·생성하는 LLM과, 환각(할루시네이션)을 줄이기 위해 외부 벡터 DB의 지식을 프롬프트에 동적 병합해 답변을 생성하는 RAG 기술이다.
- **2. 구성도 (네모 3개)**: `[질의·문서 Corpus]  →  [Embedding·Vector 검색·LLM]  →  [근거 기반 답변]`
- **3. 키워드 (3개)**: `Transformer` · `할루시네이션` · `임베딩`
- **두음 힌트**: 인·검·증·생 (RAG 구축 4단계 라이프사이클: 문서 가공 및 인덱싱 Indexing ➔ 쿼리 벡터 유사도 검색 Retrieval ➔ 프롬프트 컨텍스트 증강 Augme…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/llm-rag-technology" >}})

</details>

<details>
<summary><strong>25. [B] 지능형 엣지 컴퓨팅 및 클라우드 AI vs 온디바이스 AI</strong></summary>

- **1. 정의 (1줄)**: 엣지 노드에서 직접 AI 추론과 의사결정을 수행하는 지능형 엣지 컴퓨팅과, 원격 데이터센터 기반 클라우드 AI 대비 단말 내 NPU에서 직접 추론하는 온디바이스 AI의 구조 비교이다.
- **2. 구성도 (네모 3개)**: `[클라우드 AI]  ↔  [온디바이스 AI]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `MEC(Mobile Edge Computing)` · `연합학습(Federated Learning)` · `NPU/AP`
- **두음 힌트**: 디·엣·M·클 (지능형 엣지 컴퓨팅 4계층 구조: 디바이스(센서/경량추론) → 엣지서버/게이트웨이 → MEC(기지국 근처) → 클라우드(학습/집계))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/intelligent-edge-ondevice-ai" >}})

</details>

<details>
<summary><strong>26. [B] 초거대 AI 및 공공부문 LLM 도입 아키텍처·가이드라인</strong></summary>

- **1. 정의 (1줄)**: 수천억~수조 개 파라미터를 갖춘 범용 파운데이션 모델인 초거대 AI와, 공공기관이 이를 안전하게 도입할 때 준수해야 할 원칙과 아키텍처를 규정한 공공부문 도입·활용 가이드라인이다.
- **2. 구성도 (네모 3개)**: `[공공 데이터·업무 수요]  →  [LLM·RAG·보안 아키텍처]  →  [PoC·도입·모니터링]`
- **3. 키워드 (3개)**: `파운데이션 모델` · `창발성(Emergence)` · `책·투·공·안·데·사`
- **두음 힌트**: 책·투·공·안·데·사 (공공부문 초거대 AI 도입 6대 원칙: 책임성, 투명성, 공정성, 안전성, 데이터 주권, 사람 중심)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/large-scale-ai-public-sector" >}})

</details>

<details>
<summary><strong>27. [B] 클라우드 서비스 유형(IaaS/PaaS/SaaS/FaaS) 및 멀티클라우드 전략</strong></summary>

- **1. 정의 (1줄)**: 추상화 수준에 따라 IaaS·PaaS·SaaS·FaaS로 분류되는 클라우드 서비스 유형과, 벤더 종속을 방지하고 최적 서비스를 활용하기 위해 복수 퍼블릭 클라우드를 조합하는 멀티클라우드 전략이다.
- **2. 구성도 (네모 3개)**: `[업무·책임 요구]  →  [IaaS·PaaS·SaaS·FaaS / MultiCloud]  →  [민첩성·가용성·Lock-in 통제]`
- **3. 키워드 (3개)**: `공유 책임 모델` · `IaaS~FaaS 추상화 스펙트럼` · `Vendor Lock-in`
- **두음 힌트**: I·P·S·F (클라우드 서비스 4대 유형, 추상화 증가 순: IaaS(인프라) → PaaS(플랫폼) → SaaS(소프트웨어) → FaaS(함수/서버리스))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/cloud-service-model-multicloud" >}})

</details>

<details>
<summary><strong>28. [B] 피지컬 AI(Physical AI) 기술요소·동향과 VLA(Vision-Language-Action) 모델</strong></summary>

- **1. 정의 (1줄)**: 물리 세계를 인지·이해하고 행동을 계획·수행해 현실 공간에서 자율 작동하는 체화(Embodied) AI인 피지컬 AI와, 시각·언어 입력을 로봇의 물리 행동으로 직접 변환하는 통합 파운데이션 모델 VLA이다.
- **2. 구성도 (네모 3개)**: `[Vision·Language·센서]  →  [VLA·World Model 판단]  →  [로봇 Action·환경 피드백]`
- **3. 키워드 (3개)**: `인지-판단-행동 폐루프` · `Sim-to-Real` · `World Model`
- **두음 힌트**: 인·판·행 (피지컬 AI 인지-판단-행동 3대 축: 인지 Perception ➔ 판단 Reasoning/Planning ➔ 행동 Action, 실시간 폐루프)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/physical-ai-vla" >}})

</details>

## C급 — 시험 직전 확인 (16개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>29. [C] LSTM과 GRU</strong></summary>

- **1. 정의 (1줄)**: RNN의 기울기 소실(Vanishing Gradient) 문제를 셀 상태(Cell State)와 게이트 구조로 해결해 장기 의존성을 보존하는 LSTM과, 게이트를 2개로 단순화해 연산 효율을 높인 GRU이다.
- **2. 구성도 (네모 3개)**: `[LSTM]  ↔  [GRU]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `Forget/Input/Output Gate` · `Cell State` · `Reset/Update Gate`
- **두음 힌트**: F·I·O (LSTM 3-Gate 구조: Forget Gate 망각, Input Gate 입력, Output Gate 출력)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/lstm-gru" >}})

</details>

<details>
<summary><strong>30. [C] RPA (로봇 프로세스 자동화)와 하이퍼오토메이션</strong></summary>

- **1. 정의 (1줄)**: 규칙 기반의 단순·반복 PC 업무를 소프트웨어 봇의 UI 조작·API 호출로 자동화하는 RPA와, 여기에 AI·프로세스 마이닝·iPaaS를 결합해 비정형·종단간(E2E) 업무까지 자율 자동화하는 하이퍼오토메이션이다.
- **2. 구성도 (네모 3개)**: `[전통 RPA]  ↔  [하이퍼오토메이션]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `RPA` · `하이퍼오토메이션(Hyperautomation)` · `Attended/Unattended Bot`
- **두음 힌트**: 규·반·비·빠 (RPA 적합 업무: 규칙 기반, 대량 반복, 비침습 UI연동, 빠른 ROI)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/rpa-hyperautomation" >}})

</details>

<details>
<summary><strong>31. [C] 공공 마이데이터 활용 방안</strong></summary>

- **1. 정의 (1줄)**: 개인정보보호법과 전자정부법의 데이터 이동권을 근거로, 행정·공공기관이 보유한 개인정보를 정보주체의 요구에 따라 본인이나 제3자에게 전송하는 공공 마이데이터 제도이다.
- **2. 구성도 (네모 3개)**: `[정보주체 전송요구]  →  [공공데이터·표준 API·인증]  →  [본인·제3자 서비스]`
- **3. 키워드 (3개)**: `데이터 이동권` · `정부24 마이데이터` · `OAuth 2.0 표준API`
- **두음 힌트**: 금·복·의·교·부 (공공 마이데이터 5대 활용분야: 금융(대출자동화), 복지(자격자동확인), 의료(중복검사방지), 교육(취업연계), 부동산)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/public-mydata-utilization" >}})

</details>

<details>
<summary><strong>32. [C] 공공 클라우드 조달제도 (안전성 검토 및 디지털서비스 전문계약제도)</strong></summary>

- **1. 정의 (1줄)**: 공공기관의 클라우드 도입 시 보안 기준을 규정하는 클라우드 서비스 안전성 검토(CSAP 3등급)와, 클라우드·SaaS 등 디지털서비스를 이용약관 기반 구독형으로 신속 조달하는 디지털서비스 전문계약제도이다.
- **2. 구성도 (네모 3개)**: `[공공 클라우드 수요]  →  [CSAP·안전성검토·전문계약]  →  [신속조달·사후점검]`
- **3. 키워드 (3개)**: `CSAP 상/중/하 등급` · `KISA vs 국정원 검토` · `BCP/DRP`
- **두음 힌트**: 상·중·하 (CSAP 인증 3등급: 상(물리적분리+최고암호, 국가안보급), 중(물리적분리, 일반행정), 하(논리적분리 허용, 멀티테넌트))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/public-cloud-procurement-safety-review" >}})

</details>

<details>
<summary><strong>33. [C] 국가AI컴퓨팅센터: 개념·추진배경, 기술적 구성요소, 관리적 고려사항</strong></summary>

- **1. 정의 (1줄)**: 국가 AI 연구개발과 산업 활용을 위해 정부와 민간이 공동 투자해 대규모 GPU·AI 반도체 클러스터와 데이터센터를 구축·운영하는 국책 인프라로, 자국 AI 주권(Sovereign AI) 확보를 위한 전략 자산이다.
- **2. 구성도 (네모 3개)**: `[정부 정책·민간 투자]  →  [GPU·AI반도체·DC 공동 인프라]  →  [산업지원·Sovereign AI]`
- **3. 키워드 (3개)**: `Sovereign AI` · `GPU 클러스터(H100/B200급)` · `InfiniBand/NVLink`
- **두음 힌트**: G·주·민·산 (국가AI컴퓨팅센터 4대 추진배경: GPU 자원부족, AI 주권 확보, 민간투자 유치, 산업 파급효과)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/national-ai-computing-center" >}})

</details>

<details>
<summary><strong>34. [C] 다크 팩토리 (Dark Factory)</strong></summary>

- **1. 정의 (1줄)**: 조명이 필요 없을 만큼 사람 개입 없이 운영되는 완전 무인 자동화 공장으로, 로봇·AI·IoT가 가공·조립·검사·물류 전 과정을 자율 수행하는 스마트팩토리의 최종 진화 단계이다.
- **2. 구성도 (네모 3개)**: `[스마트팩토리 진화 단계]  →  [완전 무인화]  →  [24/7 무중단 가동]`
- **3. 키워드 (3개)**: `완전무인화` · `예지보전(PdM)` · `머신비전`
- **두음 힌트**: 완·24·자·자 (다크 팩토리 4대 특성: 완전무인화, 24/7 무중단가동, 자율 의사결정, 자가치유(예지보전))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/dark-factory" >}})

</details>

<details>
<summary><strong>35. [C] 스마트시티 데이터 거버넌스 및 지속가능성</strong></summary>

- **1. 정의 (1줄)**: 도시 데이터를 핵심 공공자산으로 체계 관리하는 스마트시티 데이터 거버넌스와, ICT를 도시 인프라에 통합해 환경·사회·거버넌스(ESG) 측면의 지속가능성을 달성하는 스마트시티이다.
- **2. 구성도 (네모 3개)**: `[도시·공공 데이터]  →  [거버넌스·공유·스마트 인프라]  →  [환경·사회·운영 지속가능성]`
- **3. 키워드 (3개)**: `FAIR 원칙` · `CDO(데이터책임관)` · `데이터 신탁`
- **두음 힌트**: F·A·I·R (스마트시티 데이터 거버넌스 원칙: Findable 발견가능, Accessible 접근가능, Interoperable 상호운용, Reusable 재사용가능)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/smart-city-data-sustainability" >}})

</details>

<details>
<summary><strong>36. [C] 신경망 학습 3요소 (비용함수·경사하강법·활성화함수)</strong></summary>

- **1. 정의 (1줄)**: 예측과 실제의 오차를 정량화하는 비용함수, 기울기 반대 방향으로 파라미터를 갱신해 손실을 줄이는 경사하강법(옵티마이저), 가중합에 비선형 변환을 적용하는 활성화함수로 구성된 신경망 학습의 3대 핵심 메커니즘이다.
- **2. 구성도 (네모 3개)**: `[입력·예측·정답]  →  [손실함수·역전파·경사하강]  →  [가중치 갱신·성능 향상]`
- **3. 키워드 (3개)**: `MSE/Cross-Entropy` · `Adam(Momentum+RMSProp)` · `오버슈팅/지역최소점`
- **두음 힌트**: 비·경·활 (신경망 학습 3요소: 오차 정량화 비용함수 → 파라미터 갱신 경사하강법(옵티마이저) → 비선형 표현력 활성화함수)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/neural-network-training-fundamentals" >}})

</details>

<details>
<summary><strong>37. [C] 양자 머신러닝(QML) 및 뉴로모픽 컴퓨팅</strong></summary>

- **1. 정의 (1줄)**: 양자 중첩·얽힘·간섭을 머신러닝에 적용해 특정 문제의 지수적 속도 향상을 노리는 양자 머신러닝(QML)과, 인간 뇌의 뉴런·시냅스를 하드웨어로 모방해 초저전력 이벤트 기반 처리를 구현하는 뉴로모픽 컴퓨팅(SNN)이다.
- **2. 구성도 (네모 3개)**: `[복잡 ML·저전력 요구]  →  [QML 양자회로 / SNN 스파이크]  →  [가속·에너지효율]`
- **3. 키워드 (3개)**: `큐비트` · `NISQ` · `VQC/QSVM/HHL/QAOA/QNN/QGAN`
- **두음 힌트**: 중·얽·간 (양자컴퓨팅 3대 특성: 중첩 Superposition, 얽힘 Entanglement, 간섭 Interference)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/quantum-ml-neuromorphic-computing" >}})

</details>

<details>
<summary><strong>38. [C] 워드 임베딩 (TF-IDF, Word2Vec)</strong></summary>

- **1. 정의 (1줄)**: 단어를 실수 벡터로 매핑해 의미·문맥 유사도를 수치화하는 워드 임베딩 기법군이다.
- **2. 구성도 (네모 3개)**: `[말뭉치·단어]  →  [TF-IDF / Word2Vec 학습]  →  [희소·밀집 벡터표현]`
- **3. 키워드 (3개)**: `희소 표현 vs 분산 표현` · `TF-IDF(t,d)=TF×IDF` · `CBOW/Skip-gram`
- **두음 힌트**: T·I (TF-IDF 2대 구성요소: Term Frequency 문서 내 등장빈도, Inverse Document Frequency 문서군 내 희소성)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/word-embedding-tfidf-word2vec" >}})

</details>

<details>
<summary><strong>39. [C] 웹 3.0 (Web 3.0) 개념과 핵심 기술</strong></summary>

- **1. 정의 (1줄)**: 빅테크가 데이터와 수익을 독점하는 Web 2.0의 중앙집중 한계를 극복하기 위해, 블록체인·스마트컨트랙트·토큰 이코노미를 기반으로 사용자가 데이터 소유권과 거버넌스를 직접 갖는 탈중앙화 차세대 웹 패러다임이다.
- **2. 구성도 (네모 3개)**: `[Web 2.0]  ↔  [Web 3.0]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `Web 3.0` · `탈중앙화` · `데이터 소유권`
- **두음 힌트**: 읽·쓰·소 (웹 진화 3단계: Web1.0 읽기 ➔ Web2.0 읽기+쓰기(플랫폼) ➔ Web3.0 읽기+쓰기+소유)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/web3-decentralized-web" >}})

</details>

<details>
<summary><strong>40. [C] 인공지능 데이터센터 산업 진흥에 관한 특별법</strong></summary>

- **1. 정의 (1줄)**: 대규모 AI 연산 인프라 확보를 위해 AI 데이터센터(AIDC)의 신속한 구축과 전력·입지 지원, 산업 생태계 기반 조성을 규정하는 특별법으로 2026년 6월 제정되어 2027년 3월 10일 시행 예정이다.
- **2. 구성도 (네모 3개)**: `[시행 예정 특별법]  →  [관계기관 협의·복합 인허가]  →  [구축 절차 지원]`
- **3. 키워드 (3개)**: `추진체계` · `복합 인허가 일괄처리` · `전력계통영향평가 특례`
- **두음 힌트**: 추·인·전·지 (특별법 핵심: 추진체계, 복합 인허가 일괄처리, 전력계통 특례, 지원체계)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-datacenter-special-act" >}})

</details>

<details>
<summary><strong>41. [C] 조달청 제안서평가 세부기준 개정 및 대형SW사업 전문평가제도</strong></summary>

- **1. 정의 (1줄)**: 대규모 공공 SW 사업의 기술 변별력과 평가 공정성을 높이기 위해 2024년 9월 개정된 조달청 제안서 평가 기준과, 도메인 전문가가 기술력을 심층 검증하는 대형SW사업 전문평가제도이다.
- **2. 구성도 (네모 3개)**: `[대형 SW 발주]  →  [전문평가위원단 심층 검증]  →  [기술 중심 낙찰]`
- **3. 키워드 (3개)**: `협상에 의한 계약` · `대형SW 전문평가제도` · `차등점수제`
- **두음 힌트**: 전·차·공·부 (2024.9 개정 4대 축: 전문평가 도입, 차등점수 확대, 공정·투명성 강화, 수요기관 부담 완화)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/large-sw-proposal-evaluation" >}})

</details>

<details>
<summary><strong>42. [C] 지식재산권 종류 및 소프트웨어 영향평가</strong></summary>

- **1. 정의 (1줄)**: 지적 창작물에 부여되는 법적 권리 체계인 지식재산권(산업재산권·저작권·신지식재산권)과, 대기업·공공기관의 SW 시장 참여가 중소기업에 미치는 영향을 사전 평가하는 소프트웨어 영향평가 제도이다.
- **2. 구성도 (네모 3개)**: `[창작물·공공 SW 사업]  →  [지식재산권 / SW영향평가]  →  [권리보호·시장영향 통제]`
- **3. 키워드 (3개)**: `산업재산권/저작권/신지식재산권` · `SW 이중보호(저작권+특허)` · `GPL/MIT 라이선스`
- **두음 힌트**: 산·저·신 (지식재산권 3대 분류: 산업재산권(특허/실용신안/디자인/상표), 저작권(저작권/저작인접권), 신지식재산권(반도체배치설계/영업비밀/DB권))
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/ip-rights-sw-impact-assessment" >}})

</details>

<details>
<summary><strong>43. [C] 클라우드 네이티브 및 서버리스</strong></summary>

- **1. 정의 (1줄)**: 클라우드의 탄력성과 확장성을 극대화하는 클라우드 네이티브 아키텍처(컨·마·데·씨)와, 서버 관리 부담 없이 코드만 배포해 호출 이벤트 단위로 과금하는 서버리스 컴퓨팅이다.
- **2. 구성도 (네모 3개)**: `[Microservice·Container·Event]  →  [Cloud Native·FaaS/BaaS]  →  [자동확장·민첩배포]`
- **3. 키워드 (3개)**: `Cloud Native` · `FaaS vs BaaS` · `Cold Start`
- **두음 힌트**: 컨·마·데·씨 (클라우드 네이티브 4대 핵심 구성 필라: 컨테이너 가상화, 마이크로서비스 MSA, 데브옵스 DevOps, CI/CD 지속적 통합/배포)
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/cloudnative-serverless" >}})

</details>

<details>
<summary><strong>44. [C] 파라미터 vs 하이퍼파라미터 및 베이지안 최적화</strong></summary>

- **1. 정의 (1줄)**: 학습 중 결정되는 파라미터와 학습 전 사전 설정하는 하이퍼파라미터를 구분하고, 블랙박스 목적함수를 베이즈 정리 기반 확률 모델로 근사해 최소 시도로 전역 최적점을 찾는 베이지안 최적화 튜닝 기법이다.
- **2. 구성도 (네모 3개)**: `[Grid/Random Search]  ↔  [베이지안 최적화]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `학습률/배치크기/은닉층 수` · `Grid/Random Search` · `대리모델(Surrogate Model)`
- **두음 힌트**: G·R·B·H (하이퍼파라미터 튜닝 4대 기법: Grid Search 전수탐색, Random Search 무작위샘플링…
- **상세 학습**: [서브노트 원문 보기]({{< relref "/docs/subnotes/08_EmergingTech/hyperparameter-tuning-bayesian-optimization" >}})

</details>
