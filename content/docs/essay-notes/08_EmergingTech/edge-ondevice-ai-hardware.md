---
title: "Edge·온디바이스 AI·AI 반도체"
date: 2026-12-19T18:20:00+09:00
tags: ["논술노트", "2~4교시", "Edge·온디바이스 AI·AI 반도체"]
draft: false
priority: "A"
source_subnotes: ["/docs/subnotes/08_EmergingTech/intelligent-edge-ondevice-ai", "/docs/subnotes/08_EmergingTech/ai-hardware-gpu-tpu-multigpu", "/docs/subnotes/04_ComputerSystems/edge-computing"]
---

# Edge·온디바이스 AI·AI 반도체

> **출제 포인트**: 온디바이스 AI의 아키텍처와 모델·하드웨어 최적화 및 운영방안을 논하라

## 1. 답안 개요

**정의**: 온디바이스 AI는 데이터가 생성되는 장치에서 모델을 실행해 지연·프라이버시·연결 의존성을 낮추는 컴퓨팅 방식이다.

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | 배치, 모델 | 0.8p |
| III. 적용·운영 | 가속, 운영 | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → [배치] → [모델] → [가속] → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
| 1. 배치 | Cloud-Edge-Device 분할 |
| 2. 모델 | Pruning·Quantization·Distillation |
| 3. 가속 | GPU·NPU·Memory |
| 4. 운영 | OTA·Telemetry·Fallback |

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
| 자원 제약 | 경량화·동적 모델 |
| 모델 탈취 | TEE·암호·난독화 |
| 버전 파편화 | Fleet 관리·Canary |

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

온디바이스 AI는 모델 정확도와 지연·전력·프라이버시를 공동 최적화해야 한다.

## 연계 서브노트

- [intelligent-edge-ondevice-ai]({{< relref "/docs/subnotes/08_EmergingTech/intelligent-edge-ondevice-ai" >}})
- [ai-hardware-gpu-tpu-multigpu]({{< relref "/docs/subnotes/08_EmergingTech/ai-hardware-gpu-tpu-multigpu" >}})
- [edge-computing]({{< relref "/docs/subnotes/04_ComputerSystems/edge-computing" >}})
