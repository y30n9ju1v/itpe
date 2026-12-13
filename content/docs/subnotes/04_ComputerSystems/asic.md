---
title: "ASIC (주문형 반도체)"
date: 2026-09-07T23:11:52+09:00
tags: ["컴퓨터시스템", "하드웨어시스템", "ASIC", "FPGA", "AI가속기", "서브노트"]
draft: false
past_exam_refs: ["PECS 140회 (asic)", "PEIM 138회 (ai-basic-law)", "PECS 134회·PECS 140회 (npu-neural-processing-unit)"]
core_topic_refs: ["algo/topic10-1"]
source_status: "기출+핵토 통합"
priority: "B"
verified_at: "2026-12-13"
---

# ASIC (주문형 반도체) 서브노트

> **두음 머리에 박기 🧠**
> - **C·G·F·A** (유연성↓·성능/전력효율↑ 스펙트럼: **C**PU, **G**PU, **F**PGA, **A**SIC)
> - **N·대·수·고** (ASIC 4대 특성: **N**RE 비용↑, **대**량생산 단가↓, **수**정 불가, **고**정 워크로드 효율↑)

---

| 항목 | 내용 |
| :--- | :--- |
| **토픽명** | **ASIC (Application-Specific Integrated Circuit, 주문형 반도체)** |
| **정의** | 특정 용도와 연산에 최적화해 처음부터 전용으로 설계·제작하는 반도체이다. 범용 CPU·GPU보다 성능과 전력 효율이 뛰어나지만 설계 후 기능 변경은 불가능하다. |
| **키워드** | NRE 비용, RTL/합성/P&R, 파운드리, TPU, 유연성-성능 트레이드오프 |
| **개념도** | `[ 요구사항정의 ] → [ RTL설계(Verilog/VHDL) ] → [ 합성(Synthesis) ]`<br>`→ [ P&R(배치·배선) ] → [ 검증(시뮬레이션·타이밍) ] → [ 마스크제작·파운드리생산(TSMC 등) ]`<br>`[ 유연성 ] CPU(최고) > GPU > FPGA(재구성) > ASIC(고정) [ 성능/전력효율 ] CPU(최저) < GPU < FPGA < ASIC(최고)` |
| **구성요소** | 1. **설계흐름 6단계**: 요구정의→RTL설계→합성→P&R→검증→마스크제작(초기비용 수백억원)<br>2. **C·G·F·A 스펙트럼**: CPU(범용·기성품) → GPU(병렬·기성품) → FPGA(재구성가능·짧은개발) → ASIC(고정·긴개발·최고효율)<br>3. **대표 적용사례**: 구글 TPU, 애플 Neural Engine, 비트코인 ASIC 마이너 |
| **비교** | **FPGA (Field-Programmable Gate Array)**<br>- 유연성: 필드에서 재구성 가능<br>- 개발기간·비용: 짧음·저비용<br>- 적합: 프로토타입, 소량생산, 요구사항 변동 워크로드<br><br>**ASIC**<br>- 유연성: 설계고정, 변경 불가<br>- 개발기간·비용: 김·매우고비용(NRE)<br>- 적합: 대량생산, 고정 워크로드(추론전용 AI칩 등) |
| **차별화** | **AI 전용 하드웨어 도입 로드맵 전략**<br>1. **FPGA 프로토타입 → ASIC 양산 전환**: 워크로드 안정화 전 FPGA 검증 → 요구사항 확정 후 ASIC 전환, NRE 리스크 최소화<br>2. **NRE 비용회수 위한 물량 확보**: ASIC 초기비용 수백억원 → 충분한 대량생산 물량 확정 후 착수, 소량이면 FPGA/GPU 유지<br>3. **벤더종속 리스크 관리**: 자체 AI ASIC(TPU 등) 채택 시 특정 파운드리·설계 종속 → 대체 GPU 경로 병행 확보 |
