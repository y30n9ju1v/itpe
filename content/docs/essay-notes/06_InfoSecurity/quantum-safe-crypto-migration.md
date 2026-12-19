---
title: "양자안전 암호 전환 전략"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "PQC", "QKD", "암호민첩성", "ML-KEM"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/06_InfoSecurity/ecc-pqc-quantum-cryptography", "/docs/subnotes/06_InfoSecurity/pki-digital-signature"]
---

# 양자안전 암호 전환 전략

> **출제 포인트**: PQC와 QKD를 대체재로 단순 비교하지 않고 적용 범위·전제·비용을 구분하며 Crypto Agility 중심 로드맵을 제시한다.

## 1. 답안 개요

**정의**: 양자안전 암호 전환은 양자컴퓨터가 위협하는 RSA·ECC 사용처를 식별하고, PQC·QKD·대칭키 강화와 암호민첩성을 조합해 장기간 기밀성과 인증 신뢰를 유지하는 활동이다.

## 2. 전환 구조

```text
[Crypto Inventory] → [데이터 수명·알고리즘·의존성 위험평가]
        ↓
[Hybrid Pilot: Classical + ML-KEM/ML-DSA]
        ↓
[Protocol·PKI·HSM·Application 전환]
        ↓
[상호운용 검증 → 단계 배포 → 폐기·모니터링]
```

## 3. 권장 목차

1. 양자 위협과 HNDL 위험
2. QKD·PQC의 원리와 비교
3. 암호자산 식별·우선순위화
4. 하이브리드 전환·검증·배포
5. 암호민첩성 거버넌스

## 4. 기술 비교

| 구분 | PQC | QKD |
| :--- | :--- | :--- |
| 기반 | 격자·해시 등 계산 난제 | 양자상태 측정 교란 |
| 기능 | KEM·전자서명 | 키분배 |
| 적용 | 기존 디지털 프로토콜에 통합 | 양자채널+인증 고전채널 필요 |
| 한계 | 키/서명 크기·성능·구현 | 거리·장비·운영·인증 전제 |

## 5. 우선순위와 통제

- 장기보존 기밀데이터와 루트 인증체계 우선
- TLS/VPN/PKI/코드서명/HSM/IoT의 알고리즘 의존성 목록화
- 하이브리드 KEM·서명으로 상호운용성과 신규 위험 검증
- 키·인증서 크기 증가에 따른 MTU·메모리·지연 시험
- 알고리즘 ID와 정책을 코드에서 분리하고 원격 교체 가능하게 설계
- 공급자 전환계획·표준준수·취약점 대응책 계약화

## 6. 결론

양자안전 전환은 단일 알고리즘 교체가 아니라 수년간의 자산·프로토콜·운영 전환이다. 정확한 암호 인벤토리와 민첩한 교체 구조가 특정 알고리즘 선택보다 먼저다.

## 연계 서브노트

- [ECC·QKD·PQC]({{< relref "/docs/subnotes/06_InfoSecurity/ecc-pqc-quantum-cryptography" >}})
- [PKI·전자서명]({{< relref "/docs/subnotes/06_InfoSecurity/pki-digital-signature" >}})
