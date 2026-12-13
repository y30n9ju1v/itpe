---
title: "국가 망 보안체계 N²SF"
date: 2026-07-11T11:38:05+09:00
tags: ["보안", "N2SF", "망보안", "국가정보원", "공공보안", "서브노트"]
draft: false
past_exam_refs: ["PEIM 137회·PECS 140회 (n2sf-network-security)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "B"
verified_at: "2026-12-13"
---

# 국가 망 보안체계 N²SF 서브노트

> **두음 머리에 박기 🧠**
> - **고·일·인** (N²SF 3대 보안구역: **고**보안구역(완전망분리), **일**반구역(논리적망분리), **인**터넷접근구역(제어된접근))
> - **업·위·구·통·검·운** (N²SF 적용절차 6단계: **업**무분류→**위**험평가→**구**역지정→보안**통**제적용→**검**증승인→**운**영모니터링)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **국가 망 보안체계 N²SF (National Network Security Framework)** |
| **정의** | 국가정보원이 2025년 1월 발표한 공공기관 망 보안 가이드라인으로, 일률적인 물리적 망분리를 위험 기반 차등 보안으로 전환해 업무 중요도와 위협 수준별 3대 보안구역(고보안·일반·인터넷접근)을 차등 적용한다. |
| **키워드** | 물리적 망분리 한계, 차등화 보안, 위험기반 접근, 제로트러스트 연계, 국정원 검토·승인, 정보통신망법·전자금융감독규정 |
| **개념도** | **[ N²SF 적용 절차 6단계 ]**<br>`[ 업무분류: 정보 중요도·민감도 등급 ] ➔ [ 위험평가: 위협·취약점·영향도 분석 ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[ 보안구역지정: 고보안/일반/인터넷접근 ] ➔ [ 보안통제적용: 접근제어·암호화·모니터링 ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[ 검증승인: 국정원검토 ] ➔ [ 운영모니터링: 지속적 보안상태 점검 ]` |
| **구성요소** | 1. **고보안구역**: 국가기밀·개인정보 등 민감업무 — 완전 망분리 유지<br>2. **일반구역**: 일반 행정업무 — 논리적 망분리 + 보안솔루션<br>3. **인터넷접근구역**: 대민서비스 등 — 제어된 인터넷 접근 허용<br>4. **적용절차**: 업무분류→위험평가→구역지정→보안통제적용→검증승인(국정원)→운영모니터링<br>5. **핵심 고려사항**: 업무연속성, 제로트러스트 연계(사용자·단말·경로 검증), 클라우드 적용, 공급망 보안, 사고대응, 법적준거성(개인정보보호법 등) |
| **비교** | **기존 물리적 망 분리**<br>- 방식: 인터넷망·업무망 일률적 완전분리<br>- 특성: 보안수준 강함, 유연성 낮음, 이중 인프라 고비용, 업무 비효율<br><br>**N²SF**<br>- 방식: 업무 중요도별 3단계 차등 적용<br>- 특성: 위험기반 맞춤보안, 유연성 높음, 합리적 비용, 효율·보안 균형 |
| **차별화** | **N²SF 도입 공공기관 단계적 전환 전략**<br>1. **고위험 업무부터 보수적 전환**: 고보안구역(국가기밀·개인정보)은 물리적 망분리 유지 → 저위험 일반업무부터 논리적 분리 우선 전환, 리스크 관리<br>2. **제로트러스트 통합 설계**: 구역별 접근제어 + ZTA 지속검증·최소권한 결합 → 구역 내 사용자·단말별 동적 인증<br>3. **공급망·클라우드 검증체계 병행**: 공공클라우드·제3자SW 확산 반영 → 구역지정 단계부터 공급망 검증·국정원 승인 내재화<br>4. **법적 근거 및 구현 기술**: 정보통신망법·전자금융감독규정·개인정보보호법상 의무화 통제 — 고보안구역은 인터넷PC·업무PC 별도설치 **물리적 망분리**(고보안·고비용), 일반구역은 VDI·OS이중화(듀얼부팅)·가상화SW·SBC(씬클라이언트) 등 **논리적 망분리** 구역별 선택 적용<br>5. **망연계 자료전송 기술**: 승인파일 일방향 전송 망간자료전송, 역방향 차단 단방향 데이터다이오드, 암호화 보안USB, 샌드박스 검사 후 이동하는 가상화 파일전송, 악성 매크로·링크 제거 CDR 등으로 통제된 구역 간 연계 |
