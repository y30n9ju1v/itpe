---
title: "네트워크 앵커노트"
weight: 5
tags: ["앵커노트", "네트워크", "백지훈련", "1교시"]
draft: false
---

# 네트워크 — 3줄 앵커노트 (38개)

> **분포**: **A급 13개** · B급 13개 · C급 12개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 3어절(목적·수단·유형) ② 구성도(네모 3개) ③ 키워드 3개**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(완성형 정의 문장과 두음은 링노트에서 반복 암기)*

## A급 — 매일 2분 착화 (최우선) (13개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] 5G/6G 이동통신 아키텍처</strong></summary>

- **1. 정의 3어절**: `목적: 서비스별 가상망` · `수단: SBA Core·Slice·MEC` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[eMBB·URLLC·mMTC 요구]  →  [SBA Core·Slice·MEC]  →  [서비스별 가상망]`
- **3. 키워드 (3개)**: `eMBB / URLLC / mMTC` · `SBA` · `Network Slicing`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/cellular-slicing-sba" >}})

</details>

<details>
<summary><strong>02. [A] AI-Native 6G 및 촉각 인터넷</strong></summary>

- **1. 정의 3어절**: `목적: 촉각·실감 서비스` · `수단: AI-Native 6G` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[센싱·초저지연 요구]  →  [AI-Native 6G·Digital Twin]  →  [촉각·실감 서비스]`
- **3. 키워드 (3개)**: `AI-RAN` · `디지털트윈` · `Near-RT RIC`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/ai-native-6g-tactile-internet" >}})

</details>

<details>
<summary><strong>03. [A] HDLC 데이터링크 프로토콜</strong></summary>

- **1. 정의 3어절**: `목적: 동기식 링크 전송` · `수단: Flag·Address·Control·FCS` · `유형: 프로토콜`
- **2. 구성도 (네모 3개)**: `[상위 데이터]  →  [Flag·Address·Control·FCS]  →  [동기식 링크 전송]`
- **3. 키워드 (3개)**: `Flag(0x7E)` · `비트 스터핑` · `I/S/U-Frame`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/hdlc-protocol" >}})

</details>

<details>
<summary><strong>04. [A] MODBUS 산업용 통신 프로토콜</strong></summary>

- **1. 정의 3어절**: `목적: Slave 응답·제어` · `수단: MODBUS Function·Register` · `유형: 프로토콜`
- **2. 구성도 (네모 3개)**: `[Master 요청]  →  [MODBUS Function·Register]  →  [Slave 응답·제어]`
- **3. 키워드 (3개)**: `마스터-슬레이브` · `RTU/ASCII/TCP` · `Coil/Discrete Input/Holding/Input Register`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/modbus-protocol" >}})

</details>

<details>
<summary><strong>05. [A] NAT(Network Address Translation) 핵심 기능</strong></summary>

- **1. 정의 3어절**: `목적: PAT/NAPT` · `수단: Dynamic NAT` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[Static NAT]  →  [Dynamic NAT]  →  [PAT/NAPT]`
- **3. 키워드 (3개)**: `Static/Dynamic NAT` · `PAT(NAPT)` · `SNAT/DNAT`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/nat" >}})

</details>

<details>
<summary><strong>06. [A] OSI 7계층 및 TCP Handshake</strong></summary>

- **1. 정의 3어절**: `목적: 세션·신뢰 전송` · `수단: OSI/TCP-IP 캡슐화·Handshake` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[응용 데이터]  →  [OSI/TCP-IP 캡슐화·Handshake]  →  [세션·신뢰 전송]`
- **3. 키워드 (3개)**: `OSI 7 Layer` · `TCP/IP 4계층` · `SYN / ACK / FIN`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/osi-tcp-handshake" >}})

</details>

<details>
<summary><strong>07. [A] Open RAN (개방형 무선 접속망)</strong></summary>

