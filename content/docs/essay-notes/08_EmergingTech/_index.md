---
bookCollapseSection: true
title: "신기술"
---

| 중요도 | 논술 주제 | 핵심 질문 |
| :---: | :--- | :--- |
| A | [에이전틱 AI·MCP·멀티에이전트 구축 전략]({{< relref "/docs/essay-notes/08_EmergingTech/agentic-ai-mcp-multiagent" >}}) | AI 에이전트와 외부 도구의 연동 복잡도를 `M×N → M+N`으로 축소하는 MCP(JSON-RPC 2.0, Host-Client-Server, stdio vs Streamable HTTP, OAuth 2.1)와 A2A 멀티에이전트 아키텍처를 설계하고, MCP 7대 위협(Tool Poisoning·Rug Pull·Shadowing 등) 대응 전략을 논하라. |
| A | [인공지능기본법·데이터센터 특별법·지식재산권·SW영향평가]({{< relref "/docs/essay-notes/08_EmergingTech/ai-basic-law-cloud-ip-regulation" >}}) | 국내 AI·SW 핵심 법제(인공지능기본법 2026.1.22/7.21, 생성형 AI 이용자 보호 가이드라인, AI 데이터센터 산업 진흥 특별법 2027.3.10 시행 예정, IT 법규)와 지식재산권·SW 영향평가 제도를 통합하여 AI 산업 진흥과 규율의 균형 전략을 논하라. |
| A | [AI 위험관리 표준 통합 적용]({{< relref "/docs/essay-notes/08_EmergingTech/ai-risk-management-standards" >}}) | 인공지능기본법(2026.1.22 최초 / 2026.7.21 개정 통합본, 고영향 AI 10대 영역), EU AI Act(GPAI 10²⁵ FLOPs), 2026 AI 윤리원칙(3·7 vs 2020 3·10), ISO/IEC 42001(인증·HLS) vs NIST AI RMF(비인증)를 통합한 다층 AI 위험관리 거버넌스를 설계하라. |
| B | [자율주행·Physical AI 안전]({{< relref "/docs/essay-notes/08_EmergingTech/autonomous-physical-ai-safety" >}}) | 자율주행(SAE L0~L5)과 피지컬 AI(VLA·World Model)의 기술 구조를 설명하고, 3대 안전·보안 표준(ISO 26262 ASIL A~D, ISO 21448 SOTIF, ISO/SAE 21434·UN R155/R156) 및 Sim-to-Real Gap 해소 전략을 논하라. |
| C | [블록체인·Web3·CBDC]({{< relref "/docs/essay-notes/08_EmergingTech/blockchain-web3-cbdc" >}}) | 블록체인 트릴레마와 합의 알고리즘(PBFT/Raft)·확장성(Optimistic vs ZK-Rollup), Web3/DID(W3C VC·VP), 도매/소매 CBDC(프로젝트 한강)와 STO·스테이블코인 동향 및 스마트컨트랙트 보안 대책을 논하라. |
| B | [디지털트윈·스마트시티]({{< relref "/docs/essay-notes/08_EmergingTech/digital-twin-smart-city" >}}) | ETRI 디지털트윈 5단계 성숙도 모델(모사→관제→모의→연합→자율)을 기준으로 스마트시티 통합 아키텍처를 설계하고, 핵심 표준(CityGML·BIM/IFC·NGSI-LD)과 공간DB(R-Tree)·도시 데이터허브 상호운용 전략을 논하라. |
| B | [Edge·온디바이스 AI·AI 반도체]({{< relref "/docs/essay-notes/08_EmergingTech/edge-ondevice-ai-hardware" >}}) | AI 반도체(GPU·NPU·TPU·ASIC) 아키텍처 특성, 경량화 양자화(PTQ vs QAT, FP8/INT4), 추론 런타임(TensorRT·ONNX·ExecuTorch), 그리고 지연·보안·비용을 최적화하는 Edge-Cloud 분할 추론(Split Inference) 아키텍처를 설계하라. |
| A | [엔터프라이즈 RAG 구축 전략]({{< relref "/docs/essay-notes/08_EmergingTech/enterprise-rag-strategy" >}}) | 기업 내부 지식을 안전하고 정확하게 활용하기 위한 엔터프라이즈 RAG 아키텍처(청킹·HNSW/IVF 벡터DB·BM25+Vector RRF·리랭킹), 고급 패턴(GraphRAG·Agentic RAG·HyDE), ACL Pre- vs Post-filtering 보안 설계, RAGAS 정량 평가 체계를 종합 논하라. |
| C | [하이퍼오토메이션·다크팩토리]({{< relref "/docs/essay-notes/08_EmergingTech/hyperautomation-dark-factory" >}}) | RPA에서 AI 기반 하이퍼오토메이션(APA)으로의 진화와 제조 현장의 다크팩토리(무인 스마트공장)를 통합하여, ISA-95 계층 구조, AAS(자산관리쉘), OPC UA/TSN 기반의 자율 운영 아키텍처와 구축 쟁점을 논하라. |
| A | [LLM 경량화·서빙 최적화]({{< relref "/docs/essay-notes/08_EmergingTech/llm-serving-optimization" >}}) | LLM 가중치 양자화(GPTQ·AWQ·SmoothQuant·FP8)와 KV 캐시 압축(TurboQuant)을 명확히 구분하고, PagedAttention·FlashAttention-2/3·Continuous Batching·Disaggregated Prefill/Decode 기반의 고성능 LLM 서빙 아키텍처를 설계하라. |
| A | [공공 AI·클라우드 도입·조달]({{< relref "/docs/essay-notes/08_EmergingTech/public-ai-cloud-procurement" >}}) | 클라우드컴퓨팅법·CSAP(상/중/하 등급, 로그 1~2년)·SW진흥법·인공지능기본법(2026.7.21 조달 우대) 및 디지털서비스 전문계약제도를 통합 정리하고, 공공부문 초거대 AI·클라우드 도입·안전성 평가 및 대형 SW사업 전문평가 체계를 논하라. |
| C | [양자·뉴로모픽 컴퓨팅]({{< relref "/docs/essay-notes/08_EmergingTech/quantum-neuromorphic-computing" >}}) | 폰노이만 병목을 극복하는 차세대 비폰노이만 패러다임으로서 양자컴퓨팅(물리/논리 큐비트·QEC Surface Code·초전도/이온트랩/중성원자/광자 비교)과 뉴로모픽 컴퓨팅(SNN·STDP·Memristor·Loihi 2)의 원리·한계 및 융합 응용을 논하라. |
| B | [Transformer·MoE·멀티모달 AI]({{< relref "/docs/essay-notes/08_EmergingTech/transformer-moe-multimodal" >}}) | Transformer의 Self-Attention 수식과 `O(n²)` 한계 극복 기술(RoPE·GQA/MQA/MLA·FlashAttention), Sparse MoE(Top-K Gating·Capacity Factor·Aux Loss), 그리고 멀티모달 결합 구조(ViT·CLIP·Q-Former, Early vs Late Fusion)를 통합 설명하라. |
