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

## 1. 개요 및 3페이지 목차

- **정의**: 이음5G(4.7·28GHz)에 **5GC SBA** 슬라이싱(`S-NSSAI`·`5QI`)과 **Open RAN**(7.2x·RIC)을 결합한 산업망 아키텍처.
- **핵심 논지**: `4.7/28GHz 배분 → S-NSSAI·5QI SLA → Open RAN(7.2x·RIC)` 3축 통합 설계가 ROI의 핵심.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | Wi-Fi 한계·OT 보안, 이음5G·SBA·Open RAN 가치 | 0.4p |
| II. 이음5G·슬라이싱 | 4.7 vs 28GHz, SBA NF, S-NSSAI·5QI 매핑 | 0.8p |
| III. Open RAN·RIC | O-RU/DU/CU(7.2x), A1/O1/O2/E2, RIC | 0.9p |
| IV. Rel-18/19·쟁점 | RedCap·AI·NTN·ISAC, IOT·동기·보안 개선 | 0.7p |
| V. 결론 | 산업 맞춤형 단계적 전환 로드맵 | 0.2p |

## 2. 핵심 도식

```text
[UE]─O-RU─(7.2x)─O-DU─(F1)─O-CU─(N2/N3)─▶[5GC SBA: NRF·NSSF·AMF·SMF]─(N4)─▶[로컬 UPF·MEC]
                   │(E2)                                                     ├ eMBB(SST1,5QI 6/9)
            [Near-RT RIC(xApp)]◀(A1)─[SMO/Non-RT RIC(rApp)·O1/O2]           ├ URLLC(SST2,5QI 82/83)
                                                                             └ mMTC(SST3,5QI 79)
```

## 3. 핵심 전개

### 3.1 이음5G 주파수·SBA 슬라이싱·5QI

- **주파수**: `4.7GHz`(100MHz, 커버리지·AGV) vs `28GHz`(600MHz, 초고속 AR). 구축 Type 1(자체)/2(기지국·UPF 온프레미스)/3(코어 공유).
- **SBA·S-NSSAI**: AMF·SMF·UPF·NRF·NSSF(HTTP/2 REST). `S-NSSAI=SST(1 eMBB, 2 URLLC, 3 MIoT)+SD`.
- **5QI**: eMBB(`6/9`, 300ms) / URLLC(`82/83`, **PDB 10ms·PER 10⁻⁴**) / mMTC(`79`, 50ms).

### 3.2 Open RAN 인터페이스 및 Rel-18/19

| 인터페이스 | 구간 | 핵심 역할 |
| :--- | :--- | :--- |
| **FH(7.2x)** | O-RU↔O-DU | Lower-PHY만 O-RU 유지, 대역폭·저가화 절충(eCPRI·PTP) |
| **E2 / A1** | RIC↔DU·CU / RIC간 | E2: 10ms~1s xApp 제어 / A1: >1s 정책·ML(rApp) |
| **O1 / O2** | SMO↔RAN / O-Cloud | O1: FCAPS(NETCONF/YANG) / O2: CNF 자원 관리 |

- **5G-Advanced**: Rel-18(**RedCap**·AI Air Interface·**NTN**) → Rel-19(eRedCap·**ISAC**).

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **멀티벤더 IOT** | FH 7.2x 해석 차이·책임 모호 | **OTIC** 시험 의무화, SI SLA·xApp 충돌방지 |
| **28GHz·PTP 오차** | mmWave 손실·±1.5µs 동기 오차 | 4.7GHz+28GHz CA, IEEE 1588v2·SyncE 이중화 |
| **슬라이스·RIC 보안** | O-Cloud DoS·E2/A1 변조 | UPF/CNF 격리, mTLS·OAuth 2.0 제로트러스트 |

## 5. 차별화 및 결론

- **차별화**: ① `S-NSSAI+5QI 82/83(10ms, 10⁻⁴)` 정량 SLA와 로컬 UPF 연계 ② 공장용 **UL-Heavy TDD 슬롯** 최적화 ③ OTIC+SMO 폐루프·xApp 충돌방지 제시.
- **결론**: 하이브리드 전파·UL-Heavy TDD·5QI SLA·OTIC 검증 선행 후 Rel-18/19로 단계 전환해야 한다.

## 연계 서브노트

- [5G 특화망 (이음 5G)]({{< relref "/docs/subnotes/05_Networks/5g-private-network" >}})
- [5G/6G 이동통신 아키텍처]({{< relref "/docs/subnotes/05_Networks/cellular-slicing-sba" >}})
- [Open RAN (개방형 무선 접속망)]({{< relref "/docs/subnotes/05_Networks/open-ran-architecture" >}})
