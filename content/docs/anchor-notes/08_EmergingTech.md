---
title: "신기술 앵커노트"
weight: 8
tags: ["앵커노트", "신기술", "백지훈련", "1교시"]
draft: false
---

# 신기술 — 3줄 앵커노트 (68개)

> **분포**: **A급 20개** · B급 27개 · C급 21개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 (1줄) ② 구성도 (네모 3개) ③ 키워드 (3개)**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(두음과 상세 답안은 링노트·서브노트 참고)*

## A급 — 매일 2분 착화 (최우선) (20개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] AI 거버넌스 3단계 규제모형 & EU GPAI</strong></summary>

- **1. 정의 (1줄)**: AI 규제는 업계 자율의 자율규제, 민관협력·인증 중심의 공동규제, 법적 구속력을 갖는 정부규제(경성규제) 3단계로 구분된다.
- **2. 구성도 (네모 3개)**: `[자율→공동→정부규제]  →  [EU AI Act·10²⁵ FLOPs]  →  [위험기반 GPAI 차등규율]`
- **3. 키워드 (3개)**: `자율/공동/정부 규제` · `EU AI Act` · `GPAI 시스템적 위험(10²⁵ FLOPs)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-risk-governance-standards" >}})

</details>

<details>
<summary><strong>02. [A] AI 기반 디지털 전환(AX) 및 AI 디지털교과서</strong></summary>

- **1. 정의 (1줄)**: AI를 핵심 동력으로 비즈니스 모델과 조직을 재편하는 AX와, 학생별 학습 데이터를 분석해 맞춤형 콘텐츠·피드백을 제공하는 지능형 플랫폼 AI 디지털교과서다.
- **2. 구성도 (네모 3개)**: `[업무·교육 데이터]  →  [AI 플랫폼·모델·서비스 전환]  →  [개인화·생산성·가치]`
- **3. 키워드 (3개)**: `DX vs AX` · `Data Lakehouse` · `xAPI/LRS`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-transformation-digital-textbook" >}})

</details>

<details>
<summary><strong>03. [A] AI 학습 하드웨어 (GPU vs TPU)</strong></summary>

- **1. 정의 (1줄)**: 대규모 행렬·텐서 연산에 특화된 대표 AI 가속기 비교이다.
- **2. 구성도 (네모 3개)**: `[GPU: 범용·CUDA/Tensor]  ↔  [TPU: ASIC·Systolic]  →  [비교축: 유연성·전성비]`
- **3. 키워드 (3개)**: `CUDA Core` · `Tensor Core` · `Systolic Array`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-hardware-gpu-tpu-multigpu" >}})

</details>

<details>
<summary><strong>04. [A] ISO/IEC 42001 (AI 경영시스템, AIMS)</strong></summary>

- **1. 정의 (1줄)**: 조직이 AI를 책임감 있게 개발·운영하기 위한 AI 경영시스템(AIMS) 요구사항을 규정한 세계 최초 제3자 인증 가능 국제표준이다.
- **2. 구성도 (네모 3개)**: `[AI 전생애주기 HLS]  →  [PDCA·AI영향평가 운영]  →  [AIMS 제3자 국제인증]`
- **3. 키워드 (3개)**: `AIMS` · `제3자 인증 가능` · `HLS(PDCA)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-risk-governance-standards" >}})

</details>

<details>
<summary><strong>05. [A] LLM 정렬 학습 (RLHF · RAFT 2종)</strong></summary>

- **1. 정의 (1줄)**: RLHF는 SFT → RM → PPO 3단계로 인간 선호에 정렬(KL 페널티 적용)하는 기법이다.
- **2. 구성도 (네모 3개)**: `[SFT→RM→PPO(KL제약)]  →  [DPO·RAFT(순위/RAG학습)]  →  [인간선호·도메인 정렬]`
- **3. 키워드 (3개)**: `SFT/RM/PPO` · `KL 발산 페널티` · `DPO`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/llm-alignment-prompt-engineering" >}})

</details>

<details>
<summary><strong>06. [A] LLM 추론 성능 지표 (TTFT · TPOT)</strong></summary>

- **1. 정의 (1줄)**: LLM 서빙 응답성을 측정하는 2대 핵심 지표로, 입력 프롬프트를 병렬 처리하는 프리필(Prefill) 단계의 첫 토큰 지연(TTFT)과 자기회귀 생성인 디코드(Decode) 단계의 토큰당 생성 시간(TPOT)으로 구분된다.
- **2. 구성도 (네모 3개)**: `[Prefill: 첫토큰(TTFT)]  ↔  [Decode: 토큰당(TPOT)]  →  [비교축: 병렬·메모리·배칭]`
- **3. 키워드 (3개)**: `Prefill(TTFT)` · `Decode(TPOT)` · `연속 배칭`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/llm-lightweight-inference-performance" >}})

</details>

<details>
<summary><strong>07. [A] MCP (Model Context Protocol)</strong></summary>

- **1. 정의 (1줄)**: AI 모델(Host/Client)과 외부 데이터·도구(Server)를 JSON-RPC 2.0(stdio/Streamable HTTP)으로 연결해 M×N 연동 문제를 M+N으로 해결하는 개방형 표준 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[Host·Client 요청]  →  [JSON-RPC·HTTP 전송]  →  [Server(T·R·P) M+N표준]`
- **3. 키워드 (3개)**: `Host-Client-Server` · `Streamable HTTP` · `M×N→M+N`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/agentic-ai-mcp-multiagent" >}})

</details>

<details>
<summary><strong>08. [A] NIST AI RMF (AI 위험관리 프레임워크)</strong></summary>

- **1. 정의 (1줄)**: 미국 NIST가 제시한 자발적·비인증 AI 위험관리 프레임워크로, GOVERN(기반) → MAP(식별) → MEASURE(측정) → MANAGE(관리) 4대 기능을 순환 적용해 보안·프라이버시·사회적 AI 리스크를 체계적으로 통제한다.
- **2. 구성도 (네모 3개)**: `[GOVERN 기반·MAP 식별]  →  [MEASURE 측정·MANAGE]  →  [자발적 AI 위험관리]`
- **3. 키워드 (3개)**: `GOVERN/MAP/MEASURE/MANAGE` · `자발적 프레임워크` · `AI 리스크 3범주(보·프·사)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-risk-governance-standards" >}})

</details>

