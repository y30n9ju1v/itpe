---
title: "5G 특화망·슬라이싱·Open RAN"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "이음5G", "네트워크슬라이싱", "5GC_SBA", "OpenRAN"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/05_Networks/5g-private-network", "/docs/subnotes/05_Networks/cellular-slicing-sba", "/docs/subnotes/05_Networks/open-ran-architecture"]
---

# 5G 특화망·슬라이싱·Open RAN

> **출제 포인트**: 이음5G(4.7GHz·28GHz)와 5GC SBA 기반 네트워크 슬라이싱(S-NSSAI·5QI), Open RAN(Option 7.2x·RIC)을 결합한 엔터프라이즈 전용망 아키텍처를 설계하고, 3GPP Rel-18/19 진화 방향 및 상호운용 쟁점을 논하라.

## 1. 답안 개요

**정의**: 5G 특화망(이음5G)은 특정 구역(공장·병원·항만)에 비통신 사업자가 전용 주파수(4.7GHz·28GHz)로 구축하는 사설 5G망이며, 서비스 기반 5GC(SBA)의 논리적 네트워크 슬라이싱(S-NSSAI·5QI)과 개방형 무선접속망(Open RAN)을 결합해 초저지연·초연결·보안 격리를 동시에 달성하는 차세대 산업 네트워크 아키텍처다.

**핵심 논지**: 이음5G의 실질적 ROI는 단독 기지국 구축이 아니라, ① 구역 특성별 4.7/28GHz 주파수 배분, ② S-NSSAI·5QI 기반 SLA 차등 보장(eMBB·URLLC·mMTC), ③ Open RAN(Option 7.2x + SMO/RIC)을 통한 벤더 종속 탈피 및 지능형 무선 최적화의 3축 통합 설계에 달려 있다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 이음5G 도입 배경(Wi-Fi 한계·OT 보안), SBA·슬라이싱·Open RAN 연계 가치 | 0.4p |
| II. 이음5G 주파수·5GC SBA 및 슬라이싱 구조 | 4.7GHz vs 28GHz 특성, AMF/SMF/UPF/NRF/NSSF 역할, S-NSSAI(SST+SD)와 5QI QoS 매핑 | 0.8p |
| III. Open RAN 아키텍처 및 RIC 제어 구조 | O-RU/O-DU/O-CU 기능분할(Option 7.2x), A1·O1(SMO)·O2·E2 인터페이스, Near-RT/Non-RT RIC(xApp/rApp) | 0.9p |
| IV. 3GPP Rel-18/19 진화 및 구축 쟁점 | 5G-Advanced(RedCap·AI/ML Air Interface·NTN), 상호운용성·보안·TCO 개선방안 | 0.7p |
| V. 결론 | 산업 맞춤형 단계적 전환 전략 및 기술사 제언 | 0.2p |

## 3. 핵심 도식

```text
[이음5G·SBA 슬라이싱·Open RAN 통합 아키텍처]

  단말(UE)      O-RU (RF) ──(Open FH 7.2x)── O-DU (RLC/MAC/High-PHY) ──(F1)── O-CU (RRC/SDAP/PDCP)
  (AGV·센서)                                          │                              │
                                               (E2 제어/수집)                 (N2/N3 기준점)
                                                      ▼                              ▼
                                    ┌──────────────────────────┐    ┌────────────────────────────────┐
                                    │   Near-RT RIC (10ms~1s)  │    │      5GC SBA (HTTP/2·JSON)     │
                                    │       xApp (간섭/RB제어)  │    │  [NRF] [NSSF] [AMF] [SMF] [PCF]│
                                    └───────────▲──────────────┘    └───────────────┬────────────────┘
                                                │ A1(정책/ML모델)                     │ N4(PFCP)
                                    ┌───────────┴──────────────┐                    ▼
                                    │ SMO / Non-RT RIC (>1s)   │    ┌────────────────────────────────┐
                                    │   rApp (최적화) · O1/O2   │    │  UPF (로컬 브레이크아웃·MEC)     │
                                    └──────────────────────────┘    └───────┬────────┬────────┬──────┘
                                                                        eMBB(1)  URLLC(2)  mMTC(3)
                                                                       [SST=1]  [SST=2]   [SST=3]
```

