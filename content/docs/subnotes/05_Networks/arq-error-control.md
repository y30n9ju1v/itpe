---
title: "오류 제어 및 ARQ"
date: 2026-07-11T11:19:35+09:00
tags: ["네트워크", "에러제어", "ARQ", "FEC", "BEC", "GoBackN", "SelectiveRepeat", "HARQ", "서브노트"]
draft: false
past_exam_refs: ["PEIM 137회·PEIM 138회 (arq-error-control)", "PEIM 137회 (congestion-control-sliding-window)"]
core_topic_refs: ["nw/topic4-1"]
source_status: "기출+핵토 통합"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 오류 제어 및 ARQ 서브노트

> **두음 머리에 박기 🧠**
> - **전·후 / 정·고·셀** (복구 분류: **전**FEC·**후**BEC(ARQ) / ARQ 3종: **정**지대기·**고**백엔·**셀**렉티브 리피트)
> - **체·해·씨** (오류 코드: **체**크섬, 단일비트 정정 **해**밍코드, 다항식 검출 **씨**RC)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **오류 제어(Error Control) 및 자동 재전송 요구(ARQ)** |
| **정의** | 전송 중 비트 오류·패킷 유실 발생 시 수신측이 역방향 피드백으로 재전송을 요청해 복구하는 **후방향 오류 제어(BEC)** 기반 **ARQ**와, 추가 부호로 자체 복구하는 **FEC** 체계이다. |
| **키워드** | FEC vs BEC, Stop-and-Wait/GBN/SR ARQ, CRC, 해밍코드, HARQ(CC/IR) |
| **개념도** | `[GBN]` 1,2(유실),3,4 전송 → NAK 2 → **2,3,4 일괄 재전송** (수신버퍼 1)<br>`[SR]` 1,2(유실),3,4 전송 → NAK 2 → **2만 선별 재전송** (수신버퍼·재정렬큐) |
| **구성요소** | 1. **FEC vs BEC**: FEC는 해밍코드·LDPC 등 여분 비트로 수신측 자체 정정 / BEC는 CRC 검출 후 ARQ 재전송 복구<br>2. **ARQ 3종**: Stop-and-Wait(1개씩 확인), Go-Back-N(오류 이후 전체 재전송), Selective Repeat(오류 프레임만 재전송)<br>3. **CRC 계산**: 데이터 뒤 (디바이더길이-1)개 0 추가 → 생성다항식 모듈로-2(XOR) 나눗셈 → 나머지=FCS(수신측 나머지 0이면 정상)<br>4. **해밍코드**: 2ⁿ 위치(1,2,4,8…) 패리티 배치 → 오류 시 신드롬 이진수(s8s4s2s1)가 오류 비트 위치 지시·반전(1비트 정정) |
| **비교** | **Go-Back-N (GBN)**<br>- 오류 이후 전체 재전송(대역폭 낭비), 수신버퍼 1개, 구현 단순<br><br>**Selective Repeat (SR)**<br>- 오류 프레임만 선별 재전송(고효율), 송신윈도우 크기 수신버퍼·재정렬 필요 |
| **차별화** | 1. **[표준 권고] 5G HARQ(FEC+ARQ 결합)**: 물리계층 LDPC(FEC)+RLC ARQ 병합으로 무선 초기오류 고속복구 및 재전송 최소화<br>2. **[표준 권고] 신호합성 CC vs IR**: Chase Combining(손상패킷 버퍼 합성→SNR 향상) / Incremental Redundancy(추가 패리티만 재전송→대역폭 절감) |
