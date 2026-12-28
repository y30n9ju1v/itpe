---
title: "랜섬웨어·제로데이 통합 사고대응"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "RaaS_BPFdoor", "32110불변백업", "eBPF_Falco", "NIST800_61"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/ransomware-bpfdoor-zeroday", "/docs/subnotes/06_InfoSecurity/digital-forensics-principles"]
---

# 랜섬웨어·제로데이 통합 사고대응

> **출제 포인트**: RaaS 기반 다중협박 랜섬웨어와 리눅스 은닉 백도어 BPFdoor(매직패킷·BPF 소켓)의 공격 특성을 분석하고, eBPF/Falco 탐지, 3-2-1-1-0 불변 백업, KISA 118 신고, NIST SP 800-61 기반 통합 사고대응 체계를 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: RaaS 다중협박·제로데이·리눅스 은닉 백도어(BPFdoor)에 대비해 **eBPF/Falco 탐지·격리·3-2-1-1-0 불변복구·KISA 118 신고**를 NIST SP 800-61로 통합 운영하는 회복탄력성 체계.
- **핵심 논지**: 백업 삭제+삼중협박과 오픈 포트 없는 BPFdoor에 대응하려면 `eBPF/Falco 커널 탐지 + 3-2-1-1-0 불변백업·클린룸 복구 + NIST 800-61·24h KISA 118 신고`가 핵심임.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | RaaS·제로데이·BPFdoor 위협 고조 | 0.4p |
| II. 위협 분석 | RaaS 삼중협박, BPFdoor(매직패킷·BPF), 제로데이 | 0.8p |
| III. 탐지·복구·대응 | eBPF/Falco, 3-2-1-1-0 백업, NIST 800-61·118 신고 | 0.9p |
| IV. 쟁점과 개선방안 | 백업 잠복(클린룸), 리눅스 공백, 몸값·증거훼손 | 0.7p |
| V. 결론 | Assume Breach 기반 복구 중심 대응 제언 | 0.2p |

## 2. 핵심 도식

```text
[BPFdoor] 공격자─(매직패킷)─► NIC ─► [BPF 원시소켓(포트0·netstat우회·데몬위장)] → 방어: eBPF/Falco·bpftool
[NIST 800-61 r3(CSF 2.0)] ① 준비(3-2-1-1-0) → ② 탐지(eBPF/SIEM) → ③ 봉쇄·복구(망격리·RFC 3227·118 24h·클린룸) → ④ RCA
```

## 3. 핵심 전개

### 3.1 RaaS · BPFdoor · 제로데이 비교

| 위협 | 핵심 메커니즘 / 은닉성 | 대응 수단 |
| :--- | :--- | :--- |
| **RaaS** | 개발·제휴·IAB 분업, 삼중협박, LOLBins·AD 탈취·**백업 삭제** | **3-2-1-1-0**, MFA, EDR, 망분리 |
| **BPFdoor** | 커널 BPF 원시소켓 매직패킷→역접속, **포트 없음**·데몬 위장·RC4 | **eBPF/Falco/AIDE** `/proc`·소켓 탐지 |
| **제로데이** | 패치 미공개 취약점(VPN·방화벽), 시그니처 완전 우회 | 가상패치(WAF/IPS), 세분화 |

### 3.2 `3-2-1-1-0` 불변 백업 & 법정 신고·NIST SP 800-61

- **3-2-1-1-0**: 사본 **3** · 매체 **2** · 오프사이트 **1** · **오프라인/불변(WORM) 1**(관리자 탈취에도 삭제·암호화 차단) · 복구오류 **0**.
- **이원 신고**: **정보통신망법 §48조의3**(인지 **24h 이내** KISA **118**) + 개인정보 유출 시 **개보위(72h 이내)**.
- **NIST SP 800-61 rev.3**: NIST CSF 2.0(`Govern~Recover`) 전 주기와 통합.

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **백업 내부 잠복** | 장기 은닉(Dwell Time)으로 백업 이미지 오염 | **클린룸(Clean Room) 격리 복구** → EDR·IOC 검증 후 전환 |
| **리눅스 감시 공백** | 윈도우 중심 EDR로 리눅스 DB/서버 사각지대 | **eBPF/Falco**·auditd·커널 무결성 모니터링 전면 배포 |
| **몸값·증거 훼손** | 복호화 미보장·재공격, 급한 포맷으로 증거 소실 | 원칙적 **불지불** + **망격리·메모리덤프** 후 24h 내 118 신고 |

## 5. 차별화 및 결론

- **차별화**: ① `prctl`/`argv[0]` 위장에도 `/proc/<pid>/exe` 불일치·`ss -0`/`bpftool` RAW 소켓 탐지 ② `3-2-1`→**`3-2-1-1-0`** 진화 ③ **KISA 118(24h)+개보위(72h)** 법정 이원 신고 구분.
- **결론**: 조기 탐지(eBPF/Falco)·증거 보전·클린룸 불변 복구(3-2-1-1-0)와 NIST 800-61 상시 훈련이 회복탄력성의 본질이다.

## 연계 서브노트

- [랜섬웨어(RaaS), BPFdoor 백도어, 제로데이 취약점]({{< relref "/docs/subnotes/06_InfoSecurity/ransomware-bpfdoor-zeroday" >}})
- [디지털 포렌식 5대 원칙]({{< relref "/docs/subnotes/06_InfoSecurity/digital-forensics-principles" >}})
