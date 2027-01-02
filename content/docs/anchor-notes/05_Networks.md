---
title: "네트워크 앵커노트"
weight: 5
tags: ["앵커노트", "네트워크", "백지훈련", "1교시"]
draft: false
---

# 네트워크 — 3줄 앵커노트 (41개)

> **분포**: **A급 14개** · B급 15개 · C급 12개  
> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 (1줄) ② 구성도 (네모 3개) ③ 키워드 (3개)**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(두음과 상세 답안은 링노트·서브노트 참고)*

## A급 — 매일 2분 착화 (최우선) (14개)

반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요.

<details id="05_Networks_cellular-slicing-sba">
<summary><strong>01. [A] 5G/6G 이동통신 아키텍처</strong></summary>

- **1. 정의 (1줄)**: 5G SBA는 코어망 기능을 서비스로 연결하고, 슬라이싱은 공유 인프라에서 서비스별 논리망을 제공한다.
- **2. 구성도 (네모 3개)**: `[eMBB·URLLC·mMTC 요구]  →  [SBA Core·Slice·MEC]  →  [서비스별 가상망]`
- **3. 키워드 (3개)**: `eMBB/URLLC/mMTC` · `SBA(AMF/SMF/UPF/NRF)` · `Network Slicing`
- **관련 교재**: {{< book-chapter "05_Networks" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/cellular-slicing-sba" >}})

</details>

<details id="05_Networks_ai-native-6g-tactile-internet">
<summary><strong>02. [A] AI-Native 6G 및 촉각 인터넷</strong></summary>

- **1. 정의 (1줄)**: AI-Native 6G는 망 설계에 AI를 내재화하며, 촉각 인터넷은 낮은 지연과 높은 신뢰성의 촉각 교환을 지향한다.
- **2. 구성도 (네모 3개)**: `[센싱·초저지연 요구]  →  [AI-Native 6G·Digital Twin]  →  [촉각·실감 서비스]`
- **3. 키워드 (3개)**: `AI-RAN` · `디지털트윈` · `Near-RT RIC`
- **관련 교재**: {{< book-chapter "05_Networks" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/ai-native-6g-tactile-internet" >}})

</details>

<details id="05_Networks_hdlc-protocol">
<summary><strong>03. [A] HDLC 데이터링크 프로토콜</strong></summary>

- **1. 정의 (1줄)**: HDLC는 비트 지향 프레임으로 동기식 링크에서 데이터와 오류·흐름 제어 정보를 전달하는 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[상위 데이터]  →  [Flag·Address·Control·FCS]  →  [동기식 링크 전송]`
- **3. 키워드 (3개)**: `Flag(0x7E)` · `비트 스터핑` · `I/S/U-Frame`
- **관련 교재**: {{< book-chapter "05_Networks" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/hdlc-protocol" >}})

</details>

<details id="05_Networks_modbus-protocol">
<summary><strong>04. [A] MODBUS 산업용 통신 프로토콜</strong></summary>

- **1. 정의 (1줄)**: Modbus는 산업 장치 간 레지스터와 코일 데이터를 요청·응답으로 읽고 쓰는 통신 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[Master 요청]  →  [MODBUS Function·Register]  →  [Slave 응답·제어]`
- **3. 키워드 (3개)**: `마스터-슬레이브` · `RTU/ASCII/TCP(502)` · `4대 레지스터`
- **관련 교재**: {{< book-chapter "05_Networks" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/modbus-protocol" >}})

</details>

<details id="05_Networks_nat">
<summary><strong>05. [A] NAT(Network Address Translation) 핵심 기능</strong></summary>

- **1. 정의 (1줄)**: NAT는 네트워크 경계에서 패킷의 IP 주소를 변환하며, NAPT는 포트도 변환해 공인 주소를 공유한다.
- **2. 구성도 (네모 3개)**: `[사설망 192.168.1.10]  →  [NAT 라우터]  →  [공인 인터넷]`
- **3. 키워드 (3개)**: `Static/Dynamic NAT` · `PAT(NAPT)` · `SNAT/DNAT`
- **관련 교재**: {{< book-chapter "05_Networks" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/nat" >}})

</details>

<details id="05_Networks_open-ran-architecture">
<summary><strong>06. [A] Open RAN (개방형 무선 접속망)</strong></summary>

- **1. 정의 (1줄)**: 벤더 종속적 폐쇄형 기지국(RAN)을 HW·SW로 분리하고, 개방형 표준 인터페이스와 AI 기반 RIC를 도입해 멀티벤더 상호운용성을 확보한 차세대 무선망이다.
- **2. 구성도 (네모 3개)**: `[RU·DU·CU 분리]  →  [O-RAN Open Interface·RIC]  →  [멀티벤더·지능화 RAN]`
- **3. 키워드 (3개)**: `O-RAN Alliance` · `O-RU/O-DU/O-CU` · `Open Fronthaul(7.2x)`
- **관련 교재**: {{< book-chapter "05_Networks" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/open-ran-architecture" >}})

</details>

<details id="05_Networks_transport-tcp-udp-sctp__2">
<summary><strong>07. [A] SCTP (Stream Control Transmission Protocol)</strong></summary>

- **1. 정의 (1줄)**: SCTP는 메시지 경계를 보존하면서 멀티스트리밍과 멀티호밍을 지원하는 신뢰성 전송 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[4단계 연결·쿠키] → [멀티스트리밍·멀티호밍] → [스트림 간 HOL 완화·경로 장애 대응]`
- **3. 키워드 (3개)**: `RFC 9260` · `멀티스트리밍·HOL 완화` · `멀티호밍·경로 장애 대응`
- **관련 교재**: {{< book-chapter "05_Networks" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/transport-tcp-udp-sctp" >}})

</details>

<details id="05_Networks_osi-tcp-handshake__2">
<summary><strong>08. [A] TCP 3-Way / 4-Way Handshake</strong></summary>

- **1. 정의 (1줄)**: TCP는 SYN·ACK로 연결을 수립하고, 정상 종료 시 양방향의 송신을 FIN·ACK로 닫는다.
- **2. 구성도 (네모 3개)**: `[수립: SYN → SYN+ACK → ACK] → [정상 종료: 양방향 FIN·ACK] → [TIME_WAIT: 지연 세그먼트 처리]`
- **3. 키워드 (3개)**: `SYN/ACK/FIN` · `TIME_WAIT(2MSL)` · `SYN Flooding`
- **관련 교재**: {{< book-chapter "05_Networks" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/osi-tcp-handshake" >}})

</details>

<details id="05_Networks_transport-tcp-udp-sctp__1">
<summary><strong>09. [A] TCP vs UDP 전송계층 프로토콜</strong></summary>

- **1. 정의 (1줄)**: TCP는 연결형 신뢰성 바이트 스트림을, UDP는 비연결형 데이터그램 전송을 제공한다.
- **2. 구성도 (네모 3개)**: `[TCP: 연결·순서·재전송] ↔ [UDP: 비연결·데이터그램] / [비교축: 신뢰성·순서·메시지 경계]`
- **3. 키워드 (3개)**: `연결지향(TCP) vs 비연결(UDP)` · `흐름/혼잡제어` · `HOL Blocking`
- **관련 교재**: {{< book-chapter "05_Networks" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/transport-tcp-udp-sctp" >}})

</details>

<details id="05_Networks_open-api-soap-rest">
<summary><strong>10. [A] 개방형 API 및 SOAP/REST</strong></summary>

- **1. 정의 (1줄)**: 서비스 기능을 외부에 공개하는 Open API와, 이를 구현하는 XML 프로토콜 SOAP 및 HTTP 자원 중심 아키텍처 REST이다.
- **2. 구성도 (네모 3개)**: `[클라이언트]  →  [API Gateway]  →  [SOAP / REST]`
- **3. 키워드 (3개)**: `WSDL` · `WS-Security` · `REST 6제약`
- **관련 교재**: {{< book-chapter "05_Networks" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/open-api-soap-rest" >}})

</details>

<details id="05_Networks_network-switch">
<summary><strong>11. [A] 네트워크 스위치 유형과 L4/L7 스위치</strong></summary>

- **1. 정의 (1줄)**: 네트워크 스위치는 계층별 헤더나 메시지 정보를 기준으로 전달 포트나 백엔드 서버를 선택한다.
- **2. 구성도 (네모 3개)**: `[L4: IP·TCP/UDP 포트] ↔ [L7: HTTP 경로·헤더] / [비교축: 전달 기준·부하분산]`
- **3. 키워드 (3개)**: `L2: MAC 학습` · `L4: IP·포트 기반 분산` · `L7: 콘텐츠 기반 라우팅`
- **관련 교재**: {{< book-chapter "05_Networks" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/network-switch" >}})

</details>

<details id="05_Networks_multiple-access">
<summary><strong>12. [A] 다중 접근 프로토콜</strong></summary>

- **1. 정의 (1줄)**: 공유 매체를 다수 장치가 공정·효율적으로 쓰도록 채널 접근을 조율하는 데이터링크 프로토콜로, 임의·제어·채널화 3방식으로 나뉜다.
- **2. 구성도 (네모 3개)**: `[CSMA/CD]  →  [CSMA/CA]  →  [제어 접근]`
- **3. 키워드 (3개)**: `ALOHA` · `CSMA/CD` · `CSMA/CA(RTS/CTS)`
- **관련 교재**: {{< book-chapter "05_Networks" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/multiple-access" >}})

</details>

<details id="05_Networks_routing-protocol">
<summary><strong>13. [A] 라우팅 프로토콜 분류 및 알고리즘</strong></summary>

- **1. 정의 (1줄)**: 라우팅 프로토콜은 라우터 간 경로 정보를 교환하며, IGP는 AS 내부에서, BGP는 AS 간 경로 선택에 쓰인다.
- **2. 구성도 (네모 3개)**: `[네트워크 토폴로지]  →  [RIP·OSPF·IS-IS / BGP]  →  [최적경로·라우팅표]`
- **3. 키워드 (3개)**: `IGP vs EGP` · `RIP/OSPF/BGP` · `Bellman-Ford vs Dijkstra`
- **관련 교재**: {{< book-chapter "05_Networks" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/routing-protocol" >}})

</details>

<details id="05_Networks_arq-error-control">
<summary><strong>14. [A] 오류 제어 및 ARQ</strong></summary>

- **1. 정의 (1줄)**: ARQ는 피드백과 재전송으로 오류·손실을 복구하고, FEC는 부호의 중복 정보로 수신단에서 오류를 정정한다.
- **2. 구성도 (네모 3개)**: `[GBN]  →  [SR]  →  [FEC vs BEC]`
- **3. 키워드 (3개)**: `FEC vs BEC` · `Stop-and-Wait/GBN/SR ARQ` · `CRC`
- **관련 교재**: {{< book-chapter "05_Networks" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/arq-error-control" >}})

</details>

## B급 — 주 2~3회 확장 (15개)

정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다.

<details id="05_Networks_arp">
<summary><strong>15. [B] ARP와 보안 취약점</strong></summary>

- **1. 정의 (1줄)**: IP 주소를 브로드캐스트로 질의해 대응하는 MAC 주소를 획득하는 데이터링크 계층 주소 변환 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[ARP]  ↔  [NDP]  →  [비교축: 주소변환·질의방식·보안]`
- **3. 키워드 (3개)**: `ARP Request/Reply` · `Gratuitous ARP` · `RARP`
- **관련 교재**: {{< book-chapter "05_Networks" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/arp" >}})

</details>

<details id="05_Networks_dns-dnssec">
<summary><strong>16. [B] DNS 및 DNSSEC 보안</strong></summary>

- **1. 정의 (1줄)**: DNS는 이름에 대응하는 레코드를 조회하며, DNSSEC은 신뢰 기준점에서 이어지는 서명 검증으로 데이터의 출처와 무결성을 확인한다.
- **2. 구성도 (네모 3개)**: `[신뢰 기준점] → [DS·DNSKEY 신뢰 사슬] → [RRSIG로 레코드 집합 검증]`
- **3. 키워드 (3개)**: `재귀·반복 질의` · `신뢰 기준점` · `출처 인증·무결성`
- **관련 교재**: {{< book-chapter "05_Networks" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/dns-dnssec" >}})

</details>

<details id="05_Networks_subnetting-vlsm__1">
<summary><strong>17. [B] IP 서브네팅 (Subnetting)</strong></summary>

- **1. 정의 (1줄)**: IP 서브네팅은 주소 접두사를 늘려 한 네트워크를 더 작은 주소 대역으로 나누는 기법이다.
- **2. 구성도 (네모 3개)**: `[주소와 접두사 길이] → [네트워크 경계 계산] → [IPv4 일반 LAN 2ᴴ−2, 점대점 /31은 2개]`
- **3. 키워드 (3개)**: `서브넷 마스크` · `호스트 비트 H` · `IPv4 /31·/32 예외`
- **관련 교재**: {{< book-chapter "05_Networks" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/subnetting-vlsm" >}})

</details>

<details id="05_Networks_ipv6">
<summary><strong>18. [B] IPv6 헤더구조와 IPv4 전환 방안</strong></summary>

- **1. 정의 (1줄)**: 128비트 주소 체계로 사실상 무한한 주소 공간을 제공하며 보안·QoS·자동설정을 기본 탑재한 차세대 인터넷 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[IPv4]  ↔  [IPv6]  →  [비교축: 주소·헤더·단편화]`
- **3. 키워드 (3개)**: `128비트 주소` · `고정 40바이트 헤더` · `확장 헤더 체인`
- **관련 교재**: {{< book-chapter "05_Networks" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/ipv6" >}})

</details>

<details id="05_Networks_osi-tcp-handshake__1">
<summary><strong>19. [B] OSI 7계층 참조 모델</strong></summary>

- **1. 정의 (1줄)**: 이기종 시스템 간 상호운용성을 확보하기 위해 네트워크 통신 기능을 물리·데이터링크·네트워크·전송·세션·표현·응용의 7개 계층으로 표준화(ISO)한 참조 모델이다.
- **2. 구성도 (네모 3개)**: `[물·데·네·전·세·표·응]  →  [계층별 캡슐화·역캡슐화]  →  [이기종 상호운용성]`
- **3. 키워드 (3개)**: `물·데·네·전·세·표·응` · `캡슐화/역캡슐화` · `TCP/IP 4계층 비교`
- **관련 교재**: {{< book-chapter "05_Networks" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/osi-tcp-handshake" >}})

</details>

<details id="05_Networks_qos-architecture">
<summary><strong>20. [B] QoS 스케줄링, 모델, 측정요소</strong></summary>

- **1. 정의 (1줄)**: 트래픽 유형별 지연·지터·손실·대역폭을 보장하기 위한 패킷 처리 우선순위와 자원 관리 체계이다.
- **2. 구성도 (네모 3개)**: `[트래픽·SLA 요구]  →  [분류·큐잉·IntServ·DiffServ]  →  [지연·손실·대역폭 보장]`
- **3. 키워드 (3개)**: `PQ/WFQ/CBWFQ/LLQ` · `IntServ vs DiffServ` · `WRED`
- **관련 교재**: {{< book-chapter "05_Networks" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/qos-architecture" >}})

</details>

<details id="05_Networks_tls-1-2-vs-1-3">
<summary><strong>21. [B] TLS 1.2 취약점과 TLS 1.3 개선사항</strong></summary>

- **1. 정의 (1줄)**: TLS 1.3은 이전 버전의 낡은 알고리즘을 제거하고 AEAD를 사용하며 일반적인 새 연결의 협상을 1 RTT로 단축한다.
- **2. 구성도 (네모 3개)**: `[TLS 1.2]  ↔  [TLS 1.3]  →  [비교축: 암호스위트·키교환·핸드셰이크]`
- **3. 키워드 (3개)**: `TLS 1.2·1.3` · `AEAD` · `0-RTT 재전송 위험`
- **관련 교재**: {{< book-chapter "05_Networks" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/tls-1-2-vs-1-3" >}})

</details>

<details id="05_Networks_subnetting-vlsm__2">
<summary><strong>22. [B] VLSM (가변 길이 서브넷 마스크) & CIDR</strong></summary>

- **1. 정의 (1줄)**: VLSM은 서브넷 수요에 따라 접두사 길이를 다르게 정하고, CIDR은 클래스 경계 없이 주소를 할당하고 경로를 집계한다.
- **2. 구성도 (네모 3개)**: `[가변길이 마스크(VLSM)]  →  [CIDR Prefix(/n) 집계]  →  [주소절약·경로요약]`
- **3. 키워드 (3개)**: `Classless` · `가변 길이 마스크(VLSM)` · `CIDR Prefix(/24)`
- **관련 교재**: {{< book-chapter "05_Networks" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/subnetting-vlsm" >}})

</details>

<details id="05_Networks_vxlan-network-virtualization">
<summary><strong>23. [B] VXLAN (Virtual eXtensible LAN)</strong></summary>

- **1. 정의 (1줄)**: 기존 VLAN의 4,094개 세그먼트 한계와 L2 브로드캐스트 제약을 극복하는 네트워크 가상화 기술(RFC 7348)이다.
- **2. 구성도 (네모 3개)**: `[VM L2 프레임]  →  [L3 Underlay 망]  →  [수신 VTEP 역캡슐화]`
- **3. 키워드 (3개)**: `VXLAN` · `VNI(24-bit)` · `VTEP`
- **관련 교재**: {{< book-chapter "05_Networks" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/vxlan-network-virtualization" >}})

</details>

<details id="05_Networks_wifi7-standard">
<summary><strong>24. [B] WiFi 7 및 차세대 무선 표준</strong></summary>

- **1. 정의 (1줄)**: Wi-Fi 7은 지원 대역과 장비 조건에 따라 320 MHz 채널·4096-QAM·다중 링크 동작으로 전송 효율을 높인다.
- **2. 구성도 (네모 3개)**: `[밀집·고속 무선 요구]  →  [320MHz·4K-QAM·MLO]  →  [고처리량·저지연·신뢰성]`
- **3. 키워드 (3개)**: `320MHz` · `4096-QAM` · `MLO (Multi-Link Operation)`
- **관련 교재**: {{< book-chapter "05_Networks" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/wifi7-standard" >}})

</details>

<details id="05_Networks_zsm-ibn-autonomous-network">
<summary><strong>25. [B] ZSM 및 IBN 기반 자율 네트워크</strong></summary>

- **1. 정의 (1줄)**: ZSM은 통신 서비스 관리 전반의 자동화를, IBN은 업무 의도를 네트워크 정책으로 변환하고 준수 여부를 검증하는 방식을 다룬다.
- **2. 구성도 (네모 3개)**: `[비즈니스 Intent]  →  [IBN 번역·ZSM 폐루프 자동화]  →  [자율운영·최적화]`
- **3. 키워드 (3개)**: `Zero-touch` · `Self-Configuration/Optimization/Healing/Protection` · `Intent Layer`
- **관련 교재**: {{< book-chapter "05_Networks" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/zsm-ibn-autonomous-network" >}})

</details>

<details id="05_Networks_multimedia-streaming-protocols">
<summary><strong>26. [B] 멀티미디어 스트리밍 프로토콜</strong></summary>

- **1. 정의 (1줄)**: 스트리밍은 미디어를 받으며 재생하는 방식으로, HLS·DASH는 구간별 화질 선택을 지원하고 RTP는 실시간 전송에 사용된다.
- **2. 구성도 (네모 3개)**: `[콘텐츠 인코딩] → [HLS·DASH 또는 RTP] → [수신 버퍼·재생]`
- **3. 키워드 (3개)**: `RTMP` · `HLS(m3u8)` · `DASH(mpd)`
- **관련 교재**: {{< book-chapter "05_Networks" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/multimedia-streaming-protocols" >}})

</details>

<details id="05_Networks_sdn-nfv-architecture">
<summary><strong>27. [B] 소프트웨어 정의 네트워크 SDN/NFV</strong></summary>

- **1. 정의 (1줄)**: SDN은 네트워크 제어와 패킷 전달을 분리해 논리적으로 중앙화된 제어기에서 전달 정책을 프로그래밍한다.
- **2. 구성도 (네모 3개)**: `[서비스·정책 요구]  →  [SDN Controller·NFV MANO]  →  [프로그래머블 가상망]`
- **3. 키워드 (3개)**: `Control/Data Plane 분리` · `OpenFlow` · `North/Southbound API`
- **관련 교재**: {{< book-chapter "05_Networks" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/sdn-nfv-architecture" >}})

</details>

<details id="05_Networks_sliding-window-congestion">
<summary><strong>28. [B] 슬라이딩 윈도우 및 혼잡 제어</strong></summary>

- **1. 정의 (1줄)**: TCP는 수신 윈도우로 수신 측 여유를, 혼잡 윈도우로 망 상태를 반영해 확인 응답 전 전송할 수 있는 양을 제한한다.
- **2. 구성도 (네모 3개)**: `[수신 여유 rwnd] + [혼잡 제어 cwnd] → [미확인 데이터 상한 min(rwnd, cwnd)]`
- **3. 키워드 (3개)**: `Sliding Window (RWND)` · `Congestion Window (CWND)` · `Slow Start`
- **관련 교재**: {{< book-chapter "05_Networks" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/sliding-window-congestion" >}})

</details>

<details id="05_Networks_traffic-policing-shaping">
<summary><strong>29. [B] 트래픽 폴리싱과 트래픽 쉐이핑</strong></summary>

- **1. 정의 (1줄)**: 폴리싱은 초과 트래픽을 폐기하거나 재표시하고, 셰이핑은 큐에 저장해 전송 시점을 조절한다.
- **2. 구성도 (네모 3개)**: `[트래픽 폴리싱]  ↔  [트래픽 쉐이핑]  →  [비교축: 초과처리·지연·적용위치]`
- **3. 키워드 (3개)**: `CIR/PIR/CBS/TC` · `토큰 버킷` · `리키 버킷`
- **관련 교재**: {{< book-chapter "05_Networks" "4" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/traffic-policing-shaping" >}})

</details>

## C급 — 시험 직전 확인 (12개)

키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다.

<details id="05_Networks_5g-private-network">
<summary><strong>30. [C] 5G 특화망 (이음 5G)</strong></summary>

- **1. 정의 (1줄)**: 이동통신사가 아닌 개별 기업·기관이 건물이나 산업단지 등 한정 구역에 자체 구축·운영하는 5G 네트워크이다.
- **2. 구성도 (네모 3개)**: `[기업 전용구역]  →  [코어망]  →  [MEC 엣지서버]`
- **3. 키워드 (3개)**: `이음 5G` · `Standalone/하이브리드/위탁/공동사용형` · `RAN/5GC/UE/MEC 보안위협`
- **관련 교재**: {{< book-chapter "05_Networks" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/5g-private-network" >}})

</details>

<details id="05_Networks_adhoc-manet-routing">
<summary><strong>31. [C] Ad-hoc 네트워킹 라우팅 프로토콜</strong></summary>

- **1. 정의 (1줄)**: 기지국이나 AP 같은 고정 인프라 없이 단말들이 직접 라우터 역할을 수행하며 멀티홉으로 연결되는 분산형 무선 네트워크이다.
- **2. 구성도 (네모 3개)**: `[인프라 없는 이동노드]  →  [AODV·DSR·OLSR 경로탐색]  →  [동적 MANET 연결]`
- **3. 키워드 (3개)**: `MANET` · `Proactive(OLSR/DSDV)` · `Reactive(AODV/DSR)`
- **관련 교재**: {{< book-chapter "05_Networks" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/adhoc-manet-routing" >}})

</details>

<details id="05_Networks_cdn">
<summary><strong>32. [C] CDN 동작원리와 캐싱</strong></summary>

- **1. 정의 (1줄)**: 전 세계 분산 엣지 서버(PoP)에 콘텐츠를 캐싱해 사용자와 가까운 위치에서 빠르게 전송하는 분산 네트워크이다.
- **2. 구성도 (네모 3개)**: `[CDN]  ↔  [웹 가속기 / 로드밸런서]  →  [비교축: 주기능·위치·적용범위]`
- **3. 키워드 (3개)**: `PoP(Point of Presence)` · `Anycast` · `Push/Pull 캐싱`
- **관련 교재**: {{< book-chapter "05_Networks" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/cdn" >}})

</details>

<details id="05_Networks_dhcp">
<summary><strong>33. [C] DHCP 구조와 동작</strong></summary>

- **1. 정의 (1줄)**: DHCP는 서버가 클라이언트에 IP 주소를 임대하고 기본 게이트웨이·DNS 서버 등 네트워크 설정을 제공하는 프로토콜이다.
- **2. 구성도 (네모 3개)**: `[DHCPv4 Discover·Offer] → [Request·ACK] → [주소 사용·임대 갱신]`
- **3. 키워드 (3개)**: `DORA` · `Lease(임대)` · `Relay Agent`
- **관련 교재**: {{< book-chapter "05_Networks" "2" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/dhcp" >}})

</details>

<details id="05_Networks_http-quic">
<summary><strong>34. [C] HTTP 프로토콜과 QUIC</strong></summary>

- **1. 정의 (1줄)**: HTTP는 요청과 응답의 의미를 정의한다. HTTP/2는 TCP 연결에서, HTTP/3는 QUIC 연결에서 여러 스트림을 다중화한다.
- **2. 구성도 (네모 3개)**: `[HTTP/2: TCP] ↔ [HTTP/3: QUIC] → [손실 시 다른 스트림의 대기 여부]`
- **3. 키워드 (3개)**: `HOL Blocking` · `멀티플렉싱` · `HPACK/QPACK`
- **관련 교재**: {{< book-chapter "05_Networks" "3" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/http-quic" >}})

</details>

<details id="05_Networks_poe-power-over-ethernet">
<summary><strong>35. [C] PoE (Power over Ethernet)</strong></summary>

- **1. 정의 (1줄)**: IEEE 802.3 기반 Cat5e 이상 이더넷 케이블 하나로 데이터와 DC 전력을 동시 전송하는 기술이다.
- **2. 구성도 (네모 3개)**: `[PSE 탐지·분류]  →  [Ethernet 전력·데이터 전송]  →  [PD 수전·동작]`
- **3. 키워드 (3개)**: `PSE/PD` · `IEEE 802.3af/at/bt` · `전력 클래스 협상`
- **관련 교재**: {{< book-chapter "05_Networks" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/poe-power-over-ethernet" >}})

</details>

<details id="05_Networks_network-protocol-basics">
<summary><strong>36. [C] 네트워크 프로토콜 기본 개념</strong></summary>

- **1. 정의 (1줄)**: 이기종 통신 개체 간에 오류 없이 데이터를 송수신하기 위해 사전에 합의한 규칙과 절차의 집합이다.
- **2. 구성도 (네모 3개)**: `[송신 데이터]  →  [Syntax·Semantics·Timing·캡슐화]  →  [계층 간 통신]`
- **3. 키워드 (3개)**: `Syntax/Semantics/Timing` · `캡슐화` · `흐름제어`
- **관련 교재**: {{< book-chapter "05_Networks" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/network-protocol-basics" >}})

</details>

<details id="05_Networks_digital-hierarchy-pdh-sdh">
<summary><strong>37. [C] 디지털 계위 (PDH·SDH·SONET)</strong></summary>

- **1. 정의 (1줄)**: 여러 통신 채널을 계층적으로 다중화해 고속 전송하는 광통신망 표준 체계이다.
- **2. 구성도 (네모 3개)**: `[PDH → SDH 계위 발전]  →  [PDH]  →  [SDH]`
- **3. 키워드 (3개)**: `준동기(Plesiochronous)` · `STM-1(155.52Mbps)` · `STS-1/OC-1`
- **관련 교재**: {{< book-chapter "05_Networks" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/digital-hierarchy-pdh-sdh" >}})

</details>

<details id="05_Networks_matter-smart-home-standard">
<summary><strong>38. [C] 매터 (Matter) 스마트홈 연결 표준</strong></summary>

- **1. 정의 (1줄)**: 애플·구글·아마존·삼성 등이 참여하는 CSA가 제정한 IPv6 기반 통합 스마트홈 표준이다.
- **2. 구성도 (네모 3개)**: `[스마트홈 기기]  →  [Matter·IPv6·공통 데이터모델]  →  [멀티벤더 상호운용]`
- **3. 키워드 (3개)**: `Matter(매터)` · `CSA` · `IPv6`
- **관련 교재**: {{< book-chapter "05_Networks" "5" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/matter-smart-home-standard" >}})

</details>

<details id="05_Networks_differential-manchester-encoding">
<summary><strong>39. [C] 차등적 맨체스터 부호화</strong></summary>

- **1. 정의 (1줄)**: 비트 구간 중앙이 아니라 구간 시작(경계) 시점의 전이 여부로 0과 1을 상대적으로 구분하는 디지털 부호화 방식이다.
- **2. 구성도 (네모 3개)**: `[중앙전이]  →  [경계전이]  →  [극성반전 강인성]`
- **3. 키워드 (3개)**: `자체동기화(Self-clocking)` · `극성 독립성` · `DC 성분 제거`
- **관련 교재**: {{< book-chapter "05_Networks" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/differential-manchester-encoding" >}})

</details>

<details id="05_Networks_shannon-channel-capacity">
<summary><strong>40. [C] 채널용량과 샤논 정리</strong></summary>

- **1. 정의 (1줄)**: 잡음이 있는 채널에서 달성 가능한 최대 정보 전송 속도(채널 용량)를 정의하는 정보이론의 기본 정리이다.
- **2. 구성도 (네모 3개)**: `[대역폭 B·SNR]  →  [C=B log₂(1+S/N)]  →  [이론적 최대 전송률]`
- **3. 키워드 (3개)**: `C=B×log₂(1+S/N)` · `소스코딩/채널코딩/정보용량 정리` · `Shannon Limit`
- **관련 교재**: {{< book-chapter "05_Networks" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/shannon-channel-capacity" >}})

</details>

<details id="05_Networks_circuit-packet-switching">
<summary><strong>41. [C] 회선교환과 패킷교환</strong></summary>

- **1. 정의 (1줄)**: 회선교환은 통신 전에 전송 자원을 예약하고, 패킷교환은 데이터를 패킷으로 나누어 여러 흐름이 링크를 공유하게 한다.
- **2. 구성도 (네모 3개)**: `[회선교환]  ↔  [패킷교환]  →  [비교축: 대역폭·지연·신뢰성]`
- **3. 키워드 (3개)**: `전용회선 예약` · `가상회선 vs 데이터그램` · `실시간 트래픽`
- **관련 교재**: {{< book-chapter "05_Networks" "1" >}}
- **원문**: [서브노트 보기]({{< relref "/docs/subnotes/05_Networks/circuit-packet-switching" >}})

</details>
