---
title: "SW 비용산정·공수·용량계획"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "기능점수", "COCOMO", "SW대가산정", "용량산정"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/02_SoftwareEngineering/sw-cost-estimation", "/docs/subnotes/02_SoftwareEngineering/agile-estimation", "/docs/subnotes/02_SoftwareEngineering/hw-capacity-planning"]
---

# SW 비용산정·공수·용량계획

> **출제 포인트**: 기능점수(ISO/IEC 20926)·2025 SW사업 대가산정 가이드·COCOMO II·애자일 추정(PERT 포함)을 비교하고, Little의 법칙 기반 H/W 용량산정까지 연계한 적정 사업 규모 산정 체계를 제시하라.

## 1. 답안 개요

**정의**: SW 비용산정과 용량계획은 요구사항 단계에서 개발 규모(FP·Story Point·LOC)와 투입 공수·비용을 객관적으로 추정하고, 예상 트래픽·동시사용자 기반으로 적정 CPU·메모리·스토리지 인프라 용량을 산출하는 기획·예산 공학 체계이다.

**핵심 논지**: 주관적 투입인력(M/M) 감이나 과소·과대 사이징은 사업 실패와 예산 낭비로 이어지므로 `ISO/IEC 20926 FP(간이/정규법) + SW사업 대가산정 가이드(2025 AI·DevOps 유형) + COCOMO II/PERT 교차검증 + Little의 법칙 연계 HW 용량계획`으로 정량적 근거를 확보해야 한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | SW 비용산정·용량계획의 중요성, 불확실성 원뿔(Cone of Uncertainty) | 0.4p |
| II. FP·SW사업 대가산정(2025)·비교 | ISO/IEC 20926(5요소), 간이법 vs 정규법, LOC/COCOMO II/델파이 비교 | 0.8p |
| III. 애자일 추정·PERT·HW 용량산정 | Planning Poker/SP, PERT 공식, Little의 법칙·동시사용자·안전계수 | 0.9p |
| IV. 쟁점·개선방안 | 측정 편차(CFPS), AI/SaaS 토큰 비용, 클라우드 탄력 사이징 및 KPI | 0.7p |
| V. 결론 | 제값 받기와 적정 인프라 효율화를 결합한 정량 산정 제언 | 0.2p |

## 3. 핵심 도식

```text
[요구사항 / RFP] ──┬──▶ [SW 규모·비용 산정]
                   │     • 초기/예산: FP 간이법(평균 가중치) · 전문가/델파이
                   │     • 상세/정산: FP 정규법(ILF·EIF·EI·EO·EQ × 복잡도)
                   │     • 교차검증:  COCOMO II(E = A × Size^E × ΠEM) · PERT
                   │     • 애자일:    Story Point · Velocity (하이브리드 계약)
                   │     • AI·DevOps: 2025 SW사업 대가산정 가이드(4유형·토큰/인프라)
                   │
                   └──▶ [HW / 클라우드 용량 산정 (ITA 기반)]
                         목표 TPS · 응답시간 ─▶ Little의 법칙 (L = λ × W)
                         ─▶ Peak 계수·목표 사용률(60~70%)·HA/DR 이중화
                         ─▶ CPU(TPM-C/SPEC) · Memory · Storage · Network
```

## 4. 상세 전개

### 4.1 SW 규모·비용 산정 기법 비교

| 기법 | 측정 기준·단위 | 장점 | 한계·적용 시점 |
| :--- | :--- | :--- | :--- |
| **FP (ISO/IEC 20926)** | 사용자 관점 5요소 (**ILF·EIF·EI·EO·EQ**) | 언어 독립적, 요구단계 산정 가능 | 측정자 간 편차 → **CFPS 인증** 검증 필요 |
| **LOC** | 소스코드 라인 수 | 단순·직관적 | 언어 의존적, 구현 전 예측 어려움 |
| **COCOMO II** | 규모(KSLOC/FP) × 노력승수(EM)·규모지수 | 조직 숙련도·신뢰성·플랫폼 보정 | 과거 실측 보정 데이터(캘리브레이션) 필수 |
| **Planning Poker / SP** | 상대적 복잡도(피보나치 수열) | 애자일 팀 합의·불확실성 수용 | 팀 간 SP 절대 비교 불가 (Velocity 기반) |

- **FP 간이법 vs 정규법**:
  - **간이법**: 상세 요구사항 미확정(예산 편성·발주 전) 시 평균 복잡도 가중치로 신속 산정 (`개발원가 = 총FP × FP단가 × 보정계수`).
  - **정규법**: 설계·상세요구 확정 후 각 기능의 복잡도(낮음/보통/높음)를 정밀 판정해 정산·과업변경 검증.