<details>
<summary><strong>09. [A] Paged Attention (vLLM KV 캐시 관리)</strong></summary>

- **1. 정의 (1줄)**: LLM 추론 시 발생하는 KV 캐시 메모리 단편화를 해결하기 위해 OS 가상메모리 페이징 원리를 도입한 기술(vLLM)이다.
- **2. 구성도 (네모 3개)**: `[KV캐시 단편화 문제]  →  [블록테이블·비연속페이징]  →  [Prefix공유·서빙처리량↑]`
- **3. 키워드 (3개)**: `KV 캐시 단편화` · `블록 테이블 매핑` · `비연속 할당`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/llm-lightweight-inference-performance" >}})

</details>

<details>
<summary><strong>10. [A] Transformer & Self-Attention</strong></summary>

- **1. 정의 (1줄)**: RNN의 순차 처리 한계를 극복해 문장 내 모든 토큰 쌍의 상관관계를 Q·K·V 행렬 연산으로 병렬 계산하는 딥러닝 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[토큰임베딩+위치인코딩]  →  [Q·K·V Multi-Head 병렬]  →  [장거리의존성·병렬학습]`
- **3. 키워드 (3개)**: `Q·K·V 행렬` · `Scaled Dot-Product Attention` · `Multi-Head Attention`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/transformer-self-attention-moe" >}})

</details>

<details>
<summary><strong>11. [A] 다중 에이전트 시스템 (MAS, Multi-Agent System)</strong></summary>

- **1. 정의 (1줄)**: 복잡한 단일 대형 모델 대신 오케스트레이터·전문·검증(Critic)·실행 등 특화 역할을 맡은 복수 AI 에이전트가 상호 협업·토론·검증하여 고난도 과업을 해결하는 분산 협업 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[오케스트레이터 분배]  →  [전문·검증(Critic)·실행]  →  [A2A 협업·신뢰경계관리]`
- **3. 키워드 (3개)**: `오케스트레이터` · `전문/검증(Critic)/실행 에이전트` · `역할 분담`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/agentic-ai-mcp-multiagent" >}})

</details>

<details>
<summary><strong>12. [A] 멀티 GPU 분산학습 (DP·MP·PP·TP)</strong></summary>

- **1. 정의 (1줄)**: 단일 GPU의 메모리·연산 한계를 넘는 초거대 모델을 복수 GPU에 분산해 학습하는 기법이다.
- **2. 구성도 (네모 3개)**: `[초거대 모델·데이터]  →  [DP·MP·PP·TP·ZeRO]  →  [NVLink·All-reduce 확장]`
- **3. 키워드 (3개)**: `DP/MP/PP/TP` · `All-reduce` · `DeepSpeed ZeRO`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-hardware-gpu-tpu-multigpu" >}})

</details>

<details>
<summary><strong>13. [A] 멀티모달 LLM (Multimodal LLM)</strong></summary>

- **1. 정의 (1줄)**: 텍스트뿐 아니라 이미지·음성·영상 등 이기종 모달리티를 각 전용 인코더로 임베딩하고 프로젝션 레이어·Cross-Attention으로 공통 표현 공간에 정렬(CLIP 등)해 통합 이해·생성하는 초거대 AI 모델이다.
- **2. 구성도 (네모 3개)**: `[텍스트·이미지·음성 입력]  →  [전용인코더·프로젝션·CLIP]  →  [통합표현·Cross-Attention]`
- **3. 키워드 (3개)**: `모달리티 인코더` · `프로젝션 레이어` · `Cross-Attention`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/multimodal-llm-generative-model-quality" >}})

</details>

<details>
<summary><strong>14. [A] 에이전틱 AI (Agentic AI)</strong></summary>

- **1. 정의 (1줄)**: 단순 질의응답을 넘어 스스로 목표를 분해·계획(ReAct/CoT)하고 외부 도구 호출·장기기억·피드백 루프를 통해 자율적으로 과업을 완수하는 지능형 AI 시스템이다.
- **2. 구성도 (네모 3개)**: `[목표 분해·ReAct 계획]  →  [도구호출·장기기억 루프]  →  [자율과업·PoLP/HITL]`
- **3. 키워드 (3개)**: `자율성` · `도구사용` · `ReAct/CoT`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/agentic-ai-mcp-multiagent" >}})

</details>

<details>
<summary><strong>15. [A] 인공지능 영향평가(AI Impact Assessment) 총론과 수행 단계</strong></summary>

