---
title: "네트워크 앵커노트"
weight: 5
tags: ["앵커노트", "네트워크", "백지훈련", "1교시"]
draft: false
---

# 네트워크 — 3줄 앵커노트 (38개)

> **분포**: **A급 13개** · B급 13개 · C급 12개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 (1줄) ② 구성도 (네모 3개) ③ 키워드 (3개)**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(두음과 상세 답안은 링노트·서브노트 참고)*

## A급 — 매일 2분 착화 (최우선) (13개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details>
<summary><strong>01. [A] 5G/6G 이동통신 아키텍처</strong></summary>

- **1. 정의 (1줄)**: 코어망 제어평면을 마이크로서비스화해 HTTP/2 REST API로 연동하는 SBA와, 단일 물리망을 SDN/NFV로 가상 분할해 광·저·다 SLA를 보장하는 네트워크 슬라이싱이다.
- **2. 구성도 (네모 3개)**: `[eMBB·URLLC·mMTC 요구]  →  [SBA Core·Slice·MEC]  →  [서비스별 가상망]`
- **3. 키워드 (3개)**: `eMBB/URLLC/mMTC` · `SBA(AMF/SMF/UPF/NRF)` · `Network Slicing`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/cellular-slicing-sba" >}})

</details>

<details>
<summary><strong>02. [A] AI-Native 6G 및 촉각 인터넷</strong></summary>

- **1. 정의 (1줄)**: 설계 단계부터 AI를 내재화해 자율 최적화하는 6G 핵심 개념 AI-Native Network와, 1ms 이하 초저지연·초고신뢰 실시간 촉각 상호작용을 구현하는 ITU-T 촉각 인터넷이다.
- **2. 구성도 (네모 3개)**: `[센싱·초저지연 요구]  →  [AI-Native 6G·Digital Twin]  →  [촉각·실감 서비스]`
- **3. 키워드 (3개)**: `AI-RAN` · `디지털트윈` · `Near-RT RIC`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/ai-native-6g-tactile-internet" >}})

</details>

<details>
<summary><strong>03. [A] HDLC 데이터링크 프로토콜</strong></summary>

- **1. 정의 (1줄)**: ISO 13239 비트 지향 동기식 데이터링크 프로토콜로, 전·반이중 링크에서 오류·흐름·순서 제어를 제공하며 PPP·X.25·Frame Relay의 기반이 된다.
- **2. 구성도 (네모 3개)**: `[상위 데이터]  →  [Flag·Address·Control·FCS]  →  [동기식 링크 전송]`
- **3. 키워드 (3개)**: `Flag(0x7E)` · `비트 스터핑` · `I/S/U-Frame`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/hdlc-protocol" >}})

</details>

<details>
<summary><strong>04. [A] MODBUS 산업용 통신 프로토콜</strong></summary>

- **1. 정의 (1줄)**: 1979년 Modicon이 개발한 산업용 오픈 표준 통신 프로토콜로, PLC·센서·액추에이터 등 ICS·SCADA 장치 간 데이터를 마스터-슬레이브 폴링 방식으로 교환한다.
- **2. 구성도 (네모 3개)**: `[Master 요청]  →  [MODBUS Function·Register]  →  [Slave 응답·제어]`
- **3. 키워드 (3개)**: `마스터-슬레이브` · `RTU/ASCII/TCP(502)` · `4대 레지스터`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/modbus-protocol" >}})

</details>

<details>
<summary><strong>05. [A] NAT(Network Address Translation) 핵심 기능</strong></summary>

- **1. 정의 (1줄)**: RFC 1918 사설 IP(10.x·172.16.x·192.168.x)와 공인 IP를 상호 변환해 IPv4 주소 부족을 해소하고 외부 인터넷 접속을 제공하는 기술이다.
- **2. 구성도 (네모 3개)**: `[사설망 192.168.1.10]  →  [NAT 라우터]  →  [공인 인터넷]`
- **3. 키워드 (3개)**: `Static/Dynamic NAT` · `PAT(NAPT)` · `SNAT/DNAT`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/nat" >}})

</details>

<details>
<summary><strong>06. [A] OSI 7계층 및 TCP Handshake</strong></summary>

