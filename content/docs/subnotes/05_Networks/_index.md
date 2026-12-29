---
bookCollapseSection: true
title: "네트워크"
---

# 네트워크 서브노트 (38개)

> **분포**: **A급 13개** · B급 13개 · C급 12개 *(A급 우선 정렬)*

| 번호 | 등급 | 토픽명 | 정의 |
| :---: | :---: | :--- | :--- |
| 1 | **A** | [5G/6G 이동통신 아키텍처]({{< relref "/docs/subnotes/05_Networks/cellular-slicing-sba" >}}) | 코어망 제어평면을 마이크로서비스화해 HTTP/2 REST API로 연동하는 **SBA**와, 단일 물리망을 SDN/NFV로 가상 분할해 광·저·다 SLA를 보장하는 **네트워크 슬라이싱**이다. |
| 2 | **A** | [AI-Native 6G 및 촉각 인터넷]({{< relref "/docs/subnotes/05_Networks/ai-native-6g-tactile-internet" >}}) | 설계 단계부터 AI를 내재화해 자율 최적화하는 6G 핵심 개념 **AI-Native Network**와, 1ms 이하 초저지연·초고신뢰 실시간 촉각 상호작용을 구현하는 ITU-T **촉각 인터넷**이다. |
| 3 | **A** | [HDLC 데이터링크 프로토콜]({{< relref "/docs/subnotes/05_Networks/hdlc-protocol" >}}) | ISO 13239 비트 지향 동기식 데이터링크 프로토콜로, 전·반이중 링크에서 오류·흐름·순서 제어를 제공하며 PPP·X.25·Frame Relay의 기반이 된다. |
| 4 | **A** | [MODBUS 산업용 통신 프로토콜]({{< relref "/docs/subnotes/05_Networks/modbus-protocol" >}}) | 1979년 Modicon이 개발한 산업용 오픈 표준 통신 프로토콜로, PLC·센서·액추에이터 등 ICS·SCADA 장치 간 데이터를 마스터-슬레이브 폴링 방식으로 교환한다. |
| 5 | **A** | [NAT(Network Address Translation) 핵심 기능]({{< relref "/docs/subnotes/05_Networks/nat" >}}) | RFC 1918 사설 IP(10.x·172.16.x·192.168.x)와 공인 IP를 상호 변환해 IPv4 주소 부족을 해소하고 외부 인터넷 접속을 제공하는 기술이다. |
| 6 | **A** | [OSI 7계층 및 TCP Handshake]({{< relref "/docs/subnotes/05_Networks/osi-tcp-handshake" >}}) | 통신 과정을 7단계로 표준화한 **OSI 7계층**과, TCP 논리 연결을 수립·해제하는 **3-Way / 4-Way Handshake**이다. |
| 7 | **A** | [Open RAN (개방형 무선 접속망)]({{< relref "/docs/subnotes/05_Networks/open-ran-architecture" >}}) | 벤더 종속적 폐쇄형 기지국(RAN)을 HW·SW로 분리하고, 개방형 표준 인터페이스와 AI 기반 RIC를 도입해 멀티벤더 상호운용성을 확보한 차세대 무선망이다. |
| 8 | **A** | [TCP/UDP/SCTP 전송계층 프로토콜 비교]({{< relref "/docs/subnotes/05_Networks/transport-tcp-udp-sctp" >}}) | 신뢰성 **TCP**, 저지연 **UDP**, 멀티스트리밍·멀티호밍으로 HoL 블로킹과 단일 경로 장애를 해결한 메시지 지향 **SCTP**(RFC 9260) 체계이다. |
| 9 | **A** | [개방형 API 및 SOAP/REST]({{< relref "/docs/subnotes/05_Networks/open-api-soap-rest" >}}) | 서비스 기능을 외부에 공개하는 **Open API**와, 이를 구현하는 XML 프로토콜 **SOAP** 및 HTTP 자원 중심 아키텍처 **REST**이다. |
| 10 | **A** | [네트워크 스위치 유형과 L4/L7 스위치]({{< relref "/docs/subnotes/05_Networks/network-switch" >}}) | 수신 패킷의 목적지 주소를 분석해 해당 포트로만 선택 전달하고 포트별 충돌 도메인을 분리하는 중계 장비로, 분석 계층에 따라 L2~L7로 구분한다. |
| 11 | **A** | [다중 접근 프로토콜]({{< relref "/docs/subnotes/05_Networks/multiple-access" >}}) | 공유 매체를 다수 장치가 공정·효율적으로 쓰도록 채널 접근을 조율하는 데이터링크 프로토콜로, 임의·제어·채널화 3방식으로 나뉜다. |
| 12 | **A** | [라우팅 프로토콜 분류 및 알고리즘]({{< relref "/docs/subnotes/05_Networks/routing-protocol" >}}) | L3 라우터 간 경로 정보를 동적 교환해 최적 경로를 계산하는 체계로, AS 내부 **IGP**(RIP·OSPF)와 AS 간 **EGP**(BGP) 및 멀티캐스트(PIM·IGMP)로 구성된다. |
| 13 | **A** | [오류 제어 및 ARQ]({{< relref "/docs/subnotes/05_Networks/arq-error-control" >}}) | 전송 중 비트 오류·패킷 유실 발생 시 수신측이 역방향 피드백으로 재전송을 요청해 복구하는 **후방향 오류 제어(BEC)** 기반 **ARQ**와, 추가 부호로 자체 복구하는 **FEC** 체계이다. |
| 14 | B | [ARP와 보안 취약점]({{< relref "/docs/subnotes/05_Networks/arp" >}}) | IP 주소를 브로드캐스트로 질의해 대응하는 MAC 주소를 획득하는 데이터링크 계층 주소 변환 프로토콜이다. 확보한 IP-MAC 매핑을 ARP 캐시에 임시 저장해 불필요한 반복 질의를 방지한다. |
| 15 | B | [DNS 및 DNSSEC 보안]({{< relref "/docs/subnotes/05_Networks/dns-dnssec" >}}) | 도메인 이름을 IP 주소로 매핑하는 **DNS**와, 캐시 포이즈닝(스푸핑) 공격을 방어하기 위해 공개키 전자서명을 도입해 응답 데이터의 무결성과 출처를 검증하는 보안 표준 **DNSSEC**이다. |
| 16 | B | [IPv6 헤더구조와 IPv4 전환 방안]({{< relref "/docs/subnotes/05_Networks/ipv6" >}}) | 128비트 주소 체계로 사실상 무한한 주소 공간을 제공하며 보안·QoS·자동설정을 기본 탑재한 차세대 인터넷 프로토콜이다. IPv4의 주소 고갈과 헤더 복잡성, 보안 한계를 근본적으로 해결한다. |
| 17 | B | [QoS 스케줄링, 모델, 측정요소]({{< relref "/docs/subnotes/05_Networks/qos-architecture" >}}) | 트래픽 유형별 지연·지터·손실·대역폭을 보장하기 위한 패킷 처리 우선순위와 자원 관리 체계이다. 분류·마킹·큐잉·혼잡회피·쉐이핑과 폴리싱 순서로 계층 적용한다. |
| 18 | B | [TLS 1.2 취약점과 TLS 1.3 개선사항]({{< relref "/docs/subnotes/05_Networks/tls-1-2-vs-1-3" >}}) | 인터넷 통신의 기밀성·무결성·인증을 보장하는 보안 프로토콜이다. 레거시 암호 스위트 허용과 2-RTT 구조인 TLS 1.2에서, **AEAD 전용·1-RTT·(EC)DHE 기본화**를 채택한 **RFC 8446 기반 TLS 1.3**으로 전환이 권고된다(RFC 9325). |
| 19 | B | [VXLAN (Virtual eXtensible LAN)]({{< relref "/docs/subnotes/05_Networks/vxlan-network-virtualization" >}}) | 기존 VLAN의 4,094개 세그먼트 한계와 L2 브로드캐스트 제약을 극복하는 네트워크 가상화 기술(RFC 7348)이다. L2 프레임을 L3 UDP 패킷으로 캡슐화(MAC-in-UDP)해 대규모 클라우드 L2 오버레이를 구현한다. |
| 20 | B | [WiFi 7 및 차세대 무선 표준]({{< relref "/docs/subnotes/05_Networks/wifi7-standard" >}}) | 최대 46Gbps 속도와 극저지연을 실현하는 7세대 무선 규격 **WiFi 7**과, 속도 경쟁을 넘어 밀집 환경에서 초고신뢰성(Ultra High Reliability) 확보에 초점을 둔 차세대 **WiFi 8** 무선랜 표준 기술이다. |
| 21 | B | [ZSM 및 IBN 기반 자율 네트워크]({{< relref "/docs/subnotes/05_Networks/zsm-ibn-autonomous-network" >}}) | 인간 개입 없이 AI·ML로 망을 자율 운영·치유하는 ETSI 표준 **ZSM**과, 관리자의 비즈니스 의도(Intent)를 정책으로 자동 변환·배포·검증하는 **IBN**으로, 5G·6G 완전 자율 운영을 위해 연계된다. |
| 22 | B | [멀티미디어 스트리밍 프로토콜]({{< relref "/docs/subnotes/05_Networks/multimedia-streaming-protocols" >}}) | 오디오와 영상 데이터를 실시간(Live) 또는 주문형(VOD)으로 전송하기 위한 네트워크 통신 규약이다. 전송 계층 특성, 허용 지연 시간, 플랫폼 호환성에 따라 적합한 프로토콜을 선택한다. |
| 23 | B | [서브네팅 및 VLSM/CIDR]({{< relref "/docs/subnotes/05_Networks/subnetting-vlsm" >}}) | 고정 IP 클래스 낭비를 막기 위해 호스트 비트를 빌려 분할하는 **서브네팅**, 가변 크기 마스크를 적용하는 **VLSM**, 비트 단위로 네트워크를 통합·분할하는 **CIDR** 기술이다. |
| 24 | B | [소프트웨어 정의 네트워크 SDN/NFV]({{< relref "/docs/subnotes/05_Networks/sdn-nfv-architecture" >}}) | 제어부(Control)와 전송부(Data)를 분리해 소프트웨어로 망을 유연하게 통제하는 **SDN**과, 전용 네트워크 장비 기능을 범용 x86 서버 가상머신(VNF)으로 구동하는 **NFV** 기술이다. |
| 25 | B | [슬라이딩 윈도우 및 혼잡 제어]({{< relref "/docs/subnotes/05_Networks/sliding-window-congestion" >}}) | 송·수신 단말 간 처리 속도 차이를 조율하는 **흐름 제어(정·슬)**와, 중간 라우터와 네트워크 정체를 예방하기 위해 송신율을 동적으로 조절하는 **혼잡 제어(슬·회·임·빠)** 기술이다. |
| 26 | B | [트래픽 폴리싱과 트래픽 쉐이핑]({{< relref "/docs/subnotes/05_Networks/traffic-policing-shaping" >}}) | QoS 구현을 위한 네트워크 트래픽 제어 기법이다. 폴리싱은 허용 대역폭을 초과한 트래픽을 즉시 드롭·마킹하고, 쉐이핑은 버퍼에 지연 저장해 전송 속도를 평탄화(Smoothing)한다. |
| 27 | C | [5G 특화망 (이음 5G)]({{< relref "/docs/subnotes/05_Networks/5g-private-network" >}}) | 이동통신사가 아닌 개별 기업·기관이 건물이나 산업단지 등 한정 구역에 자체 구축·운영하는 5G 네트워크이다. 전국망과 분리되어 스마트팩토리·병원·항만 등 산업별 요구에 맞춰 독립 설계한다. |
| 28 | C | [Ad-hoc 네트워킹 라우팅 프로토콜]({{< relref "/docs/subnotes/05_Networks/adhoc-manet-routing" >}}) | 기지국이나 AP 같은 고정 인프라 없이 단말들이 직접 라우터 역할을 수행하며 멀티홉으로 연결되는 분산형 무선 네트워크이다. IEEE 802.11 기반의 MANET이 대표적인 형태이다. |
| 29 | C | [CDN 동작원리와 캐싱]({{< relref "/docs/subnotes/05_Networks/cdn" >}}) | 전 세계 분산 엣지 서버(PoP)에 콘텐츠를 캐싱해 사용자와 가까운 위치에서 빠르게 전송하는 분산 네트워크이다. DNS 기반 최적 PoP 선택과 HTTP 캐시 제어 헤더로 캐싱을 관리한다. |
| 30 | C | [DHCP 구조와 동작]({{< relref "/docs/subnotes/05_Networks/dhcp" >}}) | IP 주소·서브넷·게이트웨이·DNS 등 네트워크 구성 정보를 클라이언트에 자동으로 동적 할당하는 응용 계층 프로토콜이다. UDP 포트 67(서버)과 68(클라이언트)을 사용하는 RFC 2131 표준이다. |
| 31 | C | [HTTP 프로토콜과 QUIC]({{< relref "/docs/subnotes/05_Networks/http-quic" >}}) | 클라이언트와 서버 간 하이퍼텍스트를 전송하는 무상태(Stateless) 요청-응답 프로토콜이다. TCP 기반 HTTP/1.1·2의 HOL Blocking을 극복하기 위해 UDP 기반 QUIC을 채택한 HTTP/3(RFC 9114)로 진화했다. |
| 32 | C | [PoE (Power over Ethernet)]({{< relref "/docs/subnotes/05_Networks/poe-power-over-ethernet" >}}) | IEEE 802.3 기반 Cat5e 이상 이더넷 케이블 하나로 데이터와 DC 전력을 동시 전송하는 기술이다. IP 카메라·무선 AP·IP 폰 등을 별도 전원 없이 구동해 배선 비용과 설치 복잡도를 줄인다. |
| 33 | C | [네트워크 프로토콜 기본 개념]({{< relref "/docs/subnotes/05_Networks/network-protocol-basics" >}}) | 이기종 통신 개체 간에 오류 없이 데이터를 송수신하기 위해 사전에 합의한 규칙과 절차의 집합이다. 데이터 형식(구문), 제어 의미(의미), 전송 속도 및 순서(타이밍)의 3대 요소로 구성된다. |
| 34 | C | [디지털 계위 (PDH·SDH·SONET)]({{< relref "/docs/subnotes/05_Networks/digital-hierarchy-pdh-sdh" >}}) | 여러 통신 채널을 계층적으로 다중화해 고속 전송하는 광통신망 표준 체계이다. 준동기 방식인 **PDH**에서 완전 동기 방식인 국제 표준 **SDH**와 북미 표준 **SONET**으로 발전했다. |
| 35 | C | [매터 (Matter) 스마트홈 연결 표준]({{< relref "/docs/subnotes/05_Networks/matter-smart-home-standard" >}}) | 애플·구글·아마존·삼성 등이 참여하는 CSA가 제정한 IPv6 기반 통합 스마트홈 표준이다. 생태계 간 파편화를 해소하고 이기종 IoT 기기의 상호운용성과 로컬 제어를 보장하는 응용 계층 규격이다. |
| 36 | C | [차등적 맨체스터 부호화]({{< relref "/docs/subnotes/05_Networks/differential-manchester-encoding" >}}) | 비트 구간 중앙이 아니라 구간 시작(경계) 시점의 전이 여부로 0과 1을 상대적으로 구분하는 디지털 부호화 방식이다. 표준 맨체스터의 변형이며 토큰링(IEEE 802.5) 등에 사용된다. |
| 37 | C | [채널용량과 샤논 정리]({{< relref "/docs/subnotes/05_Networks/shannon-channel-capacity" >}}) | 잡음이 있는 채널에서 달성 가능한 최대 정보 전송 속도(채널 용량)를 정의하는 정보이론의 기본 정리이다. C = B × log₂(1+S/N) 공식으로 표현되며 디지털 통신 설계의 이론적 상한을 제시한다. |
| 38 | C | [회선교환과 패킷교환]({{< relref "/docs/subnotes/05_Networks/circuit-packet-switching" >}}) | 통신망에서 경로와 대역폭을 할당하는 2대 교환 방식이다. 통신 전 전용 물리 경로를 예약하는 회선교환(Circuit)과, 데이터를 패킷 단위로 분할해 동적으로 공유 전달하는 패킷교환(Packet)으로 나뉜다. |
