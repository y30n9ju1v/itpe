---
title: "TLS 1.2 취약점과 TLS 1.3 개선사항"
date: 2026-07-11T11:38:00+09:00
tags: ["네트워크", "TLS", "핸드셰이크", "보안통신", "PFS", "서브노트"]
draft: false
past_exam_refs: ["PEIM 136회 (tls-1-2-vs-1-3)"]
core_topic_refs: ["security/topic8-1"]
source_status: "기출+핵토 통합"
priority: "B"
verified_at: "2026-12-13"
weight: 2
---

# [B] TLS 1.2 취약점과 TLS 1.3 개선사항 서브노트

> **두음 머리에 박기 🧠**
> - **레·핸·얼** (TLS 3대 프로토콜 구성: 데이터 분할·암호화 **레**코드 Record, 키 협상 **핸**드셰이크 Handshake, 오류전송 **얼**러트 Alert)
> - **AEAD·1RTT·PFS** (TLS 1.3 핵심 개선: **AEAD** 전용 암호스위트, **1-RTT** 단축(재연결 0-RTT), (EC)DHE 기반 **PFS** 기본화)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **TLS(Transport Layer Security) 1.2 취약점과 1.3 개선 사항** |
| **정의** | 인터넷 통신의 기밀성·무결성·인증을 보장하는 보안 프로토콜이다. 레거시 암호 스위트 허용과 2-RTT 구조인 TLS 1.2에서, **AEAD 전용·1-RTT·(EC)DHE 기본화**를 채택한 **RFC 8446 기반 TLS 1.3**으로 전환이 권고된다(RFC 9325). |
| **키워드** | Record/Handshake/Alert, RFC 8446/9325, AEAD(AES-GCM/ChaCha20), (EC)DHE·PFS, PSK 모드, 1-RTT/0-RTT |
| **개념도** | **[ TLS 1.2 vs 1.3 핸드셰이크 비교 ]**<br>`TLS 1.2 (2-RTT)`<br>`Client → ClientHello`<br>`Server → ServerHello + Cert + ServerHelloDone`<br>`Client → ClientKeyExchange + ChangeCipherSpec + Finished`<br>`Server → ChangeCipherSpec + Finished`<br>&nbsp;&nbsp;&nbsp;&nbsp;`↓`<br>`TLS 1.3 (1-RTT, ServerHello 직후부터 암호화)`<br>`Client → ClientHello(key_share 포함)`<br>`Server → ServerHello + [EncryptedExtensions + Cert + Finished]`<br>`Client → [Finished] → 애플리케이션 데이터 전송(재연결 PSK 0-RTT)` |
| **구성요소** | 1. **Record / Handshake / Alert Protocol**: 데이터 분할·AEAD 암호화(Record), 키 협상·인증(Handshake), 오류 경고(Alert)<br>2. **구버전 취약점 구분**: **BEAST**는 주로 TLS 1.0(CBC IV 예측), **POODLE**은 SSL 3.0(CBC 패딩 오라클) 취약점이며, TLS 1.2 자체도 RC4·3DES·RSA 정적 키교환 등 약한 설정 허용이 문제<br>3. **TLS 1.3 키교환 & PSK**: 정적 RSA 키교환 제거 및 (EC)DHE로 PFS 제공(단, **PSK 단독 모드**는 PFS 미보장 → `psk_dhe_ke` 결합 시 PFS 확보)<br>4. **암호화 범위 & 호환 CCS**: `ServerHello` 이후 핸드셰이크 메시지 암호화(ClientHello/ServerHello는 평문), ChangeCipherSpec(CCS)은 기능상 폐지되었으나 미들박스 호환용 더미 레코드로만 유지 |
| **비교** | **TLS 1.2 (RFC 5246)**<br>- 암호 스위트: AEAD 외 RC4·3DES·CBC 등 레거시 허용(설정 의존)<br>- 키 교환: 정적 RSA 허용(PFS 미보장 가능)<br>- 핸드셰이크: 2-RTT, 인증서 평문 노출, 재협상 지원<br><br>**TLS 1.3 (RFC 8446)**<br>- 암호 스위트: AEAD(AES-GCM·ChaCha20-Poly1305) 전용<br>- 키 교환: (EC)DHE 기본(PFS) + PSK(`psk_dhe_ke` 권장)<br>- 핸드셰이크: 1-RTT(0-RTT 재연결, 재전송 공격 주의), ServerHello 이후 암호화, 재협상 제거 |
| **차별화** | **레거시 프로토콜 폐기 및 TLS 1.3 전환 전략 (RFC 9325)**<br>1. **[표준·공식 권고] 구버전 폐기·스위트 제한**: SSL 3.0/TLS 1.0/1.1 전면 금지, TLS 1.2 유지 시에도 AEAD+ECDHE만 허용하고 TLS 1.3 우선 적용<br>2. **[표준·공식 권고] 0-RTT 재전송 공격 대응**: TLS 1.3 0-RTT(Early Data)는 재전송(Replay) 위험이 있으므로 멱등(Idempotent) GET 요청에만 제한 적용하고 결제·상태변경 요청에는 차단<br>3. **[일반적 실무 패턴] PSK+DHE 결합**: 세션 재개 시 `psk_dhe_ke` 모드로 PFS를 유지하면서 핸드셰이크 지연 단축 |