- **1. 정의 (1줄)**: 통신 과정을 7단계로 표준화한 OSI 7계층과, TCP 논리 연결을 수립·해제하는 3-Way / 4-Way Handshake이다.
- **2. 구성도 (네모 3개)**: `[응용 데이터]  →  [OSI/TCP-IP 캡슐화·Handshake]  →  [세션·신뢰 전송]`
- **3. 키워드 (3개)**: `OSI 7 Layer` · `서비스 프리미티브` · `TCP/IP 4계층`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/osi-tcp-handshake" >}})

</details>

<details>
<summary><strong>07. [A] Open RAN (개방형 무선 접속망)</strong></summary>

- **1. 정의 (1줄)**: 벤더 종속적 폐쇄형 기지국(RAN)을 HW·SW로 분리하고, 개방형 표준 인터페이스와 AI 기반 RIC를 도입해 멀티벤더 상호운용성을 확보한 차세대 무선망이다.
- **2. 구성도 (네모 3개)**: `[RU·DU·CU 분리]  →  [O-RAN Open Interface·RIC]  →  [멀티벤더·지능화 RAN]`
- **3. 키워드 (3개)**: `O-RAN Alliance` · `O-RU/O-DU/O-CU` · `Open Fronthaul(7.2x)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/open-ran-architecture" >}})

</details>

<details>
<summary><strong>08. [A] TCP/UDP/SCTP 전송계층 프로토콜 비교</strong></summary>

- **1. 정의 (1줄)**: 신뢰성 TCP, 저지연 UDP, 멀티스트리밍·멀티호밍으로 HoL 블로킹과 단일 경로 장애를 해결한 메시지 지향 SCTP(RFC 9260) 체계이다.
- **2. 구성도 (네모 3개)**: `[TCP: 신뢰·연결]  ↔  [UDP: 저지연·비연결]  ↔  [SCTP: 멀티스트림]`
- **3. 키워드 (3개)**: `3-Way vs 4-Way+Cookie` · `멀티스트리밍` · `멀티호밍(HEARTBEAT)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/transport-tcp-udp-sctp" >}})

</details>

<details>
<summary><strong>09. [A] 개방형 API 및 SOAP/REST</strong></summary>

- **1. 정의 (1줄)**: 서비스 기능을 외부에 공개하는 Open API와, 이를 구현하는 XML 프로토콜 SOAP 및 HTTP 자원 중심 아키텍처 REST이다.
- **2. 구성도 (네모 3개)**: `[클라이언트]  →  [API Gateway]  →  [SOAP / REST]`
- **3. 키워드 (3개)**: `WSDL` · `WS-Security` · `REST 6제약`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/open-api-soap-rest" >}})

</details>

<details>
<summary><strong>10. [A] 네트워크 스위치 유형과 L4/L7 스위치</strong></summary>

- **1. 정의 (1줄)**: 수신 패킷의 목적지 주소를 분석해 해당 포트로만 선택 전달하고 포트별 충돌 도메인을 분리하는 중계 장비로, 분석 계층에 따라 L2~L7로 구분한다.
- **2. 구성도 (네모 3개)**: `[L4 스위치]  ↔  [L7 스위치]  →  [핵심 차이·적용]`
- **3. 키워드 (3개)**: `MAC Learning` · `VLAN` · `STP/RSTP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/network-switch" >}})

</details>

<details>
<summary><strong>11. [A] 다중 접근 프로토콜</strong></summary>

- **1. 정의 (1줄)**: 공유 매체를 다수 장치가 공정·효율적으로 쓰도록 채널 접근을 조율하는 데이터링크 프로토콜로, 임의·제어·채널화 3방식으로 나뉜다.
- **2. 구성도 (네모 3개)**: `[CSMA/CD]  →  [CSMA/CA]  →  [제어 접근]`
- **3. 키워드 (3개)**: `ALOHA` · `CSMA/CD` · `CSMA/CA(RTS/CTS)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/multiple-access" >}})

</details>

<details>
<summary><strong>12. [A] 라우팅 프로토콜 분류 및 알고리즘</strong></summary>

- **1. 정의 (1줄)**: L3 라우터 간 경로 정보를 동적 교환해 최적 경로를 계산하는 체계로, AS 내부 IGP(RIP·OSPF)와 AS 간 EGP(BGP) 및 멀티캐스트(PIM·IGMP)로 구성된다.
- **2. 구성도 (네모 3개)**: `[네트워크 토폴로지]  →  [RIP·OSPF·IS-IS / BGP]  →  [최적경로·라우팅표]`
- **3. 키워드 (3개)**: `IGP vs EGP` · `RIP/OSPF/BGP` · `Bellman-Ford vs Dijkstra`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/routing-protocol" >}})