- **1. 정의 (1줄)**: AI 시스템의 개발·도입 전과 운영 중 발생할 수 있는 인권·안전·편향·사회적 부작용을 사전 식별하고 완화 방안을 수립하는 제도로, 개인정보 영향평가(PIA)의 예방 구조를 확장한 체계다.
- **2. 구성도 (네모 3개)**: `[개인정보 영향평가]  ↔  [AI 영향평가]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `고위험/고영향 AI` · `PIA 확장` · `자동화된 의사결정`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-impact-assessment" >}})

</details>

<details>
<summary><strong>16. [A] 인공지능기본법 (2026 시행)</strong></summary>

- **1. 정의 (1줄)**: AI 산업 진흥과 신뢰 기반 조성을 동시에 규율하는 국내 기본 법제이다.
- **2. 구성도 (네모 3개)**: `[고영향AI 10대영역]  →  [생성물표시·영향평가]  →  [산업진흥·신뢰규제 균형]`
- **3. 키워드 (3개)**: `인공지능기본법` · `고영향 AI(10대 영역)` · `AI 생성물 표시`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-basic-law-user-protection" >}})

</details>

<details>
<summary><strong>17. [A] 자율주행 AI 안전표준 (SOTIF · ISO/PAS 8800)</strong></summary>

- **1. 정의 (1줄)**: 결함 없는 상태의 센서·알고리즘 성능한계 위험을 다루는 ISO 21448(SOTIF)에서 확장되어, 자율주행 AI 모델 특유의 불확실성·데이터 편향·분포변화를 전 생애주기에 걸쳐 검증하는 ISO/PAS 8800 안전표준이다.
- **2. 구성도 (네모 3개)**: `[ISO 21448 성능한계]  →  [ISO/PAS 8800 AI안전]  →  [편향·분포변화 ODD검증]`
- **3. 키워드 (3개)**: `ISO 21448(SOTIF)` · `ISO/PAS 8800(AI 안전)` · `성능한계`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/autonomous-driving-navigation-safety" >}})

</details>

<details>
<summary><strong>18. [A] 정서 인공지능 (Affective AI)</strong></summary>

- **1. 정의 (1줄)**: MIT 미디어랩의 Affective Computing에서 출발해 표정·음성·텍스트·생체신호를 멀티모달 분석함으로써 인간의 감정을 인식하고 상황에 맞게 반응하는 인공지능 기술이다.
- **2. 구성도 (네모 3개)**: `[표정·음성·텍스트·생체신호]  →  [정서 인식·추론·생성]  →  [공감형 서비스·윤리통제]`
- **3. 키워드 (3개)**: `감정인식` · `Valence-Arousal` · `Ekman 6대 감정`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/affective-ai" >}})

</details>

<details>
<summary><strong>19. [A] 프롬프트 엔지니어링 (Prompt Engineering)</strong></summary>

- **1. 정의 (1줄)**: LLM 가중치를 재학습하지 않고 입력 지시문(프롬프트)의 구조·예시·역할을 정교하게 설계해 정확하고 일관된 출력을 유도하는 기술이다.
- **2. 구성도 (네모 3개)**: `[가중치 비변경 지시문]  →  [Few-shot·CoT·ToT·역할]  →  [정확·구조화 출력유도]`
- **3. 키워드 (3개)**: `Zero/Few-shot` · `CoT(연쇄사고)` · `ToT`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/llm-alignment-prompt-engineering" >}})

</details>

<details>
<summary><strong>20. [A] 하네스 엔지니어링 (Harness Engineering)</strong></summary>

- **1. 정의 (1줄)**: 단일 LLM 모델의 한계를 넘어 실무 에이전트가 안정적으로 동작하도록 도구 인터페이스·컨텍스트 관리·루프 제어(Plan-Act-Observe-Reflect)·오류 복구·가드레일·평가 등 실행 환경 전반을 설계하는 공학 기법이다.
- **2. 구성도 (네모 3개)**: `[도구·컨텍스트 인터페이스]  →  [Plan-Act-Observe·가드레일]  →  [오류복구·안정 에이전트]`
- **3. 키워드 (3개)**: `도구 인터페이스` · `컨텍스트 관리` · `에이전트 루프`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/llm-alignment-prompt-engineering" >}})

</details>

## B급 — 주 2~3회 확장 (27개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>21. [B] AIaaS 및 공공부문 SaaS 이용 가이드라인</strong></summary>

- **1. 정의 (1줄)**: AI 인프라와 모델을 클라우드 서비스 형태로 제공하는 AIaaS와, 공공기관이 SaaS를 안전하게 도입할 수 있도록 위험관리 및 SLA 기준을 규정한 공공부문 SaaS 이용 가이드라인이다.
- **2. 구성도 (네모 3개)**: `[기관 데이터·AI 수요]  →  [AIaaS·SaaS·보안등급 선택]  →  [신속 도입·책임 통제]`
- **3. 키워드 (3개)**: `API·ML·에(AIaaS 3계층)` · `MLaaS` · `Foundation Model API`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/aiaas-public-saas-guideline" >}})

</details>

<details>
<summary><strong>22. [B] IMO 자율운항선박 (MASS) 및 해상 사이버보안</strong></summary>

- **1. 정의 (1줄)**: 국제해사기구(IMO)가 정의한 MASS(Level 1~4)는 의사결정 지원에서 완전 무인 자율운항까지 단계화한 해상 자율체계이다.
- **2. 구성도 (네모 3개)**: `[IMO MASS Lv1~4]  →  [SAN/INS·망분리/성숙도]  →  [Fail-safe 안전자율운항]`
- **3. 키워드 (3개)**: `IMO MASS Level 1~4` · `SAN/INS` · `보안성숙도 5단계`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/autonomous-driving-navigation-safety" >}})

</details>

<details>
<summary><strong>23. [B] IT 관련 법규 및 공공 정책</strong></summary>

- **1. 정의 (1줄)**: 데이터 활용과 사생활 보호의 조화를 도모하는 개인정보보호법(가명정보)과, 중소 SW 기업의 동반성장 및 대기업 참여 제한을 규정하는 소프트웨어진흥법 등 국가 IT 법·제도 프레임워크이다.
- **2. 구성도 (네모 3개)**: `[데이터·SW 사업활동]  →  [개인정보보호법·SW진흥법 통제]  →  [활용·권리·공정경쟁]`
- **3. 키워드 (3개)**: `익·가·개` · `통·과·공` · `안전조치의무 (추가정보 분리)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/it-regulations-policies" >}})

</details>

<details>
<summary><strong>24. [B] LLM 압축·PEFT·KV 캐시 최적화</strong></summary>

- **1. 정의 (1줄)**: 가중치 양자화·프루닝·지식증류는 모델 크기와 연산량을 줄인다.
- **2. 구성도 (네모 3개)**: `[양자화·프루닝·증류]  →  [LoRA/QLoRA·KV캐시압축]  →  [모델경량·학습/추론절감]`
- **3. 키워드 (3개)**: `가중치 양자화` · `프루닝` · `지식증류`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/llm-lightweight-inference-performance" >}})

</details>

<details>
<summary><strong>25. [B] MoE (Mixture of Experts, 전문가 혼합)</strong></summary>

- **1. 정의 (1줄)**: 모델 전체 파라미터를 매번 계산하지 않고, 게이팅 네트워크(Router)가 입력 토큰별로 가장 적합한 상위 K개 전문가(Expert) 서브네트워크만 희소 활성화(Sparse Activation)해 연산 효율과 모델 용량을 동시에 높이는 구조이다.
- **2. 구성도 (네모 3개)**: `[입력토큰→Router(게이팅)]  →  [Top-K Expert 희소활성]  →  [연산절감·로드밸런싱]`
- **3. 키워드 (3개)**: `게이팅 네트워크(Router)` · `Sparse Activation` · `Top-K Expert`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/transformer-self-attention-moe" >}})

</details>

<details>
<summary><strong>26. [B] OPC UA 산업용 통신 표준</strong></summary>

- **1. 정의 (1줄)**: Microsoft DCOM 기반 기존 OPC의 Windows 의존성과 보안 취약점을 극복하기 위해, TCP/IP 기반으로 플랫폼·벤더 중립성을 확보한 차세대 산업자동화 통신 프로토콜(IEC 62541)이다.
- **2. 구성도 (네모 3개)**: `[센서·PLC·SCADA·MES]  →  [OPC UA 정보모델·보안통신]  →  [벤더중립 수직·수평통합]`
- **3. 키워드 (3개)**: `IEC 62541` · `X.509 인증서/TLS` · `통합 정보모델`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/opc-ua-industrial-protocol" >}})

