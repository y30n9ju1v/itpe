#!/usr/bin/env python3
"""Generate curated 2~4-session essay-note blueprints from a topic manifest."""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "scripts" / "essay_note_topics.json"
OUT_ROOT = ROOT / "content" / "docs" / "essay-notes"
SUBNOTE_ROOT = ROOT / "content" / "docs" / "subnotes"
NOTE_DATE = "2026-12-19T18:20:00+09:00"
CATEGORIES = {
    "01_InfoStrategy": ("정보전략 및 관리", "IT 거버넌스, 투자·조달, AI·디지털 전환"),
    "02_SoftwareEngineering": ("소프트웨어공학", "요구·아키텍처·개발·품질·운영"),
    "03_DataProcessing": ("데이터처리", "DB, 데이터 플랫폼·품질, AI 데이터·ML"),
    "04_ComputerSystems": ("컴퓨터시스템", "CPU·메모리·OS·스토리지·가속기"),
    "05_Networks": ("네트워크", "전송·라우팅·5G/6G·IoT·자율운영"),
    "06_InfoSecurity": ("정보보안", "인증·개인정보·SOC·공급망·AI 보안"),
    "07_SystemEvaluation": ("시스템평가", "가용성·용량·성능법칙·AI 벤치마크"),
    "08_EmergingTech": ("신기술", "생성형·Physical AI, 디지털트윈, 차세대 컴퓨팅"),
}


def render(topic: dict) -> str:
    pillars = topic["pillars"]
    risks = topic["risks"]
    sources = topic["sources"]
    first_three = pillars[:3]
    flow = " → ".join(f"[{name}]" for name, _ in first_three)
    source_meta = ", ".join(
        f'"/docs/subnotes/{source}"' for source in sources
    )
    pillar_rows = "\n".join(
        f"| {idx}. {name} | {detail} |" for idx, (name, detail) in enumerate(pillars, 1)
    )
    risk_rows = "\n".join(
        f"| {risk} | {response} |" for risk, response in risks
    )
    source_links = "\n".join(
        f'- [{source.split("/", 1)[1]}]({{{{< relref "/docs/subnotes/{source}" >}}}})'
        for source in sources
    )
    return f'''---
title: "{topic['title']}"
date: {NOTE_DATE}
tags: ["논술노트", "2~4교시", "{topic['title']}"]
draft: false
priority: "{topic.get('priority', 'B')}"
source_subnotes: [{source_meta}]
---

# {topic['title']}

> **출제 포인트**: {topic['question']}

## 1. 답안 개요

**정의**: {topic['definition']}

**핵심 논지**: 개별 기술의 나열보다 요구사항과 위험을 먼저 제시하고, 구조·프로세스·통제·성과지표가 이어지는 논리로 전개한다.

## 2. 권장 3페이지 목차

| 구간 | 핵심 내용 | 권장 분량 |
| :--- | :--- | :---: |
| I. 개요 | 정의, 등장배경, 필요성 | 0.4p |
| II. 구조·원리 | {pillars[0][0]}, {pillars[1][0]} | 0.8p |
| III. 적용·운영 | {pillars[2][0]}, {pillars[3][0]} | 0.9p |
| IV. 쟁점·개선 | 위험, 대응방안, 단계적 로드맵 | 0.7p |
| V. 결론 | 기대효과와 기술사 관점 제언 | 0.2p |

## 3. 핵심 논리 구조

```text
[배경·업무요구] → {flow} → [통제·운영] → [성과·지속개선]
                      ↑                         │
                      └──── 측정·피드백 ───────┘
```

## 4. 상세 전개

| 영역 | 답안에 포함할 핵심 내용 |
| :--- | :--- |
{pillar_rows}

## 5. 주요 쟁점과 개선방안

| 쟁점·실패요인 | 개선방안 |
| :--- | :--- |
{risk_rows}

## 6. 답안 차별화 포인트

- **요구사항 기반 선택**: 정확성·지연·가용성·보안·비용 중 우선순위를 명시
- **단계적 적용**: 기준선 측정 → 제한된 PoC → 핵심영역 확장 → 전사 표준화
- **운영지표 연결**: 도입 여부가 아니라 품질·리드타임·장애·비용의 개선으로 효과 검증

## 7. 결론

{topic['conclusion']}

## 연계 서브노트

{source_links}
'''