</details>

<details>
<summary><strong>13. [A] 오류 제어 및 ARQ</strong></summary>

- **1. 정의 (1줄)**: 전송 중 비트 오류·패킷 유실 발생 시 수신측이 역방향 피드백으로 재전송을 요청해 복구하는 후방향 오류 제어(BEC) 기반 ARQ와, 추가 부호로 자체 복구하는 FEC 체계이다.
- **2. 구성도 (네모 3개)**: `[GBN]  →  [SR]  →  [FEC vs BEC]`
- **3. 키워드 (3개)**: `FEC vs BEC` · `Stop-and-Wait/GBN/SR ARQ` · `CRC`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/arq-error-control" >}})

</details>

## B급 — 주 2~3회 확장 (13개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details>
<summary><strong>14. [B] ARP와 보안 취약점</strong></summary>

- **1. 정의 (1줄)**: IP 주소를 브로드캐스트로 질의해 대응하는 MAC 주소를 획득하는 데이터링크 계층 주소 변환 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[ARP]  ↔  [NDP]  →  [비교축: 주소변환·질의방식·보안]`
- **3. 키워드 (3개)**: `ARP Request/Reply` · `Gratuitous ARP` · `RARP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/arp" >}})

</details>

<details>
<summary><strong>15. [B] DNS 및 DNSSEC 보안</strong></summary>

- **1. 정의 (1줄)**: 도메인 이름을 IP 주소로 매핑하는 DNS와, 캐시 포이즈닝(스푸핑) 공격을 방어하기 위해 공개키 전자서명을 도입해 응답 데이터의 무결성과 출처를 검증하는 보안 표준 DNSSEC이다.
- **2. 구성도 (네모 3개)**: `[DNSSEC 신뢰 체인 검증 매커니즘]  →  [Root RRSIG]  →  [상향식 전자서명 정합성 검증 성공]`
- **3. 키워드 (3개)**: `Recursive/Iterative Query` · `Cache Poisoning` · `RRSIG/DNSKEY/DS/NSEC`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/dns-dnssec" >}})

</details>

<details>
<summary><strong>16. [B] IPv6 헤더구조와 IPv4 전환 방안</strong></summary>

- **1. 정의 (1줄)**: 128비트 주소 체계로 사실상 무한한 주소 공간을 제공하며 보안·QoS·자동설정을 기본 탑재한 차세대 인터넷 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[IPv4]  ↔  [IPv6]  →  [비교축: 주소·헤더·단편화]`
- **3. 키워드 (3개)**: `128비트 주소` · `고정 40바이트 헤더` · `확장 헤더 체인`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/ipv6" >}})

</details>

<details>
<summary><strong>17. [B] QoS 스케줄링, 모델, 측정요소</strong></summary>

- **1. 정의 (1줄)**: 트래픽 유형별 지연·지터·손실·대역폭을 보장하기 위한 패킷 처리 우선순위와 자원 관리 체계이다.
- **2. 구성도 (네모 3개)**: `[트래픽·SLA 요구]  →  [분류·큐잉·IntServ·DiffServ]  →  [지연·손실·대역폭 보장]`
- **3. 키워드 (3개)**: `PQ/WFQ/CBWFQ/LLQ` · `IntServ vs DiffServ` · `WRED`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/qos-architecture" >}})

</details>

<details>
<summary><strong>18. [B] TLS 1.2 취약점과 TLS 1.3 개선사항</strong></summary>

- **1. 정의 (1줄)**: 인터넷 통신의 기밀성·무결성·인증을 보장하는 보안 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[TLS 1.2]  ↔  [TLS 1.3]  →  [비교축: 암호스위트·키교환·핸드셰이크]`
- **3. 키워드 (3개)**: `Record/Handshake/Alert` · `RFC 8446/9325` · `AEAD(AES-GCM/ChaCha20)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/tls-1-2-vs-1-3" >}})

</details>

<details>
<summary><strong>19. [B] VXLAN (Virtual eXtensible LAN)</strong></summary>

- **1. 정의 (1줄)**: 기존 VLAN의 4,094개 세그먼트 한계와 L2 브로드캐스트 제약을 극복하는 네트워크 가상화 기술(RFC 7348)이다.
- **2. 구성도 (네모 3개)**: `[VM L2 프레임]  →  [L3 Underlay 망]  →  [수신 VTEP 역캡슐화]`
- **3. 키워드 (3개)**: `VXLAN` · `VNI(24-bit)` · `VTEP`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/vxlan-network-virtualization" >}})

</details>

<details>
<summary><strong>20. [B] WiFi 7 및 차세대 무선 표준</strong></summary>

- **1. 정의 (1줄)**: 최대 46Gbps 속도와 극저지연을 실현하는 7세대 무선 규격 WiFi 7과, 속도 경쟁을 넘어 밀집 환경에서 초고신뢰성(Ultra High Reliability) 확보에 초점을 둔 차세대 WiFi 8 무선랜 표준 기술이다.
- **2. 구성도 (네모 3개)**: `[밀집·고속 무선 요구]  →  [320MHz·4K-QAM·MLO]  →  [고처리량·저지연·신뢰성]`
- **3. 키워드 (3개)**: `320MHz` · `4096-QAM` · `MLO (Multi-Link Operation)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/wifi7-standard" >}})

