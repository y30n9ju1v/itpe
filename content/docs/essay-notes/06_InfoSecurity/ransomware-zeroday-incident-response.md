---
title: "랜섬웨어·제로데이 통합 사고대응"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "랜섬웨어", "제로데이", "사고대응", "회복탄력성"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/ransomware-bpfdoor-zeroday", "/docs/subnotes/06_InfoSecurity/digital-forensics-principles"]
---

# 랜섬웨어·제로데이 통합 사고대응

> **출제 포인트**: 침투 차단만 강조하지 말고 탐지·격리·증거보존·업무복구·재발방지까지 시간축으로 구성한다.

## 1. 답안 개요

**정의**: 통합 사고대응은 알려지지 않은 취약점과 랜섬웨어의 침투·확산·암호화에 대비해 예방, 탐지, 대응, 복구, 사후개선을 일관된 절차와 지휘체계로 수행하는 활동이다.

## 2. 공격과 대응 매핑

```text
Initial Access → Execution → Privilege → Lateral → Exfiltration → Impact
   ASM/WAF       EDR       PAM        Segmentation   DLP          Backup
       └──── Detect → Triage → Contain → Eradicate → Recover ────┘
                              Evidence/Communication
```

## 3. 권장 목차

1. 위협 특성과 비즈니스 영향
2. 예방·대비 통제
3. 탐지·분석·격리 절차
4. 포렌식·복구·대외 커뮤니케이션
5. 회복탄력성 강화와 재발방지

## 4. 단계별 핵심 활동

| 단계 | 핵심 활동 | 주요 의사결정 |
| :--- | :--- | :--- |
| 준비 | 자산·연락망·Playbook·백업·훈련 | 중요업무·격리권한 |
| 탐지 | EDR/NDR/SIEM·위협헌팅·IoC/TTP | 실제사고·영향범위 |
| 격리 | 계정·호스트·세그먼트 차단 | 업무중단 vs 확산방지 |
| 제거 | 악성코드·지속성·취약점 조치 | 재이미징·가상패칭 |
| 복구 | Clean Room·단계복원·모니터링 | 복구 우선순위·신뢰성 |
| 개선 | RCA·통제보완·지표·훈련 | 구조적 원인 제거 |

## 5. 핵심 방어 전략

- 인터넷 노출 자산·계정·원격접속 최소화
- MFA·PAM·관리망 분리와 횡적이동 차단
- 패치 전에는 WAF/IPS 규칙·기능비활성화 등 가상패칭
- 불변·오프라인 백업과 정기 복원훈련
- 증거 원본 보존, 해시·Chain of Custody 유지
- 법무·개인정보·홍보·수사기관을 포함한 위기 커뮤니케이션

## 6. 결론

제로데이와 랜섬웨어는 완전 예방이 불가능하므로 침해 가정과 신속한 복구가 핵심이다. 평균탐지시간·격리시간·업무복구시간을 실측하고, 백업의 존재가 아닌 복구 가능성을 검증해야 한다.

## 연계 서브노트

- [랜섬웨어·BPFdoor·제로데이]({{< relref "/docs/subnotes/06_InfoSecurity/ransomware-bpfdoor-zeroday" >}})
- [디지털 포렌식 원칙]({{< relref "/docs/subnotes/06_InfoSecurity/digital-forensics-principles" >}})