</details>

<details>
<summary><strong>27. [B] PLM 특성 및 LLM 훈련 과정</strong></summary>

- **1. 정의 (1줄)**: 대규모 비라벨 텍스트의 자기지도학습으로 언어 패턴을 사전 습득한 PLM(BERT·GPT·T5)에, 사전학습·지도미세조정(SFT)·인간피드백 강화학습(RLHF) 3단계를 거쳐 범용 대화·추론 LLM을 완성하는 훈련 과정이다.
- **2. 구성도 (네모 3개)**: `[대규모 비라벨 텍스트]  →  [Pretrain·SFT·RLHF]  →  [정렬된 범용 LLM]`
- **3. 키워드 (3개)**: `자기지도학습` · `MLM/CLM` · `Pre-training/SFT/RLHF`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/plm-to-llm-training" >}})

</details>

<details>
<summary><strong>28. [B] VAE (Variational AutoEncoder, 변이형 오토인코더)</strong></summary>

- **1. 정의 (1줄)**: 입력을 잠재공간(Latent Space)의 확률분포(평균 μ·표준편차 σ)로 인코딩하고 재매개변수화 트릭(z=μ+εσ)으로 샘플링해 새 데이터를 생성하는 확률적 생성모델이다.
- **2. 구성도 (네모 3개)**: `[인코더 잠재분포(μ·σ)]  →  [재매개변수화(z=μ+εσ)]  →  [ELBO(복원+KL) 생성]`
- **3. 키워드 (3개)**: `잠재공간(Latent Space)` · `평균 μ/표준편차 σ` · `재매개변수화 트릭`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/multimodal-llm-generative-model-quality" >}})

</details>

<details>
<summary><strong>29. [B] 강화학습 · MDP 구성요소</strong></summary>

- **1. 정의 (1줄)**: 에이전트가 환경과 상호작용하며 누적 보상을 최대화하는 정책(Policy)을 학습하는 머신러닝 패러다임이다.
- **2. 구성도 (네모 3개)**: `[상태(S)·행동(A) 상호작용]  →  [MDP·Q-Learning/DQN/PPO]  →  [누적보상(R) 최적정책]`
- **3. 키워드 (3개)**: `MDP` · `Q-Learning` · `DQN`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/vpp-ai-optimization-rl-gnn-timeseries" >}})

</details>

<details>
<summary><strong>30. [B] 국가 AI 윤리원칙 (2020·2026) & 신뢰성</strong></summary>

- **1. 정의 (1줄)**: 2020 국가 AI 윤리기준(3원칙·10요건)에서 개정된 2026 대한민국 AI 윤리원칙은 3대 가치(존엄·공동선·지속가능성)와 7대 원칙을 제시하며, 기술 지표로 AI 신뢰성 7대 속성과 연계된다.
- **2. 구성도 (네모 3개)**: `[3대가치(존엄·공동·지속)]  →  [7대원칙·신뢰성 7속성]  →  [인간중심 책임 AI구현]`
- **3. 키워드 (3개)**: `2026 3대 가치·7대 원칙` · `2020 3원칙·10요건` · `AI 신뢰성 7대 속성`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-risk-governance-standards" >}})

</details>

<details>
<summary><strong>31. [B] 뉴로모픽 컴퓨팅 (SNN)</strong></summary>

- **1. 정의 (1줄)**: 인간 뇌의 뉴런·시냅스 구조를 하드웨어로 모방해 연산과 메모리를 통합하고 이벤트 기반 비동기 스파이크(SNN)로 처리하는 초저전력 아키텍처이다.
- **2. 구성도 (네모 3개)**: `[뇌 뉴런·시냅스 모방]  →  [SNN 비동기스파이크·STDP]  →  [연산메모리통합·초저전력]`
- **3. 키워드 (3개)**: `SNN` · `STDP` · `In-Memory Computing`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/quantum-ml-neuromorphic-computing" >}})

</details>

<details>
<summary><strong>32. [B] 디지털 치료기기 (DTx, Digital Therapeutics)</strong></summary>

- **1. 정의 (1줄)**: 질병의 예방·관리·치료를 위해 모바일 앱·VR 등 소프트웨어로 근거 기반 치료적 개입을 제공하는 의료기기이다.
- **2. 구성도 (네모 3개)**: `[질환·임상근거]  →  [DTx SW 개발·임상·허가]  →  [예방·관리·치료]`
- **3. 키워드 (3개)**: `SaMD` · `임상적 유효성` · `RCT`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/digital-therapeutics" >}})

</details>

<details>
<summary><strong>33. [B] 머신 언러닝(Machine Unlearning): 필요성, 기법, 발전 방안</strong></summary>