</details>

<details>
<summary><strong>21. [B] ZSM 및 IBN 기반 자율 네트워크</strong></summary>

- **1. 정의 (1줄)**: 인간 개입 없이 AI·ML로 망을 자율 운영·치유하는 ETSI 표준 ZSM과, 관리자의 비즈니스 의도(Intent)를 정책으로 자동 변환·배포·검증하는 IBN으로, 5G·6G 완전 자율 운영을 위해 연계된다.
- **2. 구성도 (네모 3개)**: `[비즈니스 Intent]  →  [IBN 번역·ZSM 폐루프 자동화]  →  [자율운영·최적화]`
- **3. 키워드 (3개)**: `Zero-touch` · `Self-Configuration/Optimization/Healing/Protection` · `Intent Layer`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/zsm-ibn-autonomous-network" >}})

</details>

<details>
<summary><strong>22. [B] 멀티미디어 스트리밍 프로토콜</strong></summary>

- **1. 정의 (1줄)**: 오디오와 영상 데이터를 실시간(Live) 또는 주문형(VOD)으로 전송하기 위한 네트워크 통신 규약이다.
- **2. 구성도 (네모 3개)**: `[OTT 스트리밍 파이프라인]  →  [CDN]  →  [시청자]`
- **3. 키워드 (3개)**: `RTMP` · `HLS(m3u8)` · `DASH(mpd)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/multimedia-streaming-protocols" >}})

</details>

<details>
<summary><strong>23. [B] 서브네팅 및 VLSM/CIDR</strong></summary>

- **1. 정의 (1줄)**: 고정 IP 클래스 낭비를 막기 위해 호스트 비트를 빌려 분할하는 서브네팅, 가변 크기 마스크를 적용하는 VLSM, 비트 단위로 네트워크를 통합·분할하는 CIDR 기술이다.
- **2. 구성도 (네모 3개)**: `[주소공간·호스트 요구]  →  [Subnetting·VLSM·CIDR]  →  [주소절약·경로요약]`
- **3. 키워드 (3개)**: `Classless` · `VLSM` · `CIDR Prefix (접두사)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/subnetting-vlsm" >}})

</details>

<details>
<summary><strong>24. [B] 소프트웨어 정의 네트워크 SDN/NFV</strong></summary>

- **1. 정의 (1줄)**: 제어부(Control)와 전송부(Data)를 분리해 소프트웨어로 망을 유연하게 통제하는 SDN과, 전용 네트워크 장비 기능을 범용 x86 서버 가상머신(VNF)으로 구동하는 NFV 기술이다.
- **2. 구성도 (네모 3개)**: `[서비스·정책 요구]  →  [SDN Controller·NFV MANO]  →  [프로그래머블 가상망]`
- **3. 키워드 (3개)**: `Control/Data Plane 분리` · `OpenFlow` · `North/Southbound API`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/sdn-nfv-architecture" >}})

</details>

<details>
<summary><strong>25. [B] 슬라이딩 윈도우 및 혼잡 제어</strong></summary>

