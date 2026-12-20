---
title: "SDN·NFV 기반 네트워크 전환"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "SDN_NFV", "OpenFlow_gNMI_P4", "VNF_CNF", "SFC_NSH"]
draft: false
priority: "B"
source_subnotes: ["/docs/subnotes/05_Networks/sdn-nfv-architecture", "/docs/subnotes/05_Networks/vxlan-network-virtualization"]
---

# SDN·NFV 기반 네트워크 전환

> **출제 포인트**: SDN 제어·데이터 평면 분리(OpenFlow/NETCONF/RESTCONF/gNMI/P4)와 NFV MANO(NFVO/VNFM/VIM), VNF에서 CNF로의 진화, VXLAN 오버레이 및 NSH(RFC 8300) 기반 SFC(서비스 기능 체이닝) 구조를 종합적으로 논하라.

## 1. 답안 개요

**정의**: SDN(Software-Defined Networking)은 네트워크의 제어 평면(Control Plane)과 데이터 평면(Data Plane)을 분리해 중앙 집중적 프로그래밍을 가능케 하는 기술이며, NFV(Network Functions Virtualization)는 전용 하드웨어 장비(방화벽·LB·DPI 등)를 범용 서버 위 가상화(VNF) 또는 컨테이너(CNF) 소프트웨어로 전환하는 아키텍처다.

**핵심 논지**: SDN·NFV의 성공적 전환은 단순 장비 가상화가 아니라, **① 사우스바운드 개방형 제어(NETCONF/gNMI/P4), ② MANO 기반 수명주기 자동화 및 VNF→CNF 클라우드 네이티브 전환, ③ VXLAN·NSH(RFC 8300) 기반 유연한 서비스 기능 체이닝(SFC)**의 유기적 결합으로 CAPEX/OPEX를 동시에 낮추는 데 있다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 전용 어플라이언스 한계(벤더 종속·정적 트래픽 경로)와 SDN/NFV 전환 배경 | 0.4p |
| II. SDN 구조 및 사우스바운드 프로토콜 비교 | Application/Control/Data Plane, OpenFlow vs NETCONF/RESTCONF vs gNMI vs P4 | 0.8p |
| III. NFV MANO 및 VNF vs CNF 진화 | NFVO/VNFM/VIM 역할, VNF·CNF 성능/탄력성 비교, DPDK/SR-IOV 가속 | 0.8p |
| IV. VXLAN 오버레이·NSH SFC 및 전환 쟁점 | VXLAN(24bit VNI, 1,677만개), NSH(RFC 8300) SFC 흐름, 장애 격리·보안 쟁점 | 0.8p |
| V. 결론 | 단계적 전환 로드맵 및 기술사 제언 | 0.2p |

## 3. 핵심 도식

```text
[SDN · NFV MANO · VXLAN · NSH 기반 SFC 통합 아키텍처]

  ┌─────────────────────────────────────────┐     ┌──────────────────────────────┐
  │  SDN Application (트래픽엔지니어링·보안) │     │      NFV MANO (ETSI)         │
  └───────────────────┬─────────────────────┘     │  [NFVO] 서비스 오케스트레이션 │
                      │ Northbound (REST/gRPC)    │     ↕                        │
  ┌───────────────────▼─────────────────────┐     │  [VNFM] VNF/CNF 수명주기 관리 │
  │  SDN Controller (ONOS / ODL / Cilium)   │◄───►│     ↕                        │
  └───────────────────┬─────────────────────┘     │  [VIM] 인프라(OpenStack/K8s) │
                      │ Southbound                └──────────────┬───────────────┘
                      │ (OpenFlow/NETCONF/gNMI/P4)               │
  ┌───────────────────▼──────────────────────────────────────────▼───────────────┐
  │  Data Plane + NFVI (범용 x86 서버 + SmartNIC/DPDK/SR-IOV + VXLAN 오버레이)    │
  │                                                                              │
  │  [Classifier] ──► [SFF + NSH(SPI/SI)] ──► [SF1: FW(CNF)] ──► [SF2: DPI(CNF)] │
  │   (트래픽 분류)      (RFC 8300 헤더)         (VNI: 10010)       (서비스 완료)  │
  └──────────────────────────────────────────────────────────────────────────────┘
```

## 4. 상세 전개

### 4.1 SDN 사우스바운드 프로토콜 비교

| 프로토콜 | 계층·전송 | 데이터 모델 / 인코딩 | 주요 특징 및 적합 용도 |
| :--- | :--- | :--- | :--- |
| **OpenFlow** | TCP 6653 | Match-Action 플로우 테이블 | 초기 SDN 핵심, 세밀한 패킷 제어 가능하나 스위치 TCAM 한계·대규모 확장 제약 |
| **NETCONF** (RFC 6241) | SSH (TCP 830) | **YANG / XML** | 장비 설정(Config) 트랜잭션·롤백 지원, 트랜잭션 기반 설정 관리 표준 |
| **RESTCONF** (RFC 8040) | HTTPS (TCP 443) | **YANG / JSON·XML** | 웹 개발자 친화적 REST API, North/South 양측 자동화 연동 |
| **gNMI** | **gRPC / HTTP/2** | **YANG / Protobuf** | **Streaming Telemetry** 기반 초고속 실시간 상태 수집(SNMP 폴링 대체) |
| **P4** | P4Runtime (gRPC) | 프로그래밍 가능 파이프라인 | ASIC/SmartNIC 파싱·헤더·동작 자체를 코드로 정의 (인밴드 텔레메트리 INT) |