- **1. 정의 (1줄)**: 학습이 완료된 모델에서 특정 데이터나 그 영향을 완전 재학습(Full Retraining)보다 낮은 비용으로 제거해, 처음부터 해당 데이터를 학습하지 않은 것과 동등한 상태로 재구성하는 기술이다.
- **2. 구성도 (네모 3개)**: `[삭제요청 데이터 Df]  →  [Exact·Approximate Unlearning]  →  [영향 제거 모델 M′]`
- **3. 키워드 (3개)**: `GDPR 잊힐 권리` · `개인정보 삭제권` · `SISA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/machine-unlearning" >}})

</details>

<details>
<summary><strong>34. [B] 멀티클라우드 전략</strong></summary>

- **1. 정의 (1줄)**: 특정 벤더 종속(Vendor Lock-in)을 완화하고 CSP별 강점 서비스·가용성·데이터 주권·비용 최적화를 달성하기 위해 복수의 퍼블릭 클라우드를 병행 활용하는 아키텍처 전략이다.
- **2. 구성도 (네모 3개)**: `[복수 CSP 분산배치]  →  [K8s·Terraform·IAM통합]  →  [Lock-in완화·가용성/주권]`
- **3. 키워드 (3개)**: `Vendor Lock-in` · `Egress Cost` · `Kubernetes/Terraform`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/cloud-service-model-multicloud" >}})

</details>

<details>
<summary><strong>35. [B] 메타버스 및 IoT 디지털 트윈</strong></summary>

- **1. 정의 (1줄)**: 실시간 데이터로 물리 자산을 가상 공간에 대칭 재현하는 디지털 트윈(CPS)과, 데이터 발생지(Edge) 인근에서 분산 연산을 수행해 극저지연을 보장하는 엣지 컴퓨팅 기술이다.
- **2. 구성도 (네모 3개)**: `[물리 센서·IoT]  →  [Edge 처리·Digital Twin 시뮬레이션]  →  [예측·최적제어]`
- **3. 키워드 (3개)**: `물·가·연` · `CPS 루프(Actuator 제어)` · `BIM/GIS·What-if 시뮬레이션`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/digitaltwin-edge" >}})

</details>

<details>
<summary><strong>36. [B] 몬테카를로 트리탐색 (MCTS)</strong></summary>

- **1. 정의 (1줄)**: 무작위 시뮬레이션(Rollout) 통계로 유망한 탐색 경로를 확장해 최적 의사결정을 찾는 휴리스틱 트리 탐색 알고리즘이다.
- **2. 구성도 (네모 3개)**: `[선택(UCT)·확장]  →  [시뮬레이션(Rollout)]  →  [역전파·최적경로 도출]`
- **3. 키워드 (3개)**: `Selection/Expansion/Simulation/Backpropagation` · `UCT` · `AlphaGo`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/mcts-ai-fundamental-limits" >}})

</details>

<details>
<summary><strong>37. [B] 블록체인 분산 합의 알고리즘</strong></summary>

- **1. 정의 (1줄)**: 중앙 신뢰기관 없이 분산 노드 간 거래 무결성에 합의하는 분산 합의 알고리즘(작·지·대·비)과, 확장성·보안성·탈중앙화를 동시에 충족하기 어려운 한계를 해결하는 트릴레마 극복 기술이다.
- **2. 구성도 (네모 3개)**: `[분산 노드·거래]  →  [PoW·PoS·BFT 합의]  →  [일관 원장·트릴레마]`
- **3. 키워드 (3개)**: `PoW / PoS / DPoS` · `PBFT ($3f+1$)` · `블록체인 트릴레마`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/blockchain-consensus" >}})

</details>

<details>
<summary><strong>38. [B] 생성형 AI 이용자 보호 가이드라인</strong></summary>

- **1. 정의 (1줄)**: 생성형 AI 서비스 이용 중 발생하는 오정보·편향·권리침해·과도한 의존 피해를 예방하기 위한 자율·행정 지침이다.
- **2. 구성도 (네모 3개)**: `[생성물표시·워터마크]  →  [설명제공·이의제기절차]  →  [오정보·취약이용자 보호]`
- **3. 키워드 (3개)**: `AI 생성물 표시` · `워터마크` · `설명 제공`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-basic-law-user-protection" >}})

</details>

<details>
<summary><strong>39. [B] 앰비언트 컴퓨팅 (Ambient Computing)</strong></summary>

- **1. 정의 (1줄)**: 사용자가 기기를 직접 조작하거나 명령하지 않아도 주변 환경에 스며든 센서·AI·네트워크가 상황과 맥락을 스스로 인지·추론해, 필요한 서비스를 보이지 않게(Invisible) 자동 제공하는 차세대 컴퓨팅 패러다임이다.
- **2. 구성도 (네모 3개)**: `[환경 센서·IoT]  →  [자율 판단·오케스트레이션]  →  [무의식적 서비스 자동 실행]`
- **3. 키워드 (3개)**: `앰비언트 컴퓨팅` · `상황인지(Context-Aware)` · `Invisible UI`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/ambient-computing" >}})

</details>

<details>
<summary><strong>40. [B] 온디바이스 AI (vs 클라우드 AI)</strong></summary>

- **1. 정의 (1줄)**: 원격 클라우드 서버에 의존하지 않고 스마트폰·IoT 등 단말 내 NPU에서 AI 모델을 직접 추론하는 기술이다.
- **2. 구성도 (네모 3개)**: `[온디바이스: NPU·경량화]  ↔  [클라우드: 초거대·고연산]  →  [비교축: 지연·보안·전력]`
- **3. 키워드 (3개)**: `NPU` · `TinyML` · `ONNX Runtime`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/intelligent-edge-ondevice-ai" >}})

</details>

<details>
<summary><strong>41. [B] 인공지능 및 거대언어모델, RAG</strong></summary>

- **1. 정의 (1줄)**: Transformer 기반으로 대규모 언어를 이해·생성하는 LLM과, 환각(할루시네이션)을 줄이기 위해 외부 벡터 DB의 지식을 프롬프트에 동적 병합해 답변을 생성하는 RAG 기술이다.
- **2. 구성도 (네모 3개)**: `[질의·문서 Corpus]  →  [Embedding·Vector 검색·LLM]  →  [근거 기반 답변]`
- **3. 키워드 (3개)**: `Transformer` · `할루시네이션` · `임베딩`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/llm-rag-technology" >}})

</details>

<details>
<summary><strong>42. [B] 지능형 엣지 컴퓨팅</strong></summary>

- **1. 정의 (1줄)**: 데이터 발생지 인접 노드(디바이스·게이트웨이·MEC)에서 직접 AI 추론·의사결정을 수행하는 분산 컴퓨팅 체계이다.
- **2. 구성도 (네모 3개)**: `[데이터 발생 인접노드]  →  [MEC·게이트웨이·연합학습]  →  [초저지연·대역폭절감]`
- **3. 키워드 (3개)**: `MEC` · `연합학습(Federated Learning)` · `엣지 게이트웨이`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/intelligent-edge-ondevice-ai" >}})

</details>

<details>
<summary><strong>43. [B] 차등 트랜스포머 (Differential Transformer)</strong></summary>

- **1. 정의 (1줄)**: 기존 Self-Attention이 불필요한 문맥에 주의를 분산시키는 어텐션 노이즈를 해결하기 위해, 두 개의 독립 어텐션 맵의 차(A1 - λA2)를 계산해 공통 노이즈를 상쇄(노이즈 캔슬링)함으로써 장문맥 추론·환각 억제를 높이는 구조이다.
- **2. 구성도 (네모 3개)**: `[두 어텐션맵 차(A1-λA2)]  →  [어텐션 노이즈 캔슬링]  →  [장문맥집중·환각억제]`
- **3. 키워드 (3개)**: `DiffAttn=(A1-λA2)V` · `어텐션 노이즈 캔슬링` · `학습가능 λ`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/transformer-self-attention-moe" >}})

</details>

<details>
<summary><strong>44. [B] 차원의 저주 · 모라벡의 역설</strong></summary>

- **1. 정의 (1줄)**: AI의 대표적 근본 한계 개념이다. 차원의 저주는 차원 증가 시 데이터가 희소해져 거리·밀도 추정이 붕괴하는 현상이고, 모라벡의 역설은 추론은 쉽지만 감각·운동 제어가 AI에게 훨씬 어려운 현상이다.
- **2. 구성도 (네모 3개)**: `[차원의저주: 공간희소화]  ↔  [모라벡: 감각운동 난이도]  →  [비교축: PCA·체화AI해법]`
- **3. 키워드 (3개)**: `공간 희소성(Sparsity)` · `차원축소(PCA)` · `암묵지(Tacit Knowledge)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/mcts-ai-fundamental-limits" >}})

