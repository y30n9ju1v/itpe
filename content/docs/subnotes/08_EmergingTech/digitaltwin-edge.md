---
title: "메타버스 및 IoT 디지털 트윈"
date: 2026-07-11T11:24:18+09:00
tags: ["최신기술", "IoT", "디지털트윈", "엣지컴퓨팅", "MEC", "CPS", "스마트팩토리", "서브노트"]
draft: false
past_exam_refs: ["PEIM 139회·PECS 135회·PECS 137회 (intelligent-edge-computing)", "PECS 137회 (opc-ua)"]
core_topic_refs: ["mgmt/topic16-1"]
source_status: "기출+핵토 통합"
priority: "B"
verified_at: "2026-12-13"
weight: 2
---

# [B] 메타버스 및 IoT 디지털 트윈 서브노트

> **두음 머리에 박기 🧠**
> - **물·가·연** (디지털 트윈 구현 3대 핵심 모델 요소: 현실의 **물**리 실체, 가상의 **가**상 모델, 실시간 동기화 **연**결성)
> - **실·삼·시·양·데** (디지털트윈 5대 특징: **실**시간동기화, **3**D시각화(BIM/GIS), **시**뮬레이션·예측, **양**방향 상호작용, **데**이터통합)
> - **디·에·클** (엣지 컴퓨팅 계층 구조: **단**말 Device ➔ **엣**지 노드 Edge ➔ **클**라우드 Cloud)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **디지털 트윈 (Digital Twin), CPS (Cyber Physical System) 및 엣지 컴퓨팅 (Edge Computing)** |
| **정의** | 실시간 데이터로 물리 자산을 가상 공간에 대칭 재현하는 **디지털 트윈(CPS)**과, 데이터 발생지(Edge) 인근에서 분산 연산을 수행해 극저지연을 보장하는 **엣지 컴퓨팅** 기술이다. |
| **키워드** | 물·가·연, CPS 루프(Actuator 제어), BIM/GIS·What-if 시뮬레이션, 스마트시티, MEC/Edge Gateway, URLLC |
| **개념도** | **[ 디지털 트윈 및 엣지 컴퓨팅 융합 피드백 제어 루프 ]**<br>`[ 물리적 공장 (실제 기기) ] ── 1. 센서 데이터 발생 (초당 수만 건) ──➔ [ 엣지 게이트웨이 (Edge Node) ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;`▲&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│ (실시간 정제 및 필터링)`<br>&nbsp;&nbsp;&nbsp;&nbsp;`│ 4. 정밀 제어 명령 피드백 (Actuator) &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼ 2. 가공된 핵심 로그 전송`<br>`[ 오동작 자동 제어 실행 ] ◀── 3. 가상 시뮬레이션 최적 값 도출 ── [ 디지털 트윈 (가상 가시화 / CPS) ]` |
| **구성요소** | 1. **디지털트윈 5대 특징(실·삼·시·양·데)**: 실시간동기화·3D시각화(BIM/GIS)·What-if 시뮬레이션·양방향제어·데이터통합<br>2. **CPS**: 현실정보수집(Sensor) → 사이버분석(Control) → 물리장치 직접제어(Actuator) 순환계 (스마트팩토리·스마트시티 적용)<br>3. **MEC**: 기지국(UPF) 인근 무선엣지망 컴퓨팅 → 백홀부하 없이 5G URLLC 극저지연 제공<br>4. **Edge Gateway**: 이종 산업센서(Modbus/CAN 등) 프로토콜 변환 + 데이터 1차요약 |
| **비교** | **클라우드 컴퓨팅**<br>- 아키텍처: 중앙집중형 하이퍼스케일러 데이터센터 집약구조<br>- 네트워크/지연: 백홀 대역폭소모 큼 / 수십~수백ms<br>- 최적용도: 빅데이터 배치분석, AI 전체모델학습, 전사ERP<br><br>**엣지 컴퓨팅**<br>- 아키텍처: 단말인근 분산 마이크로데이터센터+게이트웨이<br>- 네트워크/지연: 현지소화로 대역폭절감 / 1~10ms 극저지연<br>- 최적용도: 자율주행 충돌방지제어, 스마트공장 오동작 긴급차단 |
| **차별화** | **엣지-클라우드 협력 거버넌스 전략**<br>1. **[일반적 실무 패턴] 하이브리드 데이터 파이프라인**: 초당GB급 원시데이터 전량전송 시 회선비용폭증 → 엣지에서 정상패킷 폐기, 이상치·트렌드통계만 10분주기 전송<br>2. **[일반적 실무 패턴] MEC·5G URLLC 실시간제어**: AGV 정밀관제 → 5G 기지국직속 MEC서버 배포 → 패킷지연 5ms이하<br>3. **[표준·공식 권고] 엣지 보안 취약점 보완**: 분산단말 해킹위험 → TPM/TEE 보안칩셋 탑재 + TLS v1.3 상호인증 |