- **1. 정의 3어절**: `목적: 멀티벤더·지능화 RAN` · `수단: O-RAN Open Interface·RIC` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[RU·DU·CU 분리]  →  [O-RAN Open Interface·RIC]  →  [멀티벤더·지능화 RAN]`
- **3. 키워드 (3개)**: `Open RAN` · `O-RAN Alliance` · `O-RU/O-DU/O-CU`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/open-ran-architecture" >}})

</details>

<details>
<summary><strong>08. [A] TCP/UDP/SCTP 전송계층 프로토콜 비교</strong></summary>

- **1. 정의 3어절**: `목적: SCTP: 멀티스트림` · `수단: 3-way vs 4-way+Cookie` · `유형: 프로토콜`
- **2. 구성도 (네모 3개)**: `[TCP: 신뢰·연결]  ↔  [UDP: 저지연·비연결]  ↔  [SCTP: 멀티스트림]`
- **3. 키워드 (3개)**: `3-way vs 4-way+Cookie` · `멀티스트리밍` · `멀티호밍(HEARTBEAT)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/transport-tcp-udp-sctp" >}})

</details>

<details>
<summary><strong>09. [A] 개방형 API 및 SOAP/REST</strong></summary>

- **1. 정의 3어절**: `목적: 백엔드 서비스` · `수단: API Gateway` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[Open API 보안 아키텍처]  →  [API Gateway]  →  [백엔드 서비스]`
- **3. 키워드 (3개)**: `WSDL` · `UDDI` · `WS-Security`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/open-api-soap-rest" >}})

</details>

<details>
<summary><strong>10. [A] 네트워크 스위치 유형과 L4/L7 스위치</strong></summary>

- **1. 정의 3어절**: `목적: L4 스위치 vs L7 스위치` · `수단: MAC Learning` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[L4 스위치]  ↔  [L7 스위치]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `MAC Learning` · `VLAN` · `STP/RSTP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/network-switch" >}})

</details>

<details>
<summary><strong>11. [A] 다중 접근 프로토콜</strong></summary>

- **1. 정의 3어절**: `목적: Token Ring/Polling` · `수단: CSMA/CA` · `유형: 프로토콜`
- **2. 구성도 (네모 3개)**: `[CSMA/CD]  →  [CSMA/CA]  →  [Token Ring/Polling]`
- **3. 키워드 (3개)**: `ALOHA` · `CSMA/CD` · `CSMA/CA`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/multiple-access" >}})

</details>

<details>
<summary><strong>12. [A] 라우팅 프로토콜 분류 및 알고리즘</strong></summary>

- **1. 정의 3어절**: `목적: 최적경로·라우팅표` · `수단: RIP·OSPF·IS-IS / BGP` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[네트워크 토폴로지]  →  [RIP·OSPF·IS-IS / BGP]  →  [최적경로·라우팅표]`
- **3. 키워드 (3개)**: `IGP vs EGP` · `RIP` · `OSPF`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/routing-protocol" >}})

</details>

<details>
<summary><strong>13. [A] 오류 제어 및 ARQ</strong></summary>

- **1. 정의 3어절**: `목적: FEC` · `수단: Selective Repeat ARQ` · `유형: 프로토콜`
- **2. 구성도 (네모 3개)**: `[Go-Back-N ARQ]  →  [Selective Repeat ARQ]  →  [FEC]`
- **3. 키워드 (3개)**: `FEC vs BEC` · `정·고·셀 ARQ` · `CRC 다항식 검출`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/arq-error-control" >}})

</details>

## B급 — 주 2~3회 확장 (13개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>14. [B] ARP와 보안 취약점</strong></summary>

- **1. 정의 3어절**: `목적: ARP vs NDP` · `수단: ARP Request/Reply` · `유형: 프로토콜`
- **2. 구성도 (네모 3개)**: `[ARP]  ↔  [NDP]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `ARP Request/Reply` · `Gratuitous ARP` · `RARP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/arp" >}})

</details>

<details>
<summary><strong>15. [B] DNS 및 DNSSEC 보안</strong></summary>

- **1. 정의 3어절**: `목적: 상향식 전자서명 정합성 검증 성공` · `수단: Root RRSIG` · `유형: 표준`
- **2. 구성도 (네모 3개)**: `[DNSSEC 신뢰 체인 검증 매커니즘]  →  [Root RRSIG]  →  [상향식 전자서명 정합성 검증 성공]`
- **3. 키워드 (3개)**: `Recursive/Iterative Query` · `Cache Poisoning` · `RRSIG/DNSKEY/DS/NSEC`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/dns-dnssec" >}})

</details>

<details>
<summary><strong>16. [B] IPv6 헤더구조와 IPv4 전환 방안</strong></summary>

- **1. 정의 3어절**: `목적: IPv4 vs IPv6` · `수단: 128비트 주소` · `유형: 프로토콜`
- **2. 구성도 (네모 3개)**: `[IPv4]  ↔  [IPv6]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `128비트 주소` · `고정 40바이트 헤더` · `확장 헤더 체인`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/ipv6" >}})