</details>

<details>
<summary><strong>45. [B] 초거대 AI 및 공공부문 LLM 도입 아키텍처·가이드라인</strong></summary>

- **1. 정의 (1줄)**: 수천억~수조 개 파라미터를 갖춘 범용 파운데이션 모델인 초거대 AI와, 공공기관이 이를 안전하게 도입할 때 준수해야 할 원칙과 아키텍처를 규정한 공공부문 도입·활용 가이드라인이다.
- **2. 구성도 (네모 3개)**: `[공공 데이터·업무 수요]  →  [LLM·RAG·보안 아키텍처]  →  [PoC·도입·모니터링]`
- **3. 키워드 (3개)**: `파운데이션 모델` · `창발성(Emergence)` · `책·투·공·안·데·사`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/large-scale-ai-public-sector" >}})

</details>

<details>
<summary><strong>46. [B] 클라우드 서비스 유형 (IaaS~FaaS)</strong></summary>

- **1. 정의 (1줄)**: CSP가 관리하는 인프라·플랫폼 추상화 수준에 따라 IaaS → PaaS → SaaS → FaaS(서버리스)로 구분되는 서비스 모델이다.
- **2. 구성도 (네모 3개)**: `[IaaS(인프라)→PaaS]  →  [SaaS(앱)→FaaS(서버리스)]  →  [추상화·공유책임 스펙트럼]`
- **3. 키워드 (3개)**: `IaaS` · `PaaS` · `SaaS`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/cloud-service-model-multicloud" >}})

</details>

<details>
<summary><strong>47. [B] 피지컬 AI(Physical AI) 기술요소·동향과 VLA(Vision-Language-Action) 모델</strong></summary>

- **1. 정의 (1줄)**: 물리 세계를 인지·이해하고 행동을 계획·수행해 현실 공간에서 자율 작동하는 체화(Embodied) AI인 피지컬 AI와, 시각·언어 입력을 로봇의 물리 행동으로 직접 변환하는 통합 파운데이션 모델 VLA이다.
- **2. 구성도 (네모 3개)**: `[Vision·Language·센서]  →  [VLA·World Model 판단]  →  [로봇 Action·환경 피드백]`
- **3. 키워드 (3개)**: `인지-판단-행동 폐루프` · `Sim-to-Real` · `World Model`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/physical-ai-vla" >}})

</details>

## C급 — 시험 직전 확인 (21개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>48. [C] AI 발전 3단계 (ANI · AGI · ASI)</strong></summary>

- **1. 정의 (1줄)**: 인공지능의 지능 범위와 일반화 수준에 따른 3단계 발전 분류이다.
- **2. 구성도 (네모 3개)**: `[ANI(특정과업 특화)]  →  [AGI(인간수준 범용지능)]  →  [ASI(인간초월 초지능)]`
- **3. 키워드 (3개)**: `ANI(Narrow)` · `AGI(General)` · `ASI(Super)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/mcts-ai-fundamental-limits" >}})

</details>

<details>
<summary><strong>49. [C] LSTM과 GRU</strong></summary>

- **1. 정의 (1줄)**: RNN의 기울기 소실(Vanishing Gradient) 문제를 셀 상태(Cell State)와 게이트 구조로 해결해 장기 의존성을 보존하는 LSTM과, 게이트를 2개로 단순화해 연산 효율을 높인 GRU이다.
- **2. 구성도 (네모 3개)**: `[LSTM]  ↔  [GRU]  →  [비교축: 게이트수·상태·적용예]`
- **3. 키워드 (3개)**: `Forget/Input/Output Gate` · `Cell State` · `Reset/Update Gate`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/lstm-gru" >}})

</details>

<details>
<summary><strong>50. [C] RPA (로봇 프로세스 자동화)와 하이퍼오토메이션</strong></summary>

- **1. 정의 (1줄)**: 규칙 기반의 단순·반복 PC 업무를 소프트웨어 봇의 UI 조작·API 호출로 자동화하는 RPA와, 여기에 AI·프로세스 마이닝·iPaaS를 결합해 비정형·종단간(E2E) 업무까지 자율 자동화하는 하이퍼오토메이션이다.
- **2. 구성도 (네모 3개)**: `[전통 RPA]  ↔  [하이퍼오토메이션]  →  [비교축: 대상/방식]`
- **3. 키워드 (3개)**: `RPA` · `하이퍼오토메이션(Hyperautomation)` · `Attended/Unattended Bot`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/rpa-hyperautomation" >}})

</details>

<details>
<summary><strong>51. [C] VPP AI 적용 (GNN · 시계열 딥러닝)</strong></summary>

- **1. 정의 (1줄)**: 분산 에너지원을 통합 운영하는 가상발전소(VPP)의 전력망 토폴로지와 수요·발전을 예측하는 AI 융합 기술이다.
- **2. 구성도 (네모 3개)**: `[분산에너지 전력망·시계열]  →  [GNN 메시지패싱·TFT/LSTM]  →  [수요/발전예측·VPP최적화]`
- **3. 키워드 (3개)**: `VPP` · `GNN(GCN/GAT/GraphSAGE)` · `메시지 패싱`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/vpp-ai-optimization-rl-gnn-timeseries" >}})

</details>

<details>
<summary><strong>52. [C] 경사하강법 (Gradient Descent) & 옵티마이저</strong></summary>

- **1. 정의 (1줄)**: 비용함수의 기울기(Gradient) 반대 방향으로 가중치를 반복 갱신해 손실을 최소화하는 최적화 알고리즘이다.
- **2. 구성도 (네모 3개)**: `[손실함수 기울기 계산]  →  [SGD·Momentum·Adam]  →  [가중치갱신·최적점수렴]`
- **3. 키워드 (3개)**: `SGD` · `Momentum` · `RMSProp`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/neural-network-training-fundamentals" >}})

</details>

<details>
<summary><strong>53. [C] 공공 마이데이터 활용 방안</strong></summary>

- **1. 정의 (1줄)**: 개인정보보호법과 전자정부법의 데이터 이동권을 근거로, 행정·공공기관이 보유한 개인정보를 정보주체의 요구에 따라 본인이나 제3자에게 전송하는 공공 마이데이터 제도이다.
- **2. 구성도 (네모 3개)**: `[정보주체 전송요구]  →  [공공데이터·표준 API·인증]  →  [본인·제3자 서비스]`
- **3. 키워드 (3개)**: `데이터 이동권` · `정부24 마이데이터` · `OAuth 2.0 표준API`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/public-mydata-utilization" >}})

</details>

<details>
<summary><strong>54. [C] 공공 클라우드 조달제도 (안전성 검토 및 디지털서비스 전문계약제도)</strong></summary>

- **1. 정의 (1줄)**: 공공기관의 클라우드 도입 시 보안 기준을 규정하는 클라우드 서비스 안전성 검토(CSAP 3등급)와, 클라우드·SaaS 등 디지털서비스를 이용약관 기반 구독형으로 신속 조달하는 디지털서비스 전문계약제도이다.
- **2. 구성도 (네모 3개)**: `[공공 클라우드 수요]  →  [CSAP·안전성검토·전문계약]  →  [신속조달·사후점검]`
- **3. 키워드 (3개)**: `CSAP 상/중/하 등급` · `KISA vs 국정원 검토` · `BCP/DRP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/public-cloud-procurement-safety-review" >}})