- **2025 SW사업 대가산정 가이드(AI·DevOps 반영)**: **SaaS형 AI / 온프레미스 AI / AI 기능 내재화 / AI 솔루션 커스터마이징** 유형별 비용 분리(AI 이용료·토큰/API, GPU 인프라, 파인튜닝·RAG 개발비, MLOps/DevOps 지속운영비).
- **PERT 3점 추정 공식**:
  - 기대치: $E = \frac{O + 4M + P}{6}$, 표준편차: $\sigma = \frac{P - O}{6}$ *(O=낙관, M=최빈, P=비관)*.

### 4.2 HW 용량산정 핵심 수식 (성능 법칙 연계)

- **Little의 법칙**: $L = \lambda \times W$ (시스템 내 평균 동시 요청 수 $L$ = 도착률 $\lambda$ × 평균 체류시간 $W$).
- **실무 산정 흐름**: 일/월 트래픽 → **피크 집중률(Peak Factor)** 반영 최대 TPS → 목표 CPU 사용률(`60~70%`) 역산 → 안전계수·성장률·이중화(Active-Active/DR) 가산 *(상세 성능·대기행렬 모델은 `07_SystemEvaluation` 성능 법칙 영역과 연계)*.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **FP 측정자 간 20~30% 편차·분쟁** | 기능 경계·복잡도 해석 불일치 | **IFPUG CFPS 인증 전문가** 참여, 발주·수급자 독립 교차검증(차이 ±15% 이내) |
| **애자일·반복개발과 FP 고정계약 충돌** | 스프린트별 변경이 잦은데 초기 FP 확정 강제 | 초기 에픽 단위 FP + 스프린트별 **완성 FP 누적·우선순위 교체(Swap)** 하이브리드 계약 |
| **AI·LLM 프로젝트 비용 폭주(추론 토큰)** | 개발비 중심 예산으로 운영 GPU·API 비용 누락 | **2025 SW사업 대가산정 가이드** 기반 개발비(CapEx)와 토큰/GPU 운영비(OpEx) 분리 편성 |
| **온프레미스 식 과다 HW 사이징** | 연중 최대 피크 기준 100% 고정 구매 | 클라우드 **오토스케일링·예약+온디맨드 혼합**, 부하시험 실측 기반 Right-Sizing(FinOps) |
| **용량산정 공식에 I/O·네트워크 병목 누락** | CPU 벤치마크 수치만 단순 대입 | 디스크 IOPS·메모리 대역폭·DB 커넥션·외부 API 지연을 포함한 **병목 계층별 PoC/BMT** |

## 6. 답안 차별화 포인트

- **표준·공식 권고**: **ISO/IEC 20926(FP 5요소·간이/정규법)**, **SW사업 대가산정 가이드(2025 AI·DevOps 개정)**, **COCOMO II**, **PERT 3점 추정 공식 $(O+4M+P)/6$** 을 정확한 수식과 함께 제시한다.
- **일반적 실무 패턴**: 단일 기법 맹신을 피하고 `하향식(델파이/간이 FP) → 상향식(WBS/정규 FP) + COCOMO II` **교차검증(오차 15% 기준)** 으로 추정 신뢰도를 확보한다.
- **답안 제언**: SW 비용산정과 HW 용량산정을 별개 업무로 분리하지 않고, **Little의 법칙($L = \lambda W$) 및 목표 TPS/응답시간** 으로 기능 규모와 인프라·AI 추론 비용을 동시 검증(TCO 관점)할 것을 제언한다.

## 7. 결론

SW 비용산정과 용량계획은 예산 삭감 협상 도구가 아니라 프로젝트의 품질·성능·공정성을 지키는 공학적 기준선이다. ISO/IEC 20926 기반 FP와 2025 AI·DevOps 대가산정 기준, 애자일·PERT 추정 및 Little의 법칙 기반 실측 용량산정을 결합하여 예측 가능하고 지속 가능한 IT 투자 체계를 완성해야 한다.

## 연계 서브노트

- [기능점수(FP) 및 소프트웨어 비용 산정방법]({{< relref "/docs/subnotes/02_SoftwareEngineering/sw-cost-estimation" >}})
- [애자일 규모/일정 산정 기법]({{< relref "/docs/subnotes/02_SoftwareEngineering/agile-estimation" >}})
- [ITA 기반 H/W 용량산정]({{< relref "/docs/subnotes/02_SoftwareEngineering/hw-capacity-planning" >}})
