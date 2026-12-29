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
weight: 2
---

# [B] 국가 망 보안체계 N²SF 서브노트

> **두음 머리에 박기 🧠**
> - **C·S·O** (N²SF 3대 정보 중요도 등급: **C**lassified 기밀, **S**ensitive 민감, **O**pen 공개)
> - **업·위·등·통·검·운** (N²SF 적용절차 6단계: **업**무분류→**위**험평가→등급(**등**)지정→보안**통**제적용→**검**증승인→**운**영모니터링)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **국가 망 보안체계 N²SF (National Network Security Framework)** |
| **정의** | 국가정보원이 2025년 1월 초안 공개 후 2025년 9월 30일 정식 발표한 공공기관 망 보안 가이드라인으로, 일률적인 물리적 망분리를 위험 기반 차등 보안으로 전환해 업무 정보 중요도에 따른 **C·S·O**(Classified 기밀 / Sensitive 민감 / Open 공개) 3등급 체계로 보안통제를 차등 적용한다. |
| **키워드** | 물리적 망분리 한계, 차등화 보안, 위험기반 접근, 제로트러스트 연계, 국정원 검토·승인, 정보통신망법·전자금융감독규정 |
| **개념도** | **[ N²SF 적용 절차 6단계 ]**<br>`[ 업무분류: 정보 중요도·민감도 등급 ] ➔ [ 위험평가: 위협·취약점·영향도 분석 ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[ 등급지정: C(기밀)/S(민감)/O(공개) ] ➔ [ 보안통제적용: 접근제어·암호화·모니터링 ]`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`▼`<br>`[ 검증승인: 국정원검토 ] ➔ [ 운영모니터링: 지속적 보안상태 점검 ]` |
| **구성요소** | 1. **C (Classified, 기밀)**: 국가안보·기밀 등 최상위 중요 정보 — 엄격한 분리·최고 수준 보안통제 적용<br>2. **S (Sensitive, 민감)**: 개인정보·비공개 행정정보 등 민감 업무 — 위험기반 논리 분리·강화된 접근통제/모니터링<br>3. **O (Open, 공개)**: 공개 자료·대민서비스 등 — 유연한 인터넷·클라우드·생성형 AI 활용 허용<br>4. **적용절차**: 업무분류→위험평가→등급지정(C/S/O)→보안통제적용→검증승인(국정원)→운영모니터링<br>5. **핵심 고려사항**: 업무연속성, 제로트러스트 연계(사용자·단말·경로 검증), 클라우드 적용, 공급망 보안, 사고대응, 법적준거성(개인정보보호법 등) |
| **비교** | **기존 물리적 망 분리**<br>- 방식: 인터넷망·업무망 일률적 완전분리<br>- 특성: 보안수준 강함, 유연성 낮음, 이중 인프라 고비용, 업무 비효율<br><br>**N²SF**<br>- 방식: 업무 중요도별 3단계 차등 적용<br>- 특성: 위험기반 맞춤보안, 유연성 높음, 합리적 비용, 효율·보안 균형 |
| **차별화** | **N²SF 도입 공공기관 단계적 전환 전략**<br>1. **[표준·공식 권고] C·S·O 등급 기반 단계적 전환**: C(기밀) 등급은 물리적 망분리 등 엄격 통제 유지 → O(공개)·S(민감) 업무부터 위험기반 논리 분리·클라우드/AI 연계 우선 전환<br>2. **[표준·공식 권고] 제로트러스트 통합 설계**: 등급별 보안통제 + ZTA 지속검증·최소권한 결합 → 사용자·단말·경로별 동적 인증<br>3. **[표준·공식 권고] 공급망·클라우드 검증체계 병행**: 공공클라우드·제3자SW 확산 반영 → 등급지정 단계부터 공급망 검증·국정원 승인 내재화<br>4. **[표준·공식 권고] 법적 근거 및 구현 기술**: 정보통신망법·전자금융감독규정·개인정보보호법상 의무화 통제 — C등급은 인터넷PC·업무PC 별도설치 **물리적 망분리**, S등급은 VDI·OS이중화(듀얼부팅)·가상화SW·SBC(씬클라이언트) 등 **논리적 망분리** 선택 적용<br>5. **[일반적 실무 패턴] 망연계 자료전송 기술**: 승인파일 일방향 전송 망간자료전송, 역방향 차단 단방향 데이터다이오드, 암호화 보안USB, 샌드박스 검사 후 이동하는 가상화 파일전송, 악성 매크로·링크 제거 CDR 등으로 통제된 등급 간 연계 |
