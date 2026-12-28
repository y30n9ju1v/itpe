#!/usr/bin/env python3
"""Generate blog-format 3-line Anchor Notes (2-minute blank-page ignition drills) for all 343 subnotes.

Outputs:
  content/docs/anchor-notes/_index.md
  content/docs/anchor-notes/01_InfoStrategy.md ... 08_EmergingTech.md

Each topic renders as a collapsible <details> block grouped by priority (A -> B -> C):
  1. 정의 (1줄)
  2. 구성도 (네모 3개: [박스1] → [박스2] → [박스3] or ↔ for comparisons)
  3. 키워드 (3개)
  + 두음 1개 힌트 + 원본 서브노트 relref 링크
"""

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
DATA_JSON = WORKSPACE_ROOT / "static" / "flashcards" / "data.json"
ANCHOR_OVERRIDES_JSON = WORKSPACE_ROOT / "data" / "anchor_overrides.json"
ANCHOR_OVERRIDES_DIR = WORKSPACE_ROOT / "data" / "anchor_overrides"
SUBNOTES_DIR = WORKSPACE_ROOT / "content" / "docs" / "subnotes"
OUT_DIR = WORKSPACE_ROOT / "content" / "docs" / "anchor-notes"
MAX_RECOMMENDED_DEFINITION_LEN = 90

CAT_META = {
    "01_InfoStrategy": ("정보전략 및 관리", "1개 사업 스토리(기획→발주→수행→검증→운영→재해) 기반 전략·관리 토픽"),
    "02_SoftwareEngineering": ("소프트웨어공학", "요구·설계·아키텍처·개발·품질·테스트·유지보수 토픽"),
    "03_DataProcessing": ("데이터처리", "데이터 모델링·정규화·트랜잭션·인덱스·빅데이터·ML 토픽"),
    "04_ComputerSystems": ("컴퓨터시스템", "CPU·메모리·OS·스토리지·알고리즘·AI 인프라 토픽"),
    "05_Networks": ("네트워크", "계층·프로토콜·라우팅·무선·5G/6G·자율네트워크 토픽"),
    "06_InfoSecurity": ("정보보안", "암호·인증·네트워크/시스템 보안·개인정보·ISMS-P·AI 보안 토픽"),
    "07_SystemEvaluation": ("시스템평가", "가용성·성능 법칙·용량산정·벤치마크·표준 토픽"),
    "08_EmergingTech": ("신기술", "LLM·RAG·에이전트·Physical AI·클라우드·법규·차세대 컴퓨팅 토픽"),
}

TIER_HEADERS = {
    "A": ("A급 — 매일 2분 착화 (최우선)", "반복 출제되는 핵심 뼈대 토픽입니다. 토픽명만 보고 2분 안에 3줄을 먼저 적은 뒤 펼쳐 보세요."),
    "B": ("B급 — 주 2~3회 확장", "정의와 핵심 키워드·관계 축 중심으로 빠르게 인출하는 연습용입니다."),
    "C": ("C급 — 시험 직전 확인", "키워드와 큰 그림(박스 3개)만 머리에 남겨 두는 보조 토픽입니다."),
}


def load_subnote_priority(source_file: str) -> str:
    p = WORKSPACE_ROOT / source_file
    if not p.exists():
        # Try relative to subnotes dir
        p = SUBNOTES_DIR / source_file
    if p.exists():
        text = p.read_text(encoding="utf-8")
        m = re.search(r'^priority:\s*"?([ABC])"?\s*$', text, re.M)
        if m:
            return m.group(1)
    return "B"


def load_anchor_overrides() -> dict[str, dict]:
    """Load hand-curated anchor fields for topics where extraction loses meaning."""
    paths = []
    if ANCHOR_OVERRIDES_JSON.exists():
        paths.append(ANCHOR_OVERRIDES_JSON)
    if ANCHOR_OVERRIDES_DIR.exists():
        paths.extend(sorted(ANCHOR_OVERRIDES_DIR.glob("*.json")))

    merged = {}
    for path in paths:
        data = json.loads(path.read_text(encoding="utf-8"))
        overrides = data.get("overrides", data)
        if not isinstance(overrides, dict):
            raise ValueError(f"Anchor overrides must be an object: {path}")
        duplicates = sorted(set(merged) & set(overrides))
        if duplicates:
            raise ValueError(f"Duplicate anchor override ids in {path}: {', '.join(duplicates)}")
        merged.update(overrides)
    return merged