</details>

<details>
<summary><strong>17. [B] QoS 스케줄링, 모델, 측정요소</strong></summary>

- **1. 정의 3어절**: `목적: 지연·손실·대역폭 보장` · `수단: 분류·큐잉·IntServ·DiffServ` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[트래픽·SLA 요구]  →  [분류·큐잉·IntServ·DiffServ]  →  [지연·손실·대역폭 보장]`
- **3. 키워드 (3개)**: `PQ/WFQ/CBWFQ/LLQ` · `IntServ vs DiffServ` · `WRED`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/qos-architecture" >}})

</details>

<details>
<summary><strong>18. [B] TLS 1.2 취약점과 TLS 1.3 개선사항</strong></summary>

- **1. 정의 3어절**: `목적: TLS 1.2 vs TLS 1.3` · `수단: Record/Handshake/Alert` · `유형: 프로토콜`
- **2. 구성도 (네모 3개)**: `[TLS 1.2]  ↔  [TLS 1.3]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `Record/Handshake/Alert` · `RFC 8446/9325` · `AEAD(AES-GCM/ChaCha20)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/tls-1-2-vs-1-3" >}})

</details>

<details>
<summary><strong>19. [B] VXLAN (Virtual eXtensible LAN)</strong></summary>

- **1. 정의 3어절**: `목적: 수신 VTEP 역캡슐화` · `수단: L3 Underlay 망` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[VM L2 프레임]  →  [L3 Underlay 망]  →  [수신 VTEP 역캡슐화]`
- **3. 키워드 (3개)**: `VXLAN` · `VNI(24-bit)` · `VTEP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/vxlan-network-virtualization" >}})

</details>

<details>
<summary><strong>20. [B] WiFi 7 및 차세대 무선 표준</strong></summary>

- **1. 정의 3어절**: `목적: 고처리량·저지연·신뢰성` · `수단: 320MHz·4K-QAM·MLO` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[밀집·고속 무선 요구]  →  [320MHz·4K-QAM·MLO]  →  [고처리량·저지연·신뢰성]`
- **3. 키워드 (3개)**: `320MHz` · `4096-QAM` · `MLO (Multi-Link Operation)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/wifi7-standard" >}})

</details>

<details>
<summary><strong>21. [B] ZSM 및 IBN 기반 자율 네트워크</strong></summary>

- **1. 정의 3어절**: `목적: 자율운영·최적화` · `수단: IBN 번역·ZSM 폐루프 자동화` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[비즈니스 Intent]  →  [IBN 번역·ZSM 폐루프 자동화]  →  [자율운영·최적화]`
- **3. 키워드 (3개)**: `Zero-touch` · `Self-Configuration/Optimization/Healing/Protection` · `Intent Layer`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/zsm-ibn-autonomous-network" >}})

</details>

<details>
<summary><strong>22. [B] 멀티미디어 스트리밍 프로토콜</strong></summary>

- **1. 정의 3어절**: `목적: 시청자` · `수단: CDN` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[OTT 스트리밍 파이프라인]  →  [CDN]  →  [시청자]`
- **3. 키워드 (3개)**: `RTMP` · `HLS(m3u8)` · `DASH(mpd)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/multimedia-streaming-protocols" >}})

</details>

<details>
<summary><strong>23. [B] 서브네팅 및 VLSM/CIDR</strong></summary>