### 4.2 VNF vs CNF 비교 및 가속 기술

| 비교 항목 | VNF (가상머신 기반) | CNF (컨테이너 기반) |
| :--- | :--- | :--- |
| **기반 기술** | 하이퍼바이저 + Guest OS (VM) | Kubernetes + Host OS 커널 공유 (Pod) |
| **경량성 / 기동시간** | 수 GB / 수십 초~수 분 | 수십~수백 MB / **수 초 미만** |
| **탄력성 / 장애복구** | 수직/수평 확장 느림 | HPA·무중단 롤링 업데이트·마이크로서비스화 |
| **네트워크 성능 가속** | SR-IOV, DPDK (커널 우회) | DPDK, **XDP/eBPF**, Multus CNI(다중 NIC) |
| **격리 / 보안** | VM 수준 강한 격리 | 커널 공유(Seccomp·Kata/eBPF 정책 보완 필수) |

### 4.3 VXLAN 및 NSH(RFC 8300) 기반 SFC

- **VXLAN (RFC 7348)**: L2 프레임을 L3 UDP(포트 **4789**)로 캡슐화. **24비트 VNI**로 **16,777,216개(약 1,677만)** 테넌트 격리(VLAN 4,094개 한계 극복). 단, **50바이트 헤더 오버헤드** 발생 → 언더레이 **MTU 1,550 이상(보통 9,000 점보프레임)** 필수.
- **NSH (Network Service Header, RFC 8300) SFC**:
  - **SPI(Service Path Identifier, 24bit)**: 어떤 서비스 체인(예: 방화벽→WAF→DPI)을 탈지 식별.
  - **SI(Service Index, 8bit)**: 체인 내 현재 순서 표시(각 SF 통과 시 1씩 감소).
  - 장점: 물리적 배선 변경(Hairpinning) 없이 테넌트별 동적 보안 서비스 체이닝 구성.

## 5. 쟁점과 개선방안

| 쟁점/리스크 | 원인·한계 | 개선방안 (기술·관리·제도) |
| :--- | :--- | :--- |
| **SDN 컨트롤러 단일 장애점(SPOF)** | 중앙 집중 제어로 컨트롤러 마비 시 신규 플로우 처리 중단 | Raft/Paxos 기반 3~5노드 클러스터링, Headless/Fail-Safe 로컬 캐시 포워딩 유지 |
| **VNF/CNF 패킷 처리 성능 저하** | Linux 커널 TCP/IP 스택 경유 및 컨텍스트 스위칭 오버헤드 | **DPDK**(폴링 모드 드라이버), **SR-IOV**(하드웨어 직접 할당), **SmartNIC/DPU** 오프로드 |
| **오버레이 단편화·가시성 상실** | VXLAN(+50B)·NSH(+8~24B) 오버헤드로 MTU 초과 및 장애 위치 파악 난해 | 언더레이 점보프레임(MTU 9,000), **INT(In-band Network Telemetry)**·eBPF 추적 도입 |
| **컨트롤러·오케스트레이터 공격** | 탈취 시 전사 라우팅·보안 정책 일괄 조작 가능 | RBAC·mTLS, P4/OpenFlow 채널 암호화, 변경 승인 워크플로우·불변 감사 로그 |

## 6. 답안 차별화 포인트

- **"OpenFlow 만능론"을 탈피한 사우스바운드 진화**: 실무 백본은 OpenFlow 단일 사용보다 **설정(NETCONF/YANG) + 텔레메트리(gNMI/Protobuf) + 데이터플레인 프로그래밍(P4)** 조합으로 진화했음을 명확히 정리한다.
- **50B VXLAN + NSH MTU 계산과 DPU 오프로드**: 단순 개념 설명에 그치지 않고 **VXLAN 오버헤드(Eth 14+IP 20+UDP 8+VXLAN 8 = 50B)**를 제시하고, 호스트 CPU 소모를 줄이기 위한 **DPU(Data Processing Unit)** 오프로드 트렌드를 반영한다.
- **Legacy-to-CNF 공존 전략**: VNF를 일시에 폐기하지 않고 **VNFM/CNF 통합 MANO(ONAP 등)**와 **Multus CNI**로 과도기 하이브리드 환경을 관리하는 현실적 마이그레이션을 제언한다.

## 7. 결론

SDN과 NFV는 정적·하드웨어 종속적 네트워크를 소프트웨어 기반의 탄력적 서비스 플랫폼으로 전환하는 핵심 기반이다. 구축 시에는 컨트롤러 이중화, 점보프레임 기반 VXLAN/NSH 정합성, DPDK·eBPF·DPU 가속으로 성능 병목을 해소하고, NETCONF/gNMI 기반 자동화와 VNF→CNF 단계적 진화를 통해 운영 민첩성과 보안을 함께 확보해야 한다.

## 연계 서브노트

- [소프트웨어 정의 네트워크 SDN/NFV]({{< relref "/docs/subnotes/05_Networks/sdn-nfv-architecture" >}})
- [VXLAN 네트워크 가상화 (Virtual eXtensible LAN)]({{< relref "/docs/subnotes/05_Networks/vxlan-network-virtualization" >}})