def note_metadata(path: Path) -> tuple[str, str]:
    content = path.read_text(encoding="utf-8")
    title_match = re.search(r'^title: "([^"]+)"', content, re.MULTILINE)
    question_match = re.search(r'^> \*\*출제 포인트\*\*: (.+)$', content, re.MULTILINE)
    if not title_match or not question_match:
        raise ValueError(f"missing title or question: {path}")
    return title_match.group(1), question_match.group(1)


def render_category_index(category: str) -> str:
    category_title = CATEGORIES[category][0]
    rows = []
    for path in sorted((OUT_ROOT / category).glob("*.md")):
        if path.name == "_index.md":
            continue
        title, question = note_metadata(path)
        relref = f'/docs/essay-notes/{category}/{path.stem}'
        rows.append(f'| [{title}]({{{{< relref "{relref}" >}}}}) | {question} |')
    return f'''---
bookCollapseSection: true
title: "{category_title}"
---

| 논술 주제 | 핵심 질문 |
| :--- | :--- |
{chr(10).join(rows)}
'''


def render_root_index() -> str:
    rows = []
    for category, (title, focus) in CATEGORIES.items():
        count = len([p for p in (OUT_ROOT / category).glob("*.md") if p.name != "_index.md"])
        rows.append(f"| {title} | {count} | {focus} |")
    return f'''---
bookCollapseSection: true
title: "2~4교시 논술노트"
---

# 2~4교시 논술노트

서브노트 여러 개를 하나의 논술 주제로 통합한 **3페이지 답안 설계도**입니다. 정의 암기보다 목차 구성, 논리 전개, 도식, 비교, 이슈와 개선방안 현출에 초점을 둡니다.

| 영역 | 논술 주제 수 | 학습 초점 |
| :--- | ---: | :--- |
{chr(10).join(rows)}

## 활용 방법

1. 링노트로 토픽 정의·키워드 현출
2. 서브노트로 구성요소·비교 복습
3. 논술노트 목차를 보지 않고 10분 내 재작성
4. 핵심 도식 1개와 비교표 1개를 백지 재현
5. 실제 답안지에 3페이지 분량으로 확장
'''


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Validate without writing files")
    args = parser.parse_args()
    topics = json.loads(MANIFEST.read_text(encoding="utf-8"))
    seen = set()
    errors = []
    for topic in topics:
        key = (topic["category"], topic["slug"])
        if key in seen:
            errors.append(f"duplicate topic: {key}")
        seen.add(key)
        if len(topic["pillars"]) < 4:
            errors.append(f"needs >=4 pillars: {key}")
        if len(topic["risks"]) < 3:
            errors.append(f"needs >=3 risks: {key}")
        for source in topic["sources"]:
            if not (SUBNOTE_ROOT / f"{source}.md").exists():
                errors.append(f"missing source {source}: {key}")
        target = OUT_ROOT / topic["category"] / f"{topic['slug']}.md"
        content = render(topic)
        if args.check:
            if not target.exists():
                errors.append(f"generated file is missing: {target}")
            elif target.read_text(encoding="utf-8") != content:
                errors.append(f"generated file is stale: {target}")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
    if not errors:
        index_contents = {
            OUT_ROOT / category / "_index.md": render_category_index(category)
            for category in CATEGORIES
        }
        index_contents[OUT_ROOT / "_index.md"] = render_root_index()
        for target, content in index_contents.items():
            if args.check:
                if not target.exists() or target.read_text(encoding="utf-8") != content:
                    errors.append(f"generated index is stale: {target}")
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content, encoding="utf-8")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated {len(topics)} generated essay notes." if args.check else f"Generated {len(topics)} essay notes.")


if __name__ == "__main__":
    main()
