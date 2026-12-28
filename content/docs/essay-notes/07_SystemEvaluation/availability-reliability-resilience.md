---
title: "가용성·신뢰성·회복탄력성"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "MTBF_MTTF_MTTR", "직렬병렬신뢰도", "RPO_RTO_MTD", "카오스엔지니어링"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/07_SystemEvaluation/system-availability", "/docs/subnotes/04_ComputerSystems/dr-strategy-availability", "/docs/subnotes/04_ComputerSystems/server-network-redundancy"]
---

# 가용성·신뢰성·회복탄력성

> **출제 포인트**: 가용성·신뢰성 핵심 공식(MTBF·MTTF·MTTR, 직렬/병렬 가용도), Nines별 연간 다운타임(99.9%~99.999%), 재해복구 지표(RPO/RTO/WRT/MTD)와 DR 4유형(Mirror/Hot/Warm/Cold), 카오스 엔지니어링 기반 회복탄력성 검증 체계를 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: 가용성은 요구 시점 정상 작동 확률, 신뢰성은 일정 기간 무고장 확률, 회복탄력성은 결함을 격리·흡수해 목표 시간(RTO)·손실(RPO) 내 신속 복구하는 역량이다.
- **핵심 논지**: `정량 수식 기반 SPOF 제거 → 업무별 DR 4유형·RPO/RTO/WRT/MTD 매핑 → 카오스 엔지니어링·절체 훈련`으로 실측 회복탄력성을 보장해야 한다.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | 24×365 무중단 요구, 예방(신뢰성)→신속 복구(회복탄력성) 전환 | 0.4p |
| II. 수식·Nines | `MTBF=MTTF+MTTR`, `A=MTTF/MTBF`, 직렬/병렬 예제, Nines 표 | 0.9p |
| III. DR 지표·4유형 | RPO/RTO/WRT/MTD 타임라인, Mirror/Hot/Warm/Cold 비교 | 0.9p |
| IV. 카오스·쟁점 | 가설 기반 장애 주입, CCF·스플릿브레인·서류상 DR 개선 | 0.6p |
| V. 결론 | BIA 기반 목표 가용성·MTTR 단축 제언 | 0.2p |

## 2. 핵심 도식

```text
정상백업 ◄─RPO─► [재해 T0] ◄─RTO─► [IT복구] ◄─WRT─► [업무재개]  (MTD ≥ RTO+WRT)
[직렬] A_s = A1×A2   |   [병렬] A_p = 1 − (1−A1)(1−A2)
```

## 3. 핵심 전개

### 3.1 핵심 공식 및 계산 예제

- **공식**: `MTBF=MTTF+MTTR`, `A=MTTF/(MTTF+MTTR)`, $R(t)=e^{-\lambda t}$ ($\lambda=1/\text{MTTF}$), 직렬 $\prod A_i$, 병렬 $1-\prod(1-A_i)$.
- **예제**: 웹 `0.99`, DB `0.995` → 직렬 `98.51%` / 웹만 2중화 `0.9999×0.995=99.49%`(DB 병목) / 둘 다 2중화 `99.988%`(연 1.1h 중단).

### 3.2 Nines 다운타임 · DR 4유형 · 카오스 엔지니어링

| 등급 | 연 다운타임 | DR 유형 | RPO / RTO | 복제·비용 |
| :---: | :---: | :--- | :---: | :--- |
| **99%** | 87.6h | **Cold** | 수일 / 수일~수주 | 오프라인·하 |
| **99.9%** | 8.76h | **Warm** | 수시간 / 수시간~1일 | 주기 백업·중 |
| **99.99%** | 52.56m | **Hot** | 수초~분 / 수분~수시간 | Standby·상 |
| **99.999%** | **5.26m** | **Mirror** | **≈0 / 수초~수분** | Active-Active 동기·최상 |

- **카오스 엔지니어링**: 정상 가설 수립 → 통제 장애 주입(종료·지연·절체) → 자동 복구 검증 → 폭발 반경 확대(킬스위치 필수).

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **공통 원인 장애(CCF)** | 동일 전력·Rack·리전 공유로 동시 마비 | 멀티 AZ/리전·이중 ISP·카나리 배포 |
| **서류상 DR·MTBF 과투자** | 절체 훈련 부재, HW 예방만으론 비용 폭증 | 연 2회 실절체 훈련 + **MTTR 단축**(오토힐링) |
| **스플릿 브레인** | 망 단절 시 양측 Active 승격·데이터 충돌 | **Quorum(홀수/Witness)** + STONITH 적용 |

## 5. 차별화 및 결론

- **차별화**: ① `MTTR→0` 단축이 MTTF 10배 향상보다 경제적임을 수식 논증 ② `MTD ≥ RTO+WRT`에 업무 검증(WRT) 명시 ③ 직렬 병목 계산(웹만 2중화해도 DB 99.5% 종속) 제시.
- **결론**: 수식 기반 SPOF 제거, BIA별 DR 4유형, 실전 절체·카오스 훈련으로 99.99%+ 회복탄력성을 보장해야 한다.

## 연계 서브노트

- [소프트웨어 신뢰성 및 가동율 평가]({{< relref "/docs/subnotes/07_SystemEvaluation/system-availability" >}})
- [재해복구 전략과 고가용성 목표지표 (DR Strategy, RTO/RPO, Five Nines)]({{< relref "/docs/subnotes/04_ComputerSystems/dr-strategy-availability" >}})
- [서버·네트워크 이중화 실무 (L4/SW/공공망 사례)]({{< relref "/docs/subnotes/04_ComputerSystems/server-network-redundancy" >}})
