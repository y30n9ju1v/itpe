---
title: "데이터 거버넌스·품질관리 체계"
date: 2026-12-20T12:00:00+09:00
tags: ["논술노트", "데이터거버넌스", "DAMA-DMBOK", "ISO25012", "ISO8000"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/03_DataProcessing/data-analysis-governance-maturity", "/docs/subnotes/03_DataProcessing/data-quality-iso8000", "/docs/subnotes/03_DataProcessing/public-data-quality-certification"]
---

# 데이터 거버넌스·품질관리 체계

> **출제 포인트**: DAMA-DMBOK 2.0(11대 영역), ISO/IEC 25012 품질모델, ISO 8000 및 국내 공공데이터 품질인증(6대 지표)을 결합한 전사 데이터 거버넌스·품질관리 체계를 설계하라.

## 1. 개요 및 3페이지 목차

- **정의**: 데이터 거버넌스는 오너십·정책·표준·보안·생명주기를 총괄하는 통제 체계이며, 품질관리는 ISO/IEC 25012·ISO 8000·공공데이터 품질기준으로 오류를 예방·진단·정제하는 실행 체계.
- **핵심 논지**: `DAMA-DMBOK 2.0(11영역)·오너십 정립 → 표준/메타데이터 구축 → ISO 25012·ISO 8000·공공 6대 지표 상시 진단 → 공공/K-DATA DQ 인증`의 지속 체계를 세워야 함.

| 구간 | 핵심 내용 | 분량 |
| :--- | :--- | :---: |
| I. 개요 | AI 시대 품질 중요성(GIGO), 거버넌스 vs 관리 | 0.4p |
| II. DAMA-DMBOK·표준 | 11대 지식영역, ISO/IEC 25012·ISO 8000 비교 | 0.8p |
| III. 조직·진단·인증 | CDO/Owner/Steward, 공공 6대 지표·K-DATA DQ | 0.9p |
| IV. 쟁점·개선방안 | 오너십 공백, 메타데이터 현행화, 연합 거버넌스 | 0.7p |
| V. 결론 | 규정 준수에서 AI-Ready 데이터 제품 진화 제언 | 0.2p |

## 2. 핵심 도식

```text
[조직] CDO · Data Owner(현업) · Steward(표준/품질) · Custodian(IT)
   ▼ (DAMA-DMBOK 2.0: 거버넌스 중심 + 10대 영역)
[표준·인증] ISO/IEC 25012(15특성) · ISO 8000 · 공공 6지표(정·완·일·유·유·적)
   └─▶ 예방(입력규칙) → 진단(프로파일링) → 정제 → 인증(NIA·K-DATA)
```

## 3. 핵심 전개

### 3.1 DAMA-DMBOK 2.0 및 품질표준 비교

- **DAMA-DMBOK 2.0 (11영역)**: **거버넌스**(중심) + 아키텍처·모델링·저장운영·보안·통합·문서콘텐츠·MDM·DW/BI·메타데이터·품질.

| 표준 / 제도 | 핵심 범위 | 주요 지표·요건 |
| :--- | :--- | :--- |
| **ISO/IEC 25012** | 품질 모델(15특성) | **고유**(정확·완전·일관·신뢰·최신)+**시스템의존**(가용·이식·복구)+**교차**(7특성) |
| **ISO 8000** | 마스터·교환 품질 | 구문(Syntax)·의미(Semantic)·실용(Pragmatic), 출처(Provenance) |
| **공공데이터 품질인증** | 공공데이터법 제22조, NIA(2년) | 관리체계+**값품질 6영역**(정확·완전·일관·**유효·유일**·적시)+개방 |
| **K-DATA DQ 인증** | 데이터산업진흥법, K-DATA | 관리체계(8영역)+값품질(6지표) |

### 3.2 오류율 산식 및 4단 성숙 모델

- **오류율**: $\text{오류율(\%)} = \frac{\text{오류 건수}}{\text{전체 대상 건수}} \times 100$ (BR SQL 진단 + SLA 임계치).
- **성숙 단계**: ① 사후 정제 → ② 원천 입력통제(Shift-Left) → ③ 메타·MDM 표준 → ④ 상시 옵저버빌리티·인증.

## 4. 쟁점과 개선방안

| 쟁점 | 원인·한계 | 개선방안 |
| :--- | :--- | :--- |
| **오너십 공백·사후 정제** | 현업 KPI 부재, 적재 후 수기 보정 | **Owner/Steward** 지정·KPI 반영 + 원천 입력 검증·MDM |
| **메타·리니지 현행화 실패** | 수동 문서화로 파이프라인과 괴리 | ETL/dbt/Airflow API 연계 **자동 카탈로그·컬럼 리니지** |
| **AI 비정형 사각·중앙 병목** | 정형 규칙 편중 / 과도한 중앙 승인 | 편향·독성·최신성 확장 + **연합형 거버넌스·Data Contract** |

## 5. 차별화 및 결론

- **차별화**: ① **DAMA-DMBOK(11영역)·ISO 25012(15특성)·ISO 8000·공공/K-DATA 인증** 정밀 대조 ② 사후정제→원천통제→MDM→옵저버빌리티 4단 성숙 구조화 ③ **Data Contract/CI 게이트** 코드화 제언.
- **결론**: DAMA-DMBOK 오너십과 국제·국내 품질표준 기반 상시 진단·인증 체계를 정착시켜 신뢰 가능한 데이터 자산을 구축해야 한다.

## 연계 서브노트

- [데이터 분석 거버넌스: CoA·준비도·성숙도]({{< relref "/docs/subnotes/03_DataProcessing/data-analysis-governance-maturity" >}})
- [데이터 품질관리 및 ISO 8000]({{< relref "/docs/subnotes/03_DataProcessing/data-quality-iso8000" >}})
- [공공데이터 품질인증]({{< relref "/docs/subnotes/03_DataProcessing/public-data-quality-certification" >}})