</details>

<details>
<summary><strong>55. [C] 국가AI컴퓨팅센터: 개념·추진배경, 기술적 구성요소, 관리적 고려사항</strong></summary>

- **1. 정의 (1줄)**: 국가 AI 연구개발과 산업 활용을 위해 정부와 민간이 공동 투자해 대규모 GPU·AI 반도체 클러스터와 데이터센터를 구축·운영하는 국책 인프라로, 자국 AI 주권(Sovereign AI) 확보를 위한 전략 자산이다.
- **2. 구성도 (네모 3개)**: `[정부 정책·민간 투자]  →  [GPU·AI반도체·DC 공동 인프라]  →  [산업지원·Sovereign AI]`
- **3. 키워드 (3개)**: `Sovereign AI` · `GPU 클러스터(H100/B200급)` · `InfiniBand/NVLink`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/national-ai-computing-center" >}})

</details>

<details>
<summary><strong>56. [C] 다크 팩토리 (Dark Factory)</strong></summary>

- **1. 정의 (1줄)**: 조명이 필요 없을 만큼 사람 개입 없이 운영되는 완전 무인 자동화 공장으로, 로봇·AI·IoT가 가공·조립·검사·물류 전 과정을 자율 수행하는 스마트팩토리의 최종 진화 단계이다.
- **2. 구성도 (네모 3개)**: `[스마트팩토리 진화 단계]  →  [완전 무인화]  →  [24/7 무중단 가동]`
- **3. 키워드 (3개)**: `완전무인화` · `예지보전(PdM)` · `머신비전`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/dark-factory" >}})

</details>

<details>
<summary><strong>57. [C] 비용함수 (Cost / Loss Function)</strong></summary>