def strip_md_inline(text: str) -> str:
    if not text:
        return ""
    s = text.replace("<br>", " ").replace("<br/>", " ").replace("<br />", " ")
    s = s.replace("&nbsp;", " ")
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
    s = re.sub(r"\*([^*]+)\*", r"\1", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def one_line_definition(defn: str, max_len: int = 165) -> str:
    s = strip_md_inline(defn)
    # Remove trailing table pipes or footnote clutter
    s = re.sub(r"\s*\|\s*$", "", s)
    # Prefer first sentence if it is already meaningful (>= 32 chars)
    parts = re.split(r"(?<=다\.)\s+", s)
    first = parts[0].strip() if parts else s
    if len(first) >= 32 and len(first) <= max_len:
        return first
    if len(first) > max_len:
        # Try splitting cleanly at a comma or semicolon inside max_len
        cut = first[:max_len]
        for sep in (", ", " · ", " — ", "; "):
            idx = cut.rfind(sep)
            if idx >= 45:
                return cut[:idx].rstrip(",;· ") + "…"
        return cut.rstrip() + "…"
    # First sentence very short: join second sentence if fits
    if len(parts) >= 2 and len(first) + 1 + len(parts[1]) <= max_len + 20:
        return f"{first} {parts[1]}".strip()
    return first


def korean_topic_particle(text: str) -> str:
    """Return 은/는 from the visible final character of a topic label."""
    cleaned = re.sub(r"[^0-9A-Za-z가-힣]", "", text)
    if not cleaned:
        return "는"
    ch = cleaned[-1]
    if "가" <= ch <= "힣":
        return "은" if (ord(ch) - ord("가")) % 28 else "는"
    if ch.isdigit():
        return "은" if ch in "013678" else "는"
    if ch.upper() in "MNLRFSX":
        return "은"
    return "는"


def definition_kind(defn: str) -> str:
    kinds = (
        "아키텍처", "프레임워크", "방법론", "알고리즘", "메커니즘", "품질모델",
        "관리체계", "평가체계", "보안모델", "분류체계", "프로토콜", "패러다임", "체계",
        "프로세스", "메트릭", "가이드라인", "전략", "원칙", "표준", "제도",
        "모델", "구조", "기법", "기술", "활동", "도구", "개념",
    )
    tail = strip_md_inline(defn)[-45:]
    matches = [(tail.rfind(kind), kind) for kind in kinds if kind in tail]
    if matches:
        return max(matches)[1]
    return "개념"


def compact_definition_keyword(keyword: str, max_len: int = 24) -> str:
    label = strip_md_inline(keyword)
    label = re.sub(r"\s*\([^)]*\)", "", label).strip()
    label = re.sub(r"\s+vs\.?\s+", "/", label, flags=re.I)
    chunks = [part.strip() for part in re.split(r"\s*/\s*", label) if part.strip()]
    if len(chunks) > 2:
        label = "/".join(chunks[:2])
    if len(label) > max_len and "·" in label:
        parts = [part.strip() for part in label.split("·") if part.strip()]
        label = "·".join(parts[:2])
    if len(label) > max_len:
        words = label.split()
        if len(words) > 1:
            label = " ".join(words[:2])
    if len(label) > max_len:
        return ""
    return label


def compact_anchor_definition(title: str, keywords: list[str], defn: str) -> str:
    """Create a writable <=90-char definition instead of cutting prose with an ellipsis."""
    short_title = re.sub(r"\s*\([^)]*\)", "", title).strip()
    if len(short_title) > 38:
        for sep in (":", "—", ",", " 및 "):
            if sep in short_title:
                candidate = short_title.split(sep, 1)[0].strip()
                if len(candidate) >= 8:
                    short_title = candidate
                    break
    if len(short_title) > 42:
        short_title = short_title[:42].rstrip("·/,- ")

    compact_keywords = []
    for keyword in keywords:
        label = compact_definition_keyword(keyword)
        if label and label not in compact_keywords:
            compact_keywords.append(label)
    keyword_phrase = "·".join(compact_keywords[:2])
    kind = definition_kind(defn)
    particle = korean_topic_particle(short_title)
    compact = f"{short_title}{particle} {keyword_phrase} 등을 핵심으로 하는 {kind}이다."
    if len(compact) <= MAX_RECOMMENDED_DEFINITION_LEN:
        return compact

    keyword_phrase = compact_keywords[0]
    compact = f"{short_title}{particle} {keyword_phrase} 중심의 {kind}이다."
    if len(compact) <= MAX_RECOMMENDED_DEFINITION_LEN:
        return compact
    return f"{short_title}{particle} 핵심 요소와 적용 관계를 구조화한 {kind}이다."


def clean_box_label(raw: str, max_len: int = 20) -> str:
    s = strip_md_inline(raw)
    # Remove leading numbering, bullets, brackets
    s = re.sub(r"^(?:\d+[.)]\s*|①|②|③|④|⑤|[-•·*]\s*)", "", s).strip()
    s = s.strip("[]\"' ")
    # Drop trailing colon details
    if ":" in s:
        s = s.split(":", 1)[0].strip()
    # Drop parenthetical details for clean, readable 3-box diagrams
    s_no_paren = re.sub(r"\s*\([^)]*\)?", "", s).strip()
    if len(s_no_paren) >= 1 and s_no_paren not in ("", "-", "/"):
        s = s_no_paren
    # Drop dangling unclosed paren
    if "(" in s and ")" not in s:
        s = s.split("(", 1)[0].strip()
    # Drop inline LaTeX math fragments inside tiny box labels
    if "$" in s:
        s_nomath = re.sub(r"\$[^$]*\$?", "", s).strip(" ,()/")
        if len(s_nomath) >= 2:
            s = s_nomath
    # Drop secondary slash/comma details if still long
    if len(s) > max_len:
        for sep in (" — ", " - ", ", ", " 및 "):
            if sep in s:
                left = s.split(sep, 1)[0].strip()
                if len(left) >= 3:
                    s = left
                    break
    if len(s) > max_len:
        s = s[:max_len - 1].rstrip("·/,- ") + "…"
    s = s.strip("()[] ")
    return s


def extract_keywords(kw_text: str, n: int = 3) -> list[str]:
    plain = strip_md_inline(kw_text)
    if not plain:
        return []
    parts = [p.strip() for p in re.split(r",\s*(?![^()]*\))", plain) if p.strip()]
    out = []
    for p in parts:
        p = re.sub(r"\s+", " ", p).strip()
        if len(p) > 26:
            p2 = re.sub(r"\s*\([^)]*\)", "", p).strip()
            if p2:
                p = p2
        if p and p not in out:
            out.append(p)
        if len(out) == n:
            break
    return out


def extract_comp_labels(comp_text: str) -> list[str]:
    """Extract clean bold/numbered sub-component names from the subnote's 구성요소 field."""
    if not comp_text:
        return []
    # Pattern 1: numbered items `1. **Label**:` or `1. **Label**`
    hits = re.findall(r"(?:^|\n|<br\s*/?>)\s*\d+\.\s*\*\*([^*]+?)\*\*", comp_text)
    if len(hits) < 3:
        # Pattern 2: bold headers at line starts `**Label**:` or `**Label**(`
        hits2 = re.findall(r"(?:^|\n|<br\s*/?>)\s*\*\*([^*]+?)\*\*", comp_text)
        for h in hits2:
            if h not in hits:
                hits.append(h)
    if len(hits) < 3:
        # Pattern 3: any bold spans `**Label**`
        for h in re.findall(r"\*\*([^*]{2,32}?)\*\*", comp_text):
            if h not in hits:
                hits.append(h)
    if len(hits) < 3:
        # Pattern 4: lines starting with `1. label:`
        for h in re.findall(r"(?:^|\n|<br\s*/?>)\s*\d+\.\s*([^:<|\n]{2,28})", comp_text):
            if h.strip() not in hits:
                hits.append(h.strip())

    labels = []
    for h in hits:
        lbl = clean_box_label(h)
        if len(lbl) < 1:
            continue
        # Skip overly generic meta words
        if lbl in ("개요", "정의", "특징", "비교", "결론", "목적", "참고", "주의"):
            continue
        if lbl not in labels:
            labels.append(lbl)
        if len(labels) == 3:
            break
    return labels


def extract_comparison_sides(comp_text: str) -> list[str]:
    """Extract 2 comparison headings from the subnote's 비교 field (for vs topics)."""
    if not comp_text:
        return []
    sides = []
    for m in re.finditer(r"(?:^|\n|<br\s*/?>)\s*\*\*([^*]+?)\*\*", comp_text):
        lbl = clean_box_label(m.group(1), max_len=18)
        if lbl and lbl not in sides and len(lbl) >= 2:
            sides.append(lbl)
        if len(sides) == 2:
            break
    return sides


def extract_concept_diagram_labels(concept_diagram: str) -> list[str]:
    """Extract the semantic start/middle/end labels from a subnote concept diagram."""
    if not concept_diagram:
        return []
    labels = []
    for raw in re.findall(r"\[([^\[\]\n]{2,80})\]", concept_diagram):
        lbl = clean_box_label(raw, max_len=20)
        if not lbl or lbl in labels:
            continue
        if lbl.lower() in ("yes", "no", "true", "false"):
            continue
        labels.append(lbl)

    if len(labels) <= 3:
        return labels

    # Preserve the whole story even when the source diagram has many detailed steps.
    middle_idx = len(labels) // 2
    selected = [labels[0], labels[middle_idx], labels[-1]]
    return list(dict.fromkeys(selected))


def is_comparison_topic(title: str, comparison: str) -> bool:
    explicit = bool(re.search(r"\bvs\.?\b|비교|대비|차이|&", title, re.I))
    paired_korean = bool(re.search(r"\S+(?:와|과)\s+\S+", title))
    return bool(comparison.strip()) and (explicit or paired_korean)


def compact_cue_phrase(text: str, max_len: int = 24) -> str:
    s = strip_md_inline(text)
    s = re.sub(r"\s*\([^)]*\)", "", s).strip()
    s = re.sub(r"^[^가-힣A-Za-z0-9]+|[^가-힣A-Za-z0-9]+$", "", s).strip()
    s = re.sub(r"^(?:을|를|이|가|은|는|의|에|로|으로|와|과)\s+", "", s).strip()
    s = re.sub(r"(?:을|를|이|가|은|는|의|에|로|으로|와|과|하는|하기|위해|위하여|기반으로|통해|활용해|이용해)$", "", s).strip()
    if len(s) > max_len:
        for sep in (", ", "·", "/", " 및 ", " "):
            if sep in s:
                parts = [p.strip() for p in s.split(sep) if p.strip()]
                acc = ""
                for p in parts:
                    cand = f"{acc}{sep}{p}" if acc else p
                    if len(cand) <= max_len:
                        acc = cand
                    else:
                        break
                if acc and len(acc) >= 3:
                    s = acc
                    break
    if len(s) > max_len:
        # Cut cleanly at word boundary rather than mid-syllable when possible
        cut = s[:max_len]
        sp = cut.rfind(" ")
        s = cut[:sp].rstrip("·/,- ") if sp >= 6 else cut.rstrip("·/,- ")
    s = re.sub(r"^(?:을|를|이|가|은|는|의|에|로|으로|와|과)\s+", "", s).strip()
    s = re.sub(r"(?:을|를|이|가|은|는|의|에|로|으로|와|과)$", "", s).strip()
    return s


def build_definition_cues(defn: str, box3: str, kws: list[str]) -> str:
    """Build Option-A 3-cue assembly hint (목적 · 수단 · 유형) without duplicating ring-note prose."""
    raw = strip_md_inline(defn)
    box_parts = [p.strip(" []") for p in re.split(r"\s*(?:→|↔)\s*", box3) if p.strip()]
    is_compare = "↔" in box3

    # 1. 목적/맥락: prefer clean outcome box (non-generic), else regex goal phrase
    purpose = ""
    if len(box_parts) >= 3 and box_parts[-1] not in ("선택·적용 기준", "적용 기준"):
        purpose = compact_cue_phrase(box_parts[-1], max_len=24)
    if not purpose and len(box_parts) >= 1:
        if is_compare:
            purpose = f"{compact_cue_phrase(box_parts[0], 11)} vs {compact_cue_phrase(box_parts[1], 11)}"
        else:
            raw_clean = re.sub(r"\s*\([^)]*\)", "", raw).strip()
            m_purpose = re.search(
                r"(?:^|[.,]\s*|\s)([가-힣A-Za-z0-9·/]+(?:\s+[가-힣A-Za-z0-9·/]+){0,3})\s*(?:을|를)?\s*(?:위해|위하여|목적으로)",
                raw_clean,
            )
            if m_purpose:
                purpose = compact_cue_phrase(m_purpose.group(1), max_len=24)
    if not purpose and box_parts:
        purpose = compact_cue_phrase(box_parts[-1], max_len=24)

    # 2. 핵심 수단: prefer middle box (distinct from purpose), else top keyword
    means = ""
    if len(box_parts) >= 2 and not is_compare:
        cand = compact_cue_phrase(box_parts[1], max_len=24)
        if cand and cand != purpose:
            means = cand
    if not means and kws:
        for k in kws:
            cand = compact_cue_phrase(k, max_len=24)
            if cand and cand != purpose:
                means = cand
                break
    if not means:
        means = compact_cue_phrase(box_parts[0] if box_parts else "", max_len=24)

    # 3. 유형 cue
    kind = definition_kind(raw)

    return f"`목적: {purpose}` · `수단: {means}` · `유형: {kind}`"


def build_three_box_diagram(card: dict, keywords: list[str]) -> str:
    title = card.get("doc_title") or card.get("title", "")
    comp_text = card.get("components", "")
    cmp_text = card.get("comparison", "")
    is_compare = is_comparison_topic(title, cmp_text)

    if is_compare:
        sides = extract_comparison_sides(cmp_text)
        if len(sides) == 2:
            return f"[{sides[0]}]  ↔  [{sides[1]}]  →  [선택·적용 기준]"

    labels = extract_concept_diagram_labels(card.get("concept_diagram", ""))
    for label in extract_comp_labels(comp_text):
        if len(labels) >= 3:
            break
        if label not in labels:
            labels.append(label)

    # Fill up to 3 labels cleanly from keywords if components had fewer than 3
    for kw in keywords:
        if len(labels) >= 3:
            break
        kl = clean_box_label(kw, max_len=18)
        if kl and kl not in labels:
            labels.append(kl)

    if len(labels) >= 3:
        sep = "  ↔  " if is_compare else "  →  "
        return f"[{labels[0]}]{sep}[{labels[1]}]{sep}[{labels[2]}]"

    # Safe minimal fallback using title + keywords (rare)
    fallback = labels + [clean_box_label(title, 18), "핵심 메커니즘", "적용·효과"]
    return f"[{fallback[0]}]  →  [{fallback[1]}]  →  [{fallback[2]}]"


def first_mnemonic_line(mnemonics: list[str]) -> str:
    if not mnemonics:
        return ""
    s = strip_md_inline(mnemonics[0]).rstrip("| ").strip()
    if len(s) > 95:
        cut = s[:94]
        for sep in (" — ", ", ", " · "):
            idx = cut.rfind(sep)
            if idx >= 40:
                return cut[:idx].rstrip(",;· ") + "…"
        return cut + "…"
    return s


def sanitize_relref_path(doc_url: str, source_file: str, cat_id: str) -> str:
    # Prefer deriving exact Hugo relref path from source_file
    if source_file and "content/docs/subnotes/" in source_file:
        rel = source_file.split("content/docs/subnotes/", 1)[1]
        if rel.endswith(".md"):
            rel = rel[:-3]
        return f"/docs/subnotes/{rel}"
    if source_file and source_file.endswith(".md"):
        return f"/docs/subnotes/{cat_id}/{Path(source_file).stem}"
    return doc_url.rstrip("/")


def main():
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    anchor_overrides = load_anchor_overrides()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    used_override_ids = set()
    quality_warnings = []

    by_cat: dict[str, list[dict]] = defaultdict(list)
    total_tiers = Counter()
    for card in data["cards"]:
        cid = card["category_id"]
        prio = load_subnote_priority(card.get("source_file", ""))
        total_tiers[prio] += 1
        entry = dict(card)
        entry["_priority"] = prio
        by_cat[cid].append(entry)

    index_rows = []
    tier_order = {"A": 0, "B": 1, "C": 2}
    total_count = 0

    for weight, cat_id in enumerate(sorted(CAT_META.keys()), start=1):
        cat_name, cat_desc = CAT_META[cat_id]
        cards = sorted(
            by_cat.get(cat_id, []),
            key=lambda c: (tier_order.get(c["_priority"], 1), c.get("doc_title") or c.get("title", "")),
        )
        cat_tiers = Counter(c["_priority"] for c in cards)
        total_count += len(cards)
        index_rows.append(
            f"| [{cat_name}]({{{{< relref \"/docs/anchor-notes/{cat_id}\" >}}}}) | **{len(cards)}** | "
            f"{cat_tiers['A']} | {cat_tiers['B']} | {cat_tiers['C']} | {cat_desc} |"
        )

        lines = [
            "---",
            f'title: "{cat_name} 앵커노트"',
            f"weight: {weight}",
            f'tags: ["앵커노트", "{cat_name}", "백지훈련", "1교시"]',
            "draft: false",
            "---",
            "",
            f"# {cat_name} — 3줄 앵커노트 ({len(cards)}개)",
            "",
            f"> **분포**: **A급 {cat_tiers['A']}개** · B급 {cat_tiers['B']}개 · C급 {cat_tiers['C']}개  ",
            "> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 3어절(목적·수단·유형) ② 구성도(네모 3개) ③ 키워드 3개**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(완성형 정의 문장과 두음은 링노트에서 반복 암기)*",
            "",
        ]

        idx_num = 0
        for tier in ("A", "B", "C"):
            t_cards = [c for c in cards if c["_priority"] == tier]
            if not t_cards:
                continue
            hdr, sub = TIER_HEADERS[tier]
            lines.extend([
                f"## {hdr} ({len(t_cards)}개)",
                "",
                sub,
                "",
            ])
            for c in t_cards:
                idx_num += 1
                override = anchor_overrides.get(c["id"], {})
                if override:
                    used_override_ids.add(c["id"])
                title = (c.get("doc_title") or c.get("title", "")).strip()
                # Escape HTML inside summary safely (keep Korean/symbols readable)
                title_disp = title.replace("<", "&lt;").replace(">", "&gt;")
                defn = override.get("definition") or one_line_definition(c.get("definition", ""))
                kws = override.get("keywords") or extract_keywords(c.get("keywords", ""), n=3)
                if not isinstance(kws, list) or len(kws) != 3:
                    raise ValueError(f"anchor keywords must contain exactly 3 items: {c['id']}")
                kw_disp = " · ".join(f"`{k}`" for k in kws) if kws else "-"
                box3 = override.get("diagram") or build_three_box_diagram(c, kws)
                def_source = override.get("definition") or one_line_definition(c.get("definition", ""))
                def_cues = build_definition_cues(def_source, box3, kws)
                relref_path = sanitize_relref_path(c.get("doc_url", ""), c.get("source_file", ""), cat_id)

                lines.append("<details>")
                lines.append(f"<summary><strong>{idx_num:02d}. [{tier}] {title_disp}</strong></summary>")
                lines.append("")
                lines.append(f"- **1. 정의 3어절**: {def_cues}")
                lines.append(f"- **2. 구성도 (네모 3개)**: `{box3}`")
                lines.append(f"- **3. 키워드 (3개)**: {kw_disp}")
                lines.append(f"- **원문**: [서브노트 보기]({{{{< relref \"{relref_path}\" >}}}})")
                lines.append("")
                lines.append("</details>")
                lines.append("")

        out_file = OUT_DIR / f"{cat_id}.md"
        out_file.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
        print(f"Wrote {out_file.relative_to(WORKSPACE_ROOT)} ({len(cards)} topics: A={cat_tiers['A']}, B={cat_tiers['B']}, C={cat_tiers['C']})")

    # Write _index.md
    idx_lines = [
        "---",
        'title: "3줄 앵커노트"',
        "bookCollapseSection: true",
        "weight: 2",
        "---",
        "",
        "# 3줄 앵커노트 (전 토픽 343개)",
        "",
        "백지 답안지 앞에서 멈추는 가장 큰 이유는 **“처음부터 완벽한 1페이지를 쓰려 하기 때문”**입니다.  ",
        "이 섹션은 책으로 도망치지 않고 **2분 안에 펜을 굴리게 만드는 착화 장치(Output 훈련용)**입니다.",
        "",
        "## 2분 ‘3줄 시작 틀’ 규칙",
        "",
        "어떤 토픽이 나오든 생각하지 말고 아래 **3칸만** 먼저 빈 종이에 채운 뒤, 토픽을 클릭해 정답 앵커를 펼쳐 보세요.",
        "",
        "1. **정의 3어절 (조립 힌트)**: `목적` · `수단` · `유형` 3어절만 보고 내 말로 1문장 조립 *(완성 문장·두음은 링노트 담당)*",
        "2. **구성도 (네모 3개)**: `[입력/환경] → [핵심 처리/엔진] → [출력/활용]` *(비교형은 `↔` 관계 허용 — 앵커노트의 핵심!)*",
        "3. **키워드 (3개)**: 채점자가 찾을 핵심 기술 용어 3개만 던져놓기 *(문장으로 안 써도 됨)*",
        "",
        "> **링노트와의 역할 분담**: **링노트** = 눈으로 외우는 암기장(`정의·키워드·두음`) / **앵커노트** = 2분 백지 착화 훈련장(`3어절·네모 3개 구성도·키워드 3개`).  ",
        "> **규칙**: 이 3칸을 채우고 나면 그제야 각 키워드를 한 줄씩 설명하며 본문을 늘립니다. 피곤한 날에는 **이 3칸만 채우고 덮어도 오늘의 출력 습관은 성공**입니다.",
        "",
        "## 영역별 앵커노트 목록",
        "",
        f"총 **{total_count}개** 서브노트 전 토픽 수록 (**A급 {total_tiers['A']} · B급 {total_tiers['B']} · C급 {total_tiers['C']}**)",
        "",
        "| 영역 | 합계 | A급 | B급 | C급 | 학습 범위 |",
        "| :--- | ---: | ---: | ---: | ---: | :--- |",
        *index_rows,
        "",
        "## 추천 활용 순서",
        "",
        "1. 매일 **A급 2~3토픽**만 골라 토픽명만 보고 빈 종이에 3줄을 적습니다. *(소요시간: 5분)*",
        "2. 접이식 정답을 펼쳐 **빠진 박스·키워드**에만 빨간펜으로 체크합니다.",
        "3. 3줄 틀이 완전히 막히는 토픽만 하단의 **`서브노트 원문 보기`** 링크로 돌아가 개념도를 복습합니다.",
        "4. 전체 학습 흐름은 [기술사 단계별 학습 가이드]({{< relref \"/docs/posts/study-guide\" >}})를 참고하세요.",
        "",
    ]
    idx_file = OUT_DIR / "_index.md"
    idx_file.write_text("\n".join(idx_lines), encoding="utf-8")
    print(f"Wrote {idx_file.relative_to(WORKSPACE_ROOT)} (total={total_count}, tiers={dict(total_tiers)})")

    unused_override_ids = sorted(set(anchor_overrides) - used_override_ids)
    if unused_override_ids:
        raise ValueError(f"Unused anchor override ids: {', '.join(unused_override_ids)}")
    print(f"Applied {len(used_override_ids)} hand-curated anchor overrides")
    if quality_warnings:
        warning_counts = Counter(warning.split(":", 1)[0].split("_", 1)[0] for warning in quality_warnings)
        summary = ", ".join(f"{category}={count}" for category, count in sorted(warning_counts.items()))
        print(f"Definition length review needed: {len(quality_warnings)} topic(s) ({summary})")


if __name__ == "__main__":
    main()