- **1. 정의 (1줄)**: 송·수신 단말 간 처리 속도 차이를 조율하는 흐름 제어(정·슬)와, 중간 라우터와 네트워크 정체를 예방하기 위해 송신율을 동적으로 조절하는 혼잡 제어(슬·회·임·빠) 기술이다.
- **2. 구성도 (네모 3개)**: `[TCP 혼잡 윈도우 제어 흐름 추이]  →  [SSThresh]  →  [Fast Recovery]`
- **3. 키워드 (3개)**: `Sliding Window (RWND)` · `Congestion Window (CWND)` · `Slow Start`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/sliding-window-congestion" >}})

</details>

<details>
<summary><strong>26. [B] 트래픽 폴리싱과 트래픽 쉐이핑</strong></summary>

- **1. 정의 (1줄)**: QoS 구현을 위한 네트워크 트래픽 제어 기법이다. 폴리싱은 허용 대역폭을 초과한 트래픽을 즉시 드롭·마킹하고, 쉐이핑은 버퍼에 지연 저장해 전송 속도를 평탄화(Smoothing)한다.
- **2. 구성도 (네모 3개)**: `[트래픽 폴리싱]  ↔  [트래픽 쉐이핑]  →  [비교축: 초과처리·지연·적용위치]`
- **3. 키워드 (3개)**: `CIR/PIR/CBS/TC` · `토큰 버킷` · `리키 버킷`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/traffic-policing-shaping" >}})

</details>

## C급 — 시험 직전 확인 (12개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details>
<summary><strong>27. [C] 5G 특화망 (이음 5G)</strong></summary>

- **1. 정의 (1줄)**: 이동통신사가 아닌 개별 기업·기관이 건물이나 산업단지 등 한정 구역에 자체 구축·운영하는 5G 네트워크이다.
- **2. 구성도 (네모 3개)**: `[기업 전용구역]  →  [코어망]  →  [MEC 엣지서버]`
- **3. 키워드 (3개)**: `이음 5G` · `Standalone/하이브리드/위탁/공동사용형` · `RAN/5GC/UE/MEC 보안위협`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/5g-private-network" >}})

</details>

<details>
<summary><strong>28. [C] Ad-hoc 네트워킹 라우팅 프로토콜</strong></summary>

- **1. 정의 (1줄)**: 기지국이나 AP 같은 고정 인프라 없이 단말들이 직접 라우터 역할을 수행하며 멀티홉으로 연결되는 분산형 무선 네트워크이다.
- **2. 구성도 (네모 3개)**: `[인프라 없는 이동노드]  →  [AODV·DSR·OLSR 경로탐색]  →  [동적 MANET 연결]`
- **3. 키워드 (3개)**: `MANET` · `Proactive(OLSR/DSDV)` · `Reactive(AODV/DSR)`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/adhoc-manet-routing" >}})

</details>

<details>
<summary><strong>29. [C] CDN 동작원리와 캐싱</strong></summary>

- **1. 정의 (1줄)**: 전 세계 분산 엣지 서버(PoP)에 콘텐츠를 캐싱해 사용자와 가까운 위치에서 빠르게 전송하는 분산 네트워크이다.
- **2. 구성도 (네모 3개)**: `[CDN]  ↔  [웹 가속기 / 로드밸런서]  →  [비교축: 주기능·위치·적용범위]`
- **3. 키워드 (3개)**: `PoP(Point of Presence)` · `Anycast` · `Push/Pull 캐싱`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/cdn" >}})

</details>

<details>
<summary><strong>30. [C] DHCP 구조와 동작</strong></summary>

- **1. 정의 (1줄)**: IP 주소·서브넷·게이트웨이·DNS 등 네트워크 구성 정보를 클라이언트에 자동으로 동적 할당하는 응용 계층 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[DHCP]  ↔  [BOOTP / RARP]  →  [비교축: IP할당·추가정보·서브넷간]`
- **3. 키워드 (3개)**: `DORA` · `Lease(임대)` · `Relay Agent`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/dhcp" >}})

</details>

<details>
<summary><strong>31. [C] HTTP 프로토콜과 QUIC</strong></summary>

- **1. 정의 (1줄)**: 클라이언트와 서버 간 하이퍼텍스트를 전송하는 무상태(Stateless) 요청-응답 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[HTTP/2]  ↔  [HTTP/3]  →  [비교축: 전송기반·멀티플렉싱]`
- **3. 키워드 (3개)**: `HOL Blocking` · `멀티플렉싱` · `HPACK/QPACK`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/http-quic" >}})

</details>

<details>
<summary><strong>32. [C] PoE (Power over Ethernet)</strong></summary>