- **1. 정의 (1줄)**: 신경망의 예측값과 실제 정답 간의 오차를 하나의 스칼라 값으로 정량화해 학습 방향을 제시하는 목적함수이다.
- **2. 구성도 (네모 3개)**: `[예측값·실제정답 비교]  →  [MSE(회귀)·Cross-Entropy]  →  [스칼라오차·역전파기준]`
- **3. 키워드 (3개)**: `손실함수/목적함수` · `MSE(회귀)` · `Cross-Entropy(분류)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/neural-network-training-fundamentals" >}})

</details>

<details>
<summary><strong>58. [C] 스마트시티 데이터 거버넌스 및 지속가능성</strong></summary>

- **1. 정의 (1줄)**: 도시 데이터를 핵심 공공자산으로 체계 관리하는 스마트시티 데이터 거버넌스와, ICT를 도시 인프라에 통합해 환경·사회·거버넌스(ESG) 측면의 지속가능성을 달성하는 스마트시티이다.
- **2. 구성도 (네모 3개)**: `[도시·공공 데이터]  →  [거버넌스·공유·스마트 인프라]  →  [환경·사회·운영 지속가능성]`
- **3. 키워드 (3개)**: `FAIR 원칙` · `CDO(데이터책임관)` · `데이터 신탁`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/smart-city-data-sustainability" >}})

</details>

<details>
<summary><strong>59. [C] 양자 머신러닝 (QML)</strong></summary>

- **1. 정의 (1줄)**: 양자역학의 중첩·얽힘·간섭 특성을 머신러닝에 적용해 특정 고차원 최적화·커널·선형대수 문제의 속도 향상을 탐색하는 차세대 컴퓨팅 분야이다.
- **2. 구성도 (네모 3개)**: `[큐비트 중첩·얽힘·간섭]  →  [NISQ·VQC/QSVM/QAOA]  →  [고차원 최적화·선형가속]`
- **3. 키워드 (3개)**: `큐비트` · `NISQ` · `VQC/QSVM/QAOA/HHL`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/quantum-ml-neuromorphic-computing" >}})

</details>

<details>
<summary><strong>60. [C] 워드 임베딩 (TF-IDF, Word2Vec)</strong></summary>

- **1. 정의 (1줄)**: 단어를 실수 벡터로 매핑해 의미·문맥 유사도를 수치화하는 워드 임베딩 기법군이다.
- **2. 구성도 (네모 3개)**: `[말뭉치·단어]  →  [TF-IDF / Word2Vec 학습]  →  [희소·밀집 벡터표현]`
- **3. 키워드 (3개)**: `희소 표현 vs 분산 표현` · `TF-IDF(t,d)=TF×IDF` · `CBOW/Skip-gram`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/word-embedding-tfidf-word2vec" >}})

</details>

<details>
<summary><strong>61. [C] 웹 3.0 (Web 3.0) 개념과 핵심 기술</strong></summary>

- **1. 정의 (1줄)**: 빅테크가 데이터와 수익을 독점하는 Web 2.0의 중앙집중 한계를 극복하기 위해, 블록체인·스마트컨트랙트·토큰 이코노미를 기반으로 사용자가 데이터 소유권과 거버넌스를 직접 갖는 탈중앙화 차세대 웹 패러다임이다.
- **2. 구성도 (네모 3개)**: `[Web 2.0]  ↔  [Web 3.0]  →  [비교축: 소유/인증]`
- **3. 키워드 (3개)**: `Web 3.0` · `탈중앙화` · `데이터 소유권`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/web3-decentralized-web" >}})

</details>

<details>
<summary><strong>62. [C] 인공지능 데이터센터 산업 진흥에 관한 특별법</strong></summary>

- **1. 정의 (1줄)**: 대규모 AI 연산 인프라 확보를 위해 AI 데이터센터(AIDC)의 신속한 구축과 전력·입지 지원, 산업 생태계 기반 조성을 규정하는 특별법으로 2026년 6월 제정되어 2027년 3월 10일 시행 예정이다.
- **2. 구성도 (네모 3개)**: `[시행 예정 특별법]  →  [관계기관 협의·복합 인허가]  →  [구축 절차 지원]`
- **3. 키워드 (3개)**: `추진체계` · `복합 인허가 일괄처리` · `전력계통영향평가 특례`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/ai-datacenter-special-act" >}})

</details>

<details>
<summary><strong>63. [C] 자율주행 ADAS / ADS (SAE J3016 레벨)</strong></summary>

- **1. 정의 (1줄)**: 운전자 보조 중심의 ADAS(Level 0~2)와 시스템이 주행을 주도하는 ADS(Level 3~5)로 구분되며(SAE J3016), 인지(센서) → 판단(경로계획) → 제어(조향·가감속) 3단계 파이프라인과 ODD(운영설계도메인)로 동작한다.
- **2. 구성도 (네모 3개)**: `[ADAS(Lv0~2) 운전자보조]  ↔  [ADS(Lv3~5) 시스템주도]  →  [비교축: 주체·ODD·제어]`
- **3. 키워드 (3개)**: `SAE J3016 Level 0~5` · `인지-판단-제어` · `ODD`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/autonomous-driving-navigation-safety" >}})

</details>

<details>
<summary><strong>64. [C] 조달청 제안서평가 세부기준 개정 및 대형SW사업 전문평가제도</strong></summary>

- **1. 정의 (1줄)**: 대규모 공공 SW 사업의 기술 변별력과 평가 공정성을 높이기 위해 2024년 9월 개정된 조달청 제안서 평가 기준과, 도메인 전문가가 기술력을 심층 검증하는 대형SW사업 전문평가제도이다.
- **2. 구성도 (네모 3개)**: `[대형 SW 발주]  →  [전문평가위원단 심층 검증]  →  [기술 중심 낙찰]`
- **3. 키워드 (3개)**: `협상에 의한 계약` · `대형SW 전문평가제도` · `차등점수제`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/large-sw-proposal-evaluation" >}})

</details>

<details>
<summary><strong>65. [C] 지식재산권 종류 및 소프트웨어 영향평가</strong></summary>

- **1. 정의 (1줄)**: 지적 창작물에 부여되는 법적 권리 체계인 지식재산권(산업재산권·저작권·신지식재산권)과, 대기업·공공기관의 SW 시장 참여가 중소기업에 미치는 영향을 사전 평가하는 소프트웨어 영향평가 제도이다.
- **2. 구성도 (네모 3개)**: `[창작물·공공 SW 사업]  →  [지식재산권 / SW영향평가]  →  [권리보호·시장영향 통제]`
- **3. 키워드 (3개)**: `산업재산권/저작권/신지식재산권` · `SW 이중보호(저작권+특허)` · `GPL/MIT 라이선스`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/ip-rights-sw-impact-assessment" >}})

</details>

<details>
<summary><strong>66. [C] 클라우드 네이티브 및 서버리스</strong></summary>

- **1. 정의 (1줄)**: 클라우드의 탄력성과 확장성을 극대화하는 클라우드 네이티브 아키텍처(컨·마·데·씨)와, 서버 관리 부담 없이 코드만 배포해 호출 이벤트 단위로 과금하는 서버리스 컴퓨팅이다.
- **2. 구성도 (네모 3개)**: `[Microservice·Container·Event]  →  [Cloud Native·FaaS/BaaS]  →  [자동확장·민첩배포]`
- **3. 키워드 (3개)**: `Cloud Native` · `FaaS vs BaaS` · `Cold Start`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/cloudnative-serverless" >}})

</details>

<details>
<summary><strong>67. [C] 파라미터 vs 하이퍼파라미터 및 베이지안 최적화</strong></summary>

- **1. 정의 (1줄)**: 학습 중 결정되는 파라미터와 학습 전 사전 설정하는 하이퍼파라미터를 구분하고, 블랙박스 목적함수를 베이즈 정리 기반 확률 모델로 근사해 최소 시도로 전역 최적점을 찾는 베이지안 최적화 튜닝 기법이다.
- **2. 구성도 (네모 3개)**: `[Grid/Random Search]  ↔  [베이지안 최적화]  →  [비교축: 방식]`
- **3. 키워드 (3개)**: `학습률/배치크기/은닉층 수` · `Grid/Random Search` · `대리모델(Surrogate Model)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/hyperparameter-tuning-bayesian-optimization" >}})

</details>

<details>
<summary><strong>68. [C] 활성화함수 (Activation Function)</strong></summary>

- **1. 정의 (1줄)**: 뉴런의 가중합 출력에 비선형성(Non-linearity)을 부여해 다층 신경망이 복잡한 패턴을 학습할 수 있게 하는 함수이다.
- **2. 구성도 (네모 3개)**: `[뉴런 가중합 입력]  →  [Sigmoid·ReLU·GELU]  →  [비선형성·기울기소실완화]`
- **3. 키워드 (3개)**: `비선형 변환` · `Sigmoid/Tanh` · `기울기 소실(Vanishing Gradient)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/08_EmergingTech/neural-network-training-fundamentals" >}})

</details>