- **1. 정의 3어절**: `목적: 주소절약·경로요약` · `수단: Subnetting·VLSM·CIDR` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[주소공간·호스트 요구]  →  [Subnetting·VLSM·CIDR]  →  [주소절약·경로요약]`
- **3. 키워드 (3개)**: `Classless` · `VLSM` · `CIDR Prefix (접두사)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/subnetting-vlsm" >}})

</details>

<details>
<summary><strong>24. [B] 소프트웨어 정의 네트워크 SDN/NFV</strong></summary>

- **1. 정의 3어절**: `목적: 프로그래머블 가상망` · `수단: SDN Controller·NFV MANO` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[서비스·정책 요구]  →  [SDN Controller·NFV MANO]  →  [프로그래머블 가상망]`
- **3. 키워드 (3개)**: `Control/Data Plane 분리` · `OpenFlow` · `North/Southbound API`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/sdn-nfv-architecture" >}})

</details>

<details>
<summary><strong>25. [B] 슬라이딩 윈도우 및 혼잡 제어</strong></summary>

- **1. 정의 3어절**: `목적: Fast Recovery` · `수단: SSThresh` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[TCP 혼잡 윈도우 제어 흐름 추이]  →  [SSThresh]  →  [Fast Recovery]`
- **3. 키워드 (3개)**: `Sliding Window (RWND)` · `Congestion Window (CWND)` · `Slow Start`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/sliding-window-congestion" >}})

</details>

<details>
<summary><strong>26. [B] 트래픽 폴리싱과 트래픽 쉐이핑</strong></summary>

- **1. 정의 3어절**: `목적: 트래픽 폴리싱 vs 트래픽 쉐이핑` · `수단: CIR/PIR/CBS/TC` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[트래픽 폴리싱]  ↔  [트래픽 쉐이핑]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `CIR/PIR/CBS/TC` · `토큰 버킷` · `리키 버킷`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/traffic-policing-shaping" >}})

</details>

## C급 — 시험 직전 확인 (12개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>27. [C] 5G 특화망 (이음 5G)</strong></summary>

- **1. 정의 3어절**: `목적: MEC 엣지서버` · `수단: 코어망` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[기업 전용구역]  →  [코어망]  →  [MEC 엣지서버]`
- **3. 키워드 (3개)**: `이음 5G` · `Standalone/하이브리드/위탁/공동사용형` · `RAN/5GC/UE/MEC 보안위협`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/5g-private-network" >}})

</details>

<details>
<summary><strong>28. [C] Ad-hoc 네트워킹 라우팅 프로토콜</strong></summary>

- **1. 정의 3어절**: `목적: 동적 MANET 연결` · `수단: AODV·DSR·OLSR 경로탐색` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[인프라 없는 이동노드]  →  [AODV·DSR·OLSR 경로탐색]  →  [동적 MANET 연결]`
- **3. 키워드 (3개)**: `MANET` · `Proactive(OLSR/DSDV)` · `Reactive(AODV/DSR)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/adhoc-manet-routing" >}})

</details>

<details>
<summary><strong>29. [C] CDN 동작원리와 캐싱</strong></summary>

- **1. 정의 3어절**: `목적: CDN vs 웹 가속기/로드밸런서` · `수단: PoP` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[CDN]  ↔  [웹 가속기 / 로드밸런서]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `PoP(Point of Presence)` · `Anycast` · `Push/Pull 캐싱`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/cdn" >}})

</details>

<details>
<summary><strong>30. [C] DHCP 구조와 동작</strong></summary>

- **1. 정의 3어절**: `목적: DHCP vs BOOTP/RARP` · `수단: DORA` · `유형: 프로토콜`
- **2. 구성도 (네모 3개)**: `[DHCP]  ↔  [BOOTP / RARP]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `DORA` · `Lease(임대)` · `Relay Agent`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/dhcp" >}})

</details>

<details>
<summary><strong>31. [C] HTTP 프로토콜과 QUIC</strong></summary>