- **1. 정의 (1줄)**: IEEE 802.3 기반 Cat5e 이상 이더넷 케이블 하나로 데이터와 DC 전력을 동시 전송하는 기술이다.
- **2. 구성도 (네모 3개)**: `[PSE 탐지·분류]  →  [Ethernet 전력·데이터 전송]  →  [PD 수전·동작]`
- **3. 키워드 (3개)**: `PSE/PD` · `IEEE 802.3af/at/bt` · `전력 클래스 협상`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/poe-power-over-ethernet" >}})

</details>

<details>
<summary><strong>33. [C] 네트워크 프로토콜 기본 개념</strong></summary>

- **1. 정의 (1줄)**: 이기종 통신 개체 간에 오류 없이 데이터를 송수신하기 위해 사전에 합의한 규칙과 절차의 집합이다.
- **2. 구성도 (네모 3개)**: `[송신 데이터]  →  [Syntax·Semantics·Timing·캡슐화]  →  [계층 간 통신]`
- **3. 키워드 (3개)**: `Syntax/Semantics/Timing` · `캡슐화` · `흐름제어`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/network-protocol-basics" >}})

</details>

<details>
<summary><strong>34. [C] 디지털 계위 (PDH·SDH·SONET)</strong></summary>

- **1. 정의 (1줄)**: 여러 통신 채널을 계층적으로 다중화해 고속 전송하는 광통신망 표준 체계이다.
- **2. 구성도 (네모 3개)**: `[PDH → SDH 계위 발전]  →  [PDH]  →  [SDH]`
- **3. 키워드 (3개)**: `준동기(Plesiochronous)` · `STM-1(155.52Mbps)` · `STS-1/OC-1`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/digital-hierarchy-pdh-sdh" >}})

</details>

<details>
<summary><strong>35. [C] 매터 (Matter) 스마트홈 연결 표준</strong></summary>

- **1. 정의 (1줄)**: 애플·구글·아마존·삼성 등이 참여하는 CSA가 제정한 IPv6 기반 통합 스마트홈 표준이다.
- **2. 구성도 (네모 3개)**: `[스마트홈 기기]  →  [Matter·IPv6·공통 데이터모델]  →  [멀티벤더 상호운용]`
- **3. 키워드 (3개)**: `Matter(매터)` · `CSA` · `IPv6`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/matter-smart-home-standard" >}})

</details>

<details>
<summary><strong>36. [C] 차등적 맨체스터 부호화</strong></summary>

- **1. 정의 (1줄)**: 비트 구간 중앙이 아니라 구간 시작(경계) 시점의 전이 여부로 0과 1을 상대적으로 구분하는 디지털 부호화 방식이다.
- **2. 구성도 (네모 3개)**: `[중앙전이]  →  [경계전이]  →  [극성반전 강인성]`
- **3. 키워드 (3개)**: `자체동기화(Self-clocking)` · `극성 독립성` · `DC 성분 제거`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/differential-manchester-encoding" >}})

</details>

<details>
<summary><strong>37. [C] 채널용량과 샤논 정리</strong></summary>

- **1. 정의 (1줄)**: 잡음이 있는 채널에서 달성 가능한 최대 정보 전송 속도(채널 용량)를 정의하는 정보이론의 기본 정리이다.
- **2. 구성도 (네모 3개)**: `[대역폭 B·SNR]  →  [C=B log₂(1+S/N)]  →  [이론적 최대 전송률]`
- **3. 키워드 (3개)**: `C=B×log₂(1+S/N)` · `소스코딩/채널코딩/정보용량 정리` · `Shannon Limit`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/shannon-channel-capacity" >}})

</details>

<details>
<summary><strong>38. [C] 회선교환과 패킷교환</strong></summary>

- **1. 정의 (1줄)**: 통신망에서 경로와 대역폭을 할당하는 2대 교환 방식이다. 통신 전 전용 물리 경로를 예약하는 회선교환(Circuit)과, 데이터를 패킷 단위로 분할해 동적으로 공유 전달하는 패킷교환(Packet)으로 나뉜다.
- **2. 구성도 (네모 3개)**: `[회선교환]  ↔  [패킷교환]  →  [비교축: 대역폭·지연·신뢰성]`
- **3. 키워드 (3개)**: `전용회선 예약` · `가상회선 vs 데이터그램` · `실시간 트래픽`
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/circuit-packet-switching" >}})

</details>
