---
title: "IBN·ZSM 자율 네트워크 운영"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "IBN", "ZSM", "자율네트워크", "폐루프자동화"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/05_Networks/zsm-ibn-autonomous-network", "/docs/subnotes/05_Networks/sdn-nfv-architecture"]
---

# IBN·ZSM 자율 네트워크 운영

> **출제 포인트**: ETSI GS ZSM 002, IETF RFC 9315(IBN), TM Forum 자율 네트워크(AN) L0~L5 성숙도 모델을 비교·통합하여, 대규모 멀티도메인 네트워크의 무인 폐루프(Closed-loop) 운영 아키텍처와 도입 쟁점을 논하라.

## 1. 답안 개요

**정의**: IBN(Intent-Based Networking, RFC 9315)은 관리자가 세부 장비 명령(How) 대신 원하는 비즈니스·서비스 결과(What)를 선언하면 시스템이 자동으로 정책 변환·적용·검증하는 패러다임이며, ZSM(Zero-touch network and Service Management, ETSI GS ZSM 002)은 사람의 개입 없이 E2E 서비스 수명주기를 폐루프로 자동화하는 표준 참조 아키텍처다.

**핵심 논지**: CLI 스크립트 기반 자동화는 복잡한 5G·멀티클라우드 환경의 변경 오류와 MTTR 증가를 해결하지 못하므로, **IBN(의도 추상화 인터페이스) + ZSM(도메인별·E2E 폐루프 실행 아키텍처) + TM Forum AN(L0~L5 성숙도 거버넌스)**의 3중 결합으로 점진적 자율화(L2→L4)를 추진해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 수동·스크립트 운영의 한계와 자율 네트워크(AN) 전환 필요성 | 0.4p |
| II. IBN 개념·동작 원리(RFC 9315) | Intent 생명주기(표현→변환→배포→보장→조치), 정책 기반 네트워킹(PBN) 비교 | 0.7p |
| III. ETSI GS ZSM 002 참조 아키텍처 | 관리 도메인(MD)·E2E 서비스 MD·통합 패브릭(Integration Fabric)·Closed-loop 구조 | 0.9p |
| IV. TM Forum AN L0~L5 및 도입 전략 | 단계별 성숙도 기준, 디지털트윈 검증·보안 쟁점 및 단계적 전환 로드맵 | 0.8p |
| V. 결론 | 자율 운영 성공 조건 및 기술사 제언 | 0.2p |

## 3. 핵심 도식

```text
[IBN(RFC 9315) + ETSI GS ZSM 002 통합 폐루프 아키텍처]

  [운영자 / BSS] ── "URLLC 슬라이스 지연 ≤ 10ms 유지" (Intent: What)
         │
         ▼
  ┌─────────────────────────────────────────────────────────────────────┐
  │  E2E Service Management Domain (ZSM 002)                            │
  │  [Intent 번역·분해] ──► [E2E 폐루프: 수집 → 분석 → 결정 → 실행]      │
  └──────────────────────────┬──────────────────────────────────────────┘
                             │  Integration Fabric (공통 이벤트/데이터 버스)
       ┌─────────────────────┼─────────────────────┐
       ▼                     ▼                     ▼
  ┌──────────┐         ┌──────────┐         ┌──────────┐
  │ RAN 도메인│         │ 전송 도메인│         │ 코어/클라우드│
  │ MD 폐루프 │         │ MD 폐루프 │         │ MD 폐루프 │
  │ (O1/E2)  │         │ (gNMI/P4)│         │ (K8s/API)│
  └────┬─────┘         └────┬─────┘         └────┬─────┘
       └──────────────► [네트워크 디지털트윈(NDT)] ◄── 사전 시뮬레이션/검증
                         (What-if 검증 후 실망 반영)
```

## 4. 상세 전개

### 4.1 핵심 표준 3축 비교 (RFC 9315 · ETSI GS ZSM 002 · TM Forum AN)

| 구분 | IETF RFC 9315 (IBN) | ETSI GS ZSM 002 | TM Forum AN (L0~L5) |
| :--- | :--- | :--- | :--- |
| **핵심 초점** | 선언적 의도(Intent) 개념·생명주기·용어 표준화 | 멀티도메인 E2E 자동화 참조 아키텍처 | 통신사 자율 네트워크 성숙도 평가 지표 |
| **핵심 요소** | Intent Fulfillment(배포) + Intent Assurance(지속 보장) | Management Domain(MD), E2E MD, Integration Fabric, Data Services | 실행·인식·분석·의사결정·의도 5대 지표 기반 등급 |
| **자동화 범위** | 단일/멀티 네트워크 정책 변환·검증 추상화 | RAN·Transport·Core·Cloud 간 계층적 폐루프 | L0(수동) → L5(완전 자율) 단계적 진화 로드맵 |
| **연계 기술** | YANG/JSON Intent 모델, LLM 기반 자연어 변환 | Microservices API, Pub/Sub 이벤트 버스, AI/ML | Open API, Closed-loop Blueprint, AN Value Framework |