## 4. 상세 전개

### 4.1 이음5G 주파수 대역 및 구축 유형

| 구분 | 4.7GHz 대역 (Sub-6) | 28GHz 대역 (mmWave) |
| :--- | :--- | :--- |
| **대역폭 / 할당** | 100MHz 폭 (4.72~4.82GHz) | 600MHz 폭 (28.9~29.5GHz) |
| **전파 특성** | 회절성·커버리지 우수, Indoor/Outdoor 균형 | 직진성 강함, 차폐 취약, 초고속·초저지연 |
| **대표 활용** | 스마트팩토리 제어, 물류창고 AGV, 항만 관제 | AR/VR 원격정비, 4K/8K 영상분석, 초고밀도 핫스팟 |
| **구축 옵션** | Type 1(전면 자체 구축) / Type 2(기지국·UPF 온프레미스, 제어면 이통사 연동) / Type 3(이통사 코어 공유) | 좌동 (고밀도 스몰셀 설계 필수) |

### 4.2 5GC SBA 핵심 NF 및 슬라이싱·5QI 매핑

- **핵심 NF (Service-Based Architecture, HTTP/2 + REST/JSON)**:
  - **AMF**(접속·이동성 관리), **SMF**(세션·IP·UPF 제어, N4 PFCP), **UPF**(사용자 평면 패킷 포워딩·로컬 브레이크아웃), **NRF**(NF 등록·탐색), **NSSF**(S-NSSAI 기반 슬라이스 선택), **PCF**(QoS·과금 정책), **AUSF/UDM**(인증·가입자 정보).
- **S-NSSAI 구조**: `S-NSSAI = SST (8 bit) + SD (24 bit, 선택)`
  - 표준 **SST(Slice/Service Type)**: `1` = eMBB, `2` = URLLC, `3` = MIoT(mMTC), `4` = V2X, `5` = HMTC. **SD(Slice Differentiator)**로 동일 SST 내 고객사·공정별 격리.

| 슬라이스 (SST) | 5QI 예시 | Resource Type | PDB (지연 예산) | PER (패킷 오류율) | 주요 적용 서비스 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **eMBB (SST=1)** | 6 / 9 | Non-GBR | 300ms | 10⁻⁶ | 대용량 CCTV, 도면·영상 전송 |
| **URLLC (SST=2)** | 82 / 83 | Delay-Critical GBR | 10ms | 10⁻⁴ | 로봇 팔 제어, 협동 AGV 긴급정지 |
| **mMTC (SST=3)** | 79 | Non-GBR | 50ms | 10⁻² | 대량 설비 진동·온도 센서 수집 |

### 4.3 Open RAN 기능분할(Option 7.2x) 및 인터페이스

| 인터페이스 | 연결 구간 | 핵심 역할·프로토콜 |
| :--- | :--- | :--- |
| **Open FH (7.2x)** | O-RU ↔ O-DU | Lower-PHY(FFT/iFFT·Beamforming)만 O-RU에 유지, 프론트홀 대역폭과 RU 저가화 절충 (eCPRI·PTP 동기) |
| **E2** | Near-RT RIC ↔ O-DU/O-CU | 10ms~1s 준실시간 텔레메트리 수집 및 RB/스케줄링·핸드오버 제어 (xApp 구동) |
| **A1** | Non-RT RIC ↔ Near-RT RIC | 1s 이상 비실시간 정책, 의도(Intent), AI/ML 모델 학습·배포 (rApp 구동) |
| **O1** | SMO ↔ O-RU/O-DU/O-CU/RIC | FCAPS 관리, NETCONF/YANG 기반 설정·성능·장애 수집 |
| **O2** | SMO ↔ O-Cloud | 클라우드 인프라(컨테이너/베어메탈) 자원 관리 및 CNF 수명주기 오케스트레이션 |

