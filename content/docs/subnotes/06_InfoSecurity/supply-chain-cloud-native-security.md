---
title: "공급망 보안(SBOM)과 클라우드 네이티브 보안(CNAPP)"
date: 2026-07-11T11:38:05+09:00
tags: ["보안", "공급망보안", "SBOM", "클라우드네이티브", "CNAPP", "DevSecOps", "서브노트"]
draft: false
past_exam_refs: ["PECS 137회 (cloud-native-security)", "PEIM 136회 (supply-chain-security)", "PEIM 134회·PECS 134회 (sbom)"]
core_topic_refs: []
source_status: "기출 기반"
priority: "A"
verified_at: "2026-12-13"
weight: 1
---

# [A] 공급망 보안(SBOM)과 클라우드 네이티브 보안(CNAPP) 서브노트

> **두음 머리에 박기 🧠**
> - **SW·HW·서·오 / 명·최·침** (공급망 위협: **SW**·**HW**·**서**비스·**오**픈소스 / 제로트러스트: **명**시적검증·**최**소권한·**침**해가정)
> - **C·C·C·C** (4C 보안계층: **C**ode → **C**ontainer → **C**luster → **C**loud)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **공급망 보안(SBOM)과 클라우드 네이티브 보안(4C·CNAPP)** |
| **정의** | SBOM 투명성으로 SW·HW 공급 전 과정 변조를 막는 공급망 보안과, 컨테이너·MSA 파이프라인에 보안을 내재화하는 클라우드 네이티브 보안(4C·CNAPP)이다. |
| **키워드** | SBOM(EO 14028), SolarWinds/Log4Shell, NIST 800-161, 4C 모델, CNAPP(CSPM+CWPP), Istio mTLS |
| **개념도** | `[ Code(SAST) ] → [ Container(Trivy·SBOM) ] → [ Cluster(RBAC·NetPol) ] → [ Cloud(CSPM)+CWPP(Falco) ]` |
| **구성요소** | 1. **공급망 위협**: SW(빌드·업데이트 오염), HW(칩 백도어), 서비스(MSP 경유), 오픈소스(의존성 0-day)<br>2. **SBOM**: SW 구성·의존성·라이선스 명세서(美 EO 14028 의무화, NIST SP 800-161)<br>3. **4C 계층방어**: Code→Container→Cluster→Cloud 중첩 방어, K8s RBAC·Vault·Istio mTLS 적용<br>4. **CNAPP**: CSPM(설정오류 교정) + CWPP(컨테이너·VM 런타임 이상탐지, Falco/Seccomp) 통합 |
| **비교** | **전통 공급망 보안**: 완제품 납품·벤더 계약 검증 중심 → SBOM·코드서명·협력사 감사<br>**클라우드 네이티브 보안**: 코드~런타임 CI/CD 전 구간 → 이미지 스캐닝·4C·CNAPP 통합관제 |
| **차별화** | 1. **[표준 권고] CI/CD SBOM+Sigstore 자동화**: 빌드 시 SBOM 생성·이미지 서명으로 배포 후 무결성 검증<br>2. **[실무 패턴] CNAPP 통합+제로트러스트**: CSPM·CWPP 단일 가시성 통합 및 JIT 최소권한·Istio mTLS 상시검증 |