- **1. 정의 3어절**: `목적: HTTP/2 vs HTTP/3` · `수단: HOL Blocking` · `유형: 프로토콜`
- **2. 구성도 (네모 3개)**: `[HTTP/2]  ↔  [HTTP/3]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `HOL Blocking` · `멀티플렉싱` · `HPACK/QPACK`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/http-quic" >}})

</details>

<details>
<summary><strong>32. [C] PoE (Power over Ethernet)</strong></summary>

- **1. 정의 3어절**: `목적: PD 수전·동작` · `수단: Ethernet 전력·데이터 전송` · `유형: 기술`
- **2. 구성도 (네모 3개)**: `[PSE 탐지·분류]  →  [Ethernet 전력·데이터 전송]  →  [PD 수전·동작]`
- **3. 키워드 (3개)**: `PSE/PD` · `IEEE 802.3af/at/bt` · `전력 클래스 협상`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/poe-power-over-ethernet" >}})

</details>

<details>
<summary><strong>33. [C] 네트워크 프로토콜 기본 개념</strong></summary>

- **1. 정의 3어절**: `목적: 계층 간 통신` · `수단: Syntax·Semantics·Timing` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[송신 데이터]  →  [Syntax·Semantics·Timing·캡슐화]  →  [계층 간 통신]`
- **3. 키워드 (3개)**: `Syntax/Semantics/Timing` · `캡슐화` · `흐름제어`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/network-protocol-basics" >}})

</details>

<details>
<summary><strong>34. [C] 디지털 계위 (PDH·SDH·SONET)</strong></summary>

- **1. 정의 3어절**: `목적: SDH` · `수단: SDH 계위 발전` · `유형: 체계`
- **2. 구성도 (네모 3개)**: `[PDH → SDH 계위 발전]  →  [PDH]  →  [SDH]`
- **3. 키워드 (3개)**: `준동기(Plesiochronous)` · `STM-1(155.52Mbps)` · `STS-1/OC-1`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/digital-hierarchy-pdh-sdh" >}})

</details>

<details>
<summary><strong>35. [C] 매터 (Matter) 스마트홈 연결 표준</strong></summary>

- **1. 정의 3어절**: `목적: 멀티벤더 상호운용` · `수단: Matter·IPv6·공통 데이터모델` · `유형: 표준`
- **2. 구성도 (네모 3개)**: `[스마트홈 기기]  →  [Matter·IPv6·공통 데이터모델]  →  [멀티벤더 상호운용]`
- **3. 키워드 (3개)**: `Matter(매터)` · `CSA` · `IPv6`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/matter-smart-home-standard" >}})

</details>

<details>
<summary><strong>36. [C] 차등적 맨체스터 부호화</strong></summary>

- **1. 정의 3어절**: `목적: 극성반전 강인성` · `수단: 경계전` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[중앙전이]  →  [경계전이]  →  [극성반전 강인성]`
- **3. 키워드 (3개)**: `자체동기화(Self-clocking)` · `극성 독립성` · `DC 성분 제거`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/differential-manchester-encoding" >}})

</details>

<details>
<summary><strong>37. [C] 채널용량과 샤논 정리</strong></summary>

- **1. 정의 3어절**: `목적: 이론적 최대 전송률` · `수단: C=B log` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[대역폭 B·SNR]  →  [C=B log₂(1+S/N)]  →  [이론적 최대 전송률]`
- **3. 키워드 (3개)**: `C=B×log₂(1+S/N)` · `소스코딩/채널코딩/정보용량 정리` · `Shannon Limit`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/shannon-channel-capacity" >}})

</details>

<details>
<summary><strong>38. [C] 회선교환과 패킷교환</strong></summary>

- **1. 정의 3어절**: `목적: 회선교환 vs 패킷교환` · `수단: 전용회선 예약` · `유형: 개념`
- **2. 구성도 (네모 3개)**: `[회선교환]  ↔  [패킷교환]  →  [선택·적용 기준]`
- **3. 키워드 (3개)**: `전용회선 예약` · `가상회선 vs 데이터그램` · `실시간 트래픽`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/circuit-packet-switching" >}})

</details>