### 4.2 TM Forum 자율 네트워크 성숙도 (L0~L5)

| 레벨 | 명칭 | 실행 | 인식/분석 | 의사결정/의도 | 실무 적용 수준 |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **L0** | Manual Management | 사람 | 사람 | 사람 | CLI 수동 설정 |
| **L1** | Assisted Management | 사람/시스템 | 사람 | 사람 | 스크립트·모니터링 대시보드 |
| **L2** | Partial Autonomous | 시스템 | 사람/시스템 | 사람 | 사전 정의된 정적 정책·룰 기반 자동복구 |
| **L3** | Conditional Autonomous | 시스템 | 시스템 | 사람/시스템 | 특정 시나리오 AI 폐루프(인간 승인/감독 하) |
| **L4** | High Autonomous | 시스템 | 시스템 | 시스템 | 복합 멀티도메인 의도 기반 자율 최적화 (목표선) |
| **L5** | Full Autonomous | 시스템 | 시스템 | 시스템 | 전 영역 무인 자기진화·자기치유 |

### 4.3 기존 정책 기반 네트워킹(PBN) vs IBN

- **PBN(Policy-Based Networking)**: `IF 조건 THEN 액션` 명령형 규칙 중심. 상황 변화·예외 조건마다 관리자가 규칙을 직접 추가해야 함.
- **IBN(Intent-Based Networking)**: 결과 상태(Desired State)만 선언. 시스템이 실시간 텔레메트리를 수집해 현재 상태와 의도 간 편차(Drift)를 자동 보정.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **의도 충돌(Intent Conflict)** | 다수 서비스·부서의 상충되는 Intent(비용 절감 vs 초저지연) 동시 입력 | Intent 중재 엔진(Priority/Utility 기반) 및 RBAC 권한 계층 도입 |
| **폐루프 연쇄 오동작(Oscillation)** | 자동 조치의 결과가 타 도메인 경보를 유발해 대규모 장애 확산 | **네트워크 디지털트윈(NDT)** 사전 시뮬레이션(Dry-run), Blast Radius 제한·Circuit Breaker 적용 |
| **레거시 장비 상호운용성** | SNMP/CLI 기반 노후 장비의 실시간 텔레메트리·API 미지원 | 프로토콜 어댑터/중재 계층 구축 및 신규 도입 시 gNMI/NETCONF·YANG 표준 의무화 |
| **자율 의사결정 책임 소재·감사** | AI 기반 자동 변경 실패 시 원인 규명(Explainability) 곤란 | 변경 전후 Snapshot/롤백 자동화, 의사결정 근거 로그 불변 보관 및 L3 Human-in-the-Loop 유지 |

## 6. 답안 차별화 포인트

- **2계층 폐루프(Domain vs E2E) 분리 설계**: 모든 이벤트를 중앙으로 모으는 병목을 피하기 위해, 장애 탐지·국소 복구는 **개별 도메인 MD(ms~s급)**가 처리하고 서비스 SLA 조정만 **E2E MD(분~시급)**로 올리는 계층적 구조를 명확히 구분한다.
- **NDT(Network Digital Twin) + Safe Rollback 통합**: RFC 9315의 Intent Assurance 실현을 위해 "실망 적용 전 NDT 가상 검증 → 카나리 반영 → 편차 발생 시 자동 롤백"으로 이어지는 안전장치를 강조한다.
- **현실적 목표 등급 제시**: L5 완전 자율은 현행 규제·책임 구조상 시기상조이므로, 현재 통신·엔터프라이즈의 현실적 목표를 **TM Forum L3~L4(조건부/고도 자율)**로 설정하고 SLA·MTTR 단축 지표를 제시한다.

## 7. 결론

IBN과 ZSM은 수동 운영의 복잡성과 휴먼 에러를 줄이고 멀티도메인 서비스 SLA를 지속적으로 보장하기 위한 필수 운영 패러다임이다. 조직은 RFC 9315 기반의 선언적 Intent 모델과 ETSI ZSM 002 폐루프 아키텍처를 결합하되, 네트워크 디지털트윈 사전 검증과 명확한 안전장치(Human-in-the-Loop·자동 롤백)를 전제로 TM Forum L2에서 L4로 단계적 전환을 추진해야 한다.

## 연계 서브노트

- [ZSM 및 IBN 기반 자율 네트워크]({{< relref "/docs/subnotes/05_Networks/zsm-ibn-autonomous-network" >}})
- [소프트웨어 정의 네트워크 SDN/NFV]({{< relref "/docs/subnotes/05_Networks/sdn-nfv-architecture" >}})