### 4.4 3GPP Rel-18 / Rel-19 (5G-Advanced) 진화 요소

- **Rel-18**: **RedCap(Reduced Capability)** 저전력 산업단말 확대, **AI/ML Air Interface**(CSI 피드백·빔 관리), **NTN(비지상망)** 고도화, XR·에너지 절감(Network Energy Saving).
- **Rel-19**: **eRedCap**(추가 저비용화), **AI/ML 이동성·포지셔닝** 상용화, **Integrated Sensing & Communication(ISAC)** 기반 감지-통신 융합, 6G 교량 기술 정립.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **멀티벤더 상호운용성(IOT) 결여** | O-RU/O-DU 간 FH 7.2x 프로파일 해석 차이, 통합 시 성능 저하 | O-RAN ALLIANCE 적합성 시험(OTIC) 의무화, 시스템 통합자(SI) 책임 경계·SLA 명문화 |
| **28GHz 커버리지·간섭 한계** | 직진성·장애물 손실 및 인접 셀/특화망 간 간섭 | 4.7GHz 제어면(Anchor) + 28GHz 사용자면 결합(EN-DC/CA), 빔포밍 및 인접 구역 출력·동기(TDD) 조정 |
| **프론트홀 시간 동기화(PTP) 실패** | eCPRI 기반 7.2x 분할 시 µs급 위상 오차(±1.5µs) 발생 | IEEE 1588v2(G.8275.1) Grandmaster 이중화, GNSS 음영지역용 SyncE·원자시계 백업 적용 |
| **슬라이스 간 자원 침해·보안 위협** | 공유 O-Cloud/전송망 환경에서 DoS 전파 및 E2/A1 변조 | UPF/CNF 물리·논리 격리, mTLS·OAuth 2.0 기반 SBA/RIC 인증, Zero Trust 마이크로 세그멘테이션 |

## 6. 답안 차별화 포인트

- **5QI 기반 정량 SLA 설계**: 단순 "초저지연·초고속" 서술 대신 `S-NSSAI = SST+SD`와 `5QI 82/83(PDB 10ms, PER 10⁻⁴)` 수치를 제시하고 UPF 로컬 브레이크아웃과 연결해 실무 설계 역량을 입증한다.
- **TDD 업링크 비율(UL/DL Slot Pattern) 최적화**: 스마트팩토리 CCTV·원격제어는 기존 상용망(DL 7:UL 3)과 달리 **업링크 트래픽 집중(UL-Heavy)** 특성을 가지므로, 특화망 전용 TDD 프레임 패턴 재설계를 핵심 차별점으로 제안한다.
- **3GPP Rel-18/19 및 xApp/rApp 운영 거버넌스**: 오픈 인터페이스 도입에 따른 "책임 소재 모호성" 해결을 위해 **OTIC 인증 + SMO 기반 폐루프(Closed-loop) 장애 격리 + xApp 충돌 방지(Conflict Mitigation)** 체계를 제시한다.

## 7. 결론

이음5G·네트워크 슬라이싱·Open RAN의 결합은 산업 현장에 전용 주파수 기반의 격리된 초저지연 통신과 벤더 중립적 소프트웨어 운영 체계를 동시에 제공한다. 구축 시에는 4.7/28GHz 하이브리드 전파 설계, UL-Heavy TDD 최적화, 5QI 정량 SLA 및 OTIC 상호운용 검증을 선행하고, 3GPP Rel-18/19(RedCap·AI/ML) 진화에 맞춘 단계적 전환 로드맵을 수립해야 한다.

## 연계 서브노트

- [5G 특화망 (이음 5G)]({{< relref "/docs/subnotes/05_Networks/5g-private-network" >}})
- [5G/6G 이동통신 아키텍처]({{< relref "/docs/subnotes/05_Networks/cellular-slicing-sba" >}})
- [Open RAN (개방형 무선 접속망)]({{< relref "/docs/subnotes/05_Networks/open-ran-architecture" >}})
