#!/usr/bin/env python3
"""Generate blog-format 3-line Anchor Notes (2-minute blank-page ignition drills) for all 343 subnotes.

Outputs:
  content/docs/anchor-notes/_index.md
  content/docs/anchor-notes/01_InfoStrategy.md ... 08_EmergingTech.md

Each topic renders as a collapsible <details> block grouped by priority (A -> B -> C):
  1. 정의 (1줄)
  2. 구성도 (네모 3개: [박스1] → [박스2] → [박스3] or ↔ for comparisons)
  3. 키워드 (3개)
  + 원본 서브노트와 관련 교재 장 링크
"""

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
DATA_JSON = WORKSPACE_ROOT / "static" / "flashcards" / "data.json"
SPLITS_JSON = WORKSPACE_ROOT / "scripts" / "ring_note_splits.json"
PRIORITIES_JSON = WORKSPACE_ROOT / "scripts" / "ring_note_priorities.json"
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


def definition_kind(defn: str, title: str = "") -> str:
    kinds = (
        "아키텍처", "프레임워크", "방법론", "알고리즘", "메커니즘", "품질모델",
        "관리체계", "평가체계", "보안모델", "분류체계", "프로토콜", "패러다임", "체계",
        "프로세스", "메트릭", "가이드라인", "명세서", "문서", "전략", "원칙", "표준", "제도",
        "공격 기법", "공격", "위협", "취약점", "정리", "법칙", "이론", "모형", "모델",
        "패턴", "구조", "기법", "기술", "활동", "도구", "지표", "분포", "개념",
    )
    cleaned = strip_md_inline(defn)
    first_sent = re.split(r"(?<=다\.)\s+", cleaned)[0] if cleaned else ""
    tail = first_sent[-55:] if first_sent else cleaned[-55:]
    matches = [(tail.rfind(kind), kind) for kind in kinds if kind in tail]
    if matches:
        best = max(matches)[1]
        if best != "개념":
            return best
    # Check title for strong explicit type cues before falling back to "개념"
    title_hints = (
        ("모델", "모델"), ("모형", "모형"), ("프레임워크", "프레임워크"),
        ("아키텍처", "아키텍처"), ("방법론", "방법론"), ("프로토콜", "프로토콜"),
        ("알고리즘", "알고리즘"), ("패턴", "패턴"), ("정리", "정리"), ("법칙", "법칙"),
        ("분포", "확률분포"), ("제안요청서", "문서·명세서"), ("RFP", "문서·명세서"),
        ("감리", "제도"), ("검인증", "제도"), ("등급제", "체계"), ("예비타당성", "제도"),
        ("공격", "위협·공격"), ("취약점", "위협·취약점"), ("위협", "위협"),
        ("테스트", "기법"), ("테스팅", "기법"), ("기법", "기법"), ("전략", "전략"),
        ("표준", "표준"), ("ISO", "표준"), ("프로세스", "프로세스"), ("체계", "체계"),
        ("거버넌스", "체계"), ("관리", "관리체계"), ("분석", "분석기법"),
    )
    for token, mapped in title_hints:
        if token in title:
            return mapped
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
    title_leak_re = re.compile(
        r"(?:관계도|개념도|구성도|흐름도|아키텍처도|구조도|보안\s*아키텍처|\d+대\s*축|\d+\s*(?:층|계층|단계)\s*(?:처리\s*)?구조|전송\s*구조|대응\s*구조|개요)$"
    )
    labels = []
    for raw in re.findall(r"\[([^\[\]\n]{2,80})\]", concept_diagram):
        lbl = clean_box_label(raw, max_len=20)
        if not lbl or lbl in labels:
            continue
        if lbl.lower() in ("yes", "no", "true", "false"):
            continue
        if title_leak_re.search(lbl):
            continue
        labels.append(lbl)

    if len(labels) <= 3:
        return labels

    # Preserve the whole story even when the source diagram has many detailed steps.
    middle_idx = len(labels) // 2
    selected = [labels[0], labels[middle_idx], labels[-1]]
    return list(dict.fromkeys(selected))


def extract_comparison_axes(cmp_text: str, max_axes: int = 3) -> list[str]:
    """Extract real comparison axes from bullet lines like `- 혁신강도: ...`."""
    if not cmp_text:
        return []
    skip = {
        "구분", "항목", "비고", "예시", "설명", "개요", "특징", "요약", "참고",
        "장점", "단점", "한계", "사례", "정의", "기타",
    }
    raw_axes = re.findall(r"(?:^|\n)\s*-\s*([가-힣A-Za-z0-9/·\s]{2,14}?)\s*:", cmp_text)
    axes: list[str] = []
    for a in raw_axes:
        cleaned = re.sub(r"\s+", "", a.strip())
        if len(cleaned) < 2 or cleaned in skip or cleaned in axes:
            continue
        axes.append(cleaned)
        if len(axes) == max_axes:
            break
    return axes


def is_comparison_topic(title: str, comparison: str) -> bool:
    explicit = bool(re.search(r"\bvs\.?\b|비교|대비|차이|&", title, re.I))
    paired_korean = bool(re.search(r"\S+(?:와|과)\s+\S+", title))
    return bool(comparison.strip()) and (explicit or paired_korean)


def compact_cue_phrase(text: str, max_len: int = 24) -> str:
    """Cleanly shorten a Korean/English cue phrase without chopping noun syllables."""
    s = strip_md_inline(text)
    s = re.sub(r"\s*\([^)]*\)", "", s).strip()
    s = re.sub(r"^[^가-힣A-Za-z0-9]+", "", s).strip()
    s = re.sub(r"[\s,.;:]+$", "", s).strip()
    # Only strip multi-word trailing functional endings, NEVER single-char noun syllables like 과/가/이
    s = re.sub(
        r"\s*(?:하기\s*위해|하기\s*위하여|위해|위하여|목적으로|기반으로|통해|통하여|활용해|이용해)$",
        "",
        s,
    ).strip()
    if len(s) > max_len:
        for sep in (", ", " · ", "·", " / ", "/", " 및 ", " "):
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
        cut = s[:max_len]
        sp = cut.rfind(" ")
        s = cut[:sp].rstrip("·/,- ") if sp >= 6 else cut.rstrip("·/,- ")
    s = s.strip(" ,.;:-·/")
    if len(s) >= 4 and not s.endswith(("가을", "마을")):
        s = re.sub(r"(?:을|를|이며|이고|하고)$", "", s).strip()
    return s


def _strip_leading_subject_or_verb(phrase: str) -> str:
    """Remove leading topic-subject ('X은/는 ') or dangling verb fragment ('맞춰 ', '미치는 ') from a cue."""
    s = phrase.strip()
    # Drop leading "주어은/는 " or "주어이/가 "
    s = re.sub(r"^[가-힣A-Za-z0-9·/\-]{1,16}(?:은|는)\s+", "", s).strip()
    # Drop dangling leading connective verb tokens
    s = re.sub(
        r"^(?:맞춰|미치는|않은|없는|있는|되는|하는|위한|통한|따른|만들고|검토해|생성해|분석해|선정·요약하고)\s+",
        "",
        s,
    ).strip()
    # Drop trailing unambiguous object particle 을/를
    if len(s) >= 4 and not s.endswith(("가을", "마을")):
        s = re.sub(r"(?:을|를)$", "", s).strip()
    return s


def _strip_clause_particle(phrase: str) -> str:
    """Strip a trailing Korean object/instrumental particle ONLY from a regex-captured verb complement."""
    s = _strip_leading_subject_or_verb(phrase)
    s = re.sub(r"(?:을|를|으로)$", "", s).strip()
    return s


def _extract_purpose_from_definition(defn: str) -> str:
    raw = re.sub(r"\s*\([^)]*\)", "", strip_md_inline(defn)).strip()
    first_sent = re.split(r"(?<=다\.)\s+", raw)[0] if raw else raw
    # Remove leading "토픽명은/는 " so it never leaks into purpose/means
    body = re.sub(r"^[^.]{1,36}?(?:은|는)\s+", "", first_sent, count=1).strip()

    # Pattern 1: "...을/를 위해 / 위하여 / 목적으로"
    m = re.search(
        r"([가-힣A-Za-z0-9·/\-]{2,}(?:\s+[가-힣A-Za-z0-9·/\-]{1,}){0,3}?)\s*(?:을|를)?\s*(?:위해|위하여|목적으로)",
        body,
    )
    if m:
        cand = compact_cue_phrase(_strip_clause_particle(m.group(1)), max_len=24)
        cand = _strip_leading_subject_or_verb(cand)
        if len(cand) >= 3:
            return cand

    # Pattern 2: "...을/를 [동사명사]하는/하여/해"
    m = re.search(
        r"([가-힣A-Za-z0-9·/\-]{2,}(?:\s+[가-힣A-Za-z0-9·/\-]{1,}){0,2}?)(?:을|를)\s+"
        r"([가-힣·]{2,10})(?:하는|하여|해|하고|시키|제공하|지원하|보장하|확보하|개선하|예측하|방지하|통제하|보호하|최적화하|검증하|평가하|측정하|설명하|해결하|줄이|높이|판단하|식별하|분류하|탐지하|차단하|관리하)",
        body,
    )
    if m:
        obj = compact_cue_phrase(_strip_leading_subject_or_verb(m.group(1)), max_len=14)
        act = m.group(2)
        if obj and act and len(obj) >= 2:
            return compact_cue_phrase(f"{obj} {act}", max_len=24)

    return ""


def _extract_means_from_definition(defn: str) -> str:
    raw = re.sub(r"\s*\([^)]*\)", "", strip_md_inline(defn)).strip()
    first_sent = re.split(r"(?<=다\.)\s+", raw)[0] if raw else raw
    body = re.sub(r"^[^.]{1,36}?(?:은|는)\s+", "", first_sent, count=1).strip()

    # Pattern 1: "...을/를 기반으로 / 통해 / 활용해 / 이용해"
    m = re.search(
        r"([가-힣A-Za-z0-9·/\-]{2,}(?:\s+[가-힣A-Za-z0-9·/\-]{1,}){0,3}?)\s*(?:을|를|에)?\s*(?:기반으로|기반해|통해|통하여|활용해|활용하여|이용해|이용하여|적용해|적용하여|바탕으로)",
        body,
    )
    if m:
        cand = compact_cue_phrase(_strip_clause_particle(m.group(1)), max_len=24)
        cand = _strip_leading_subject_or_verb(cand)
        if len(cand) >= 2:
            return cand

    # Pattern 2: "...으로 / 로 ...하는" (never split '으로' into '으'+'로')
    m = re.search(
        r"([가-힣A-Za-z0-9·/\-]{2,}(?:\s+[가-힣A-Za-z0-9·/\-]{1,}){0,2}?)(?:으로|(?<!으)로)\s+[가-힣]{2,}",
        body,
    )
    if m:
        cand = compact_cue_phrase(_strip_leading_subject_or_verb(m.group(1)), max_len=24)
        if len(cand) >= 2 and not re.search(r"(?:목적|기준|대상|중심|수학적|근본적|지속적|체계적|효율적|자동적)$", cand):
            return cand

    return ""


def build_definition_cues(
    defn: str,
    box3: str,
    kws: list[str],
    title: str = "",
    cue_override: dict | None = None,
) -> str:
    """Build decoupled 3-cue assembly hint (목적 · 수단 · 유형) from definition text + overrides."""
    if cue_override:
        p = cue_override.get("purpose", "").strip()
        m = cue_override.get("means", "").strip()
        k = cue_override.get("kind", "").strip()
        if p and m and k:
            return f"`목적: {p}` · `수단: {m}` · `유형: {k}`"

    raw = strip_md_inline(defn)
    box_parts = [p.strip(" []") for p in re.split(r"\s*(?:→|↔)\s*", box3) if p.strip()]
    is_compare = "↔" in box3

    # 1. 목적: prefer extracting real purpose from definition text (NOT blindly copying box3)
    purpose = (cue_override or {}).get("purpose", "").strip()
    if not purpose:
        purpose = _extract_purpose_from_definition(raw)
    if not purpose and len(box_parts) >= 3 and not is_compare:
        last_box = box_parts[-1]
        if not last_box.startswith("비교축:") and last_box not in ("선택·적용 기준", "적용 기준", "상황별 적용") and ":" not in last_box:
            purpose = compact_cue_phrase(last_box, max_len=24)
    if not purpose:
        # Clean fallback from first clause of definition
        first_sent = re.split(r"(?<=다\.)\s+", re.sub(r"\s*\([^)]*\)", "", raw))[0]
        parts = re.split(r"(?:은|는)\s+", first_sent, maxsplit=1)
        body = parts[1] if len(parts) == 2 else first_sent
        purpose = compact_cue_phrase(_strip_leading_subject_or_verb(body), max_len=24)

    # 2. 수단: prefer extracting real means from definition text, then distinct keywords
    means = (cue_override or {}).get("means", "").strip()
    if not means:
        means = _extract_means_from_definition(raw)
    if not means and kws:
        clean_kws = [compact_cue_phrase(k, max_len=14) for k in kws]
        clean_kws = [k for k in clean_kws if k and k not in purpose]
        if clean_kws:
            means = compact_cue_phrase("·".join(clean_kws[:2]), max_len=24)
    if not means and len(box_parts) >= 2 and not is_compare:
        cand = compact_cue_phrase(box_parts[1], max_len=24)
        if cand and cand != purpose:
            means = cand
    if not means:
        means = compact_cue_phrase(kws[0] if kws else (box_parts[0] if box_parts else ""), max_len=24)

    # 3. 유형 cue
    kind = (cue_override or {}).get("kind", "").strip() or definition_kind(raw, title=title)

    return f"`목적: {purpose}` · `수단: {means}` · `유형: {kind}`"


def build_three_box_diagram(card: dict, keywords: list[str]) -> str:
    title = card.get("doc_title") or card.get("title", "")
    comp_text = card.get("components", "")
    cmp_text = card.get("comparison", "")
    is_compare = is_comparison_topic(title, cmp_text)

    if is_compare:
        sides = extract_comparison_sides(cmp_text)
        if len(sides) == 2:
            axes = extract_comparison_axes(cmp_text, max_axes=3)
            if axes:
                axis_str = "·".join(axes)
                if len(axis_str) > 18:
                    axis_str = "·".join(axes[:2])
                return f"[{sides[0]}]  ↔  [{sides[1]}]  →  [비교축: {axis_str}]"
            return f"[{sides[0]}]  ↔  [{sides[1]}]  →  [핵심 차이·적용]"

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
    splits = json.loads(SPLITS_JSON.read_text(encoding="utf-8")) if SPLITS_JSON.exists() else {}
    ring_priorities = (
        json.loads(PRIORITIES_JSON.read_text(encoding="utf-8"))
        if PRIORITIES_JSON.exists()
        else {}
    )
    anchor_overrides = load_anchor_overrides()
    chapters = json.loads((WORKSPACE_ROOT / "data/anchor_chapters.json").read_text())
    covered = set()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    used_override_ids = set()
    split_parent_ids = set(splits.keys())
    quality_warnings = []

    by_cat: dict[str, list[dict]] = defaultdict(list)
    total_tiers = Counter()
    for card in data["cards"]:
        cid = card["category_id"]
        card_id = card["id"]
        if card_id in splits:
            for s_idx, sub in enumerate(splits[card_id], start=1):
                split_id = f"{card_id}__{s_idx}"
                prio = ring_priorities.get(split_id) or load_subnote_priority(card.get("source_file", ""))
                total_tiers[prio] += 1
                entry = {
                    "id": split_id,
                    "_parent_id": card_id,
                    "category_id": cid,
                    "doc_title": sub["title"],
                    "title": sub["title"],
                    "definition": sub["definition"],
                    "keywords": sub.get("keywords", ""),
                    "mnemonics": sub.get("mnemonics", []),
                    "components": "",
                    "comparison": "",
                    "concept_diagram": "",
                    "source_file": card.get("source_file", ""),
                    "doc_url": card.get("doc_url", ""),
                    "_priority": prio,
                }
                by_cat[cid].append(entry)
        else:
            prio = ring_priorities.get(card_id) or load_subnote_priority(card.get("source_file", ""))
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
            "> **사용법**: 토픽명만 보고 빈 종이에 **① 정의 (1줄) ② 구성도 (네모 3개) ③ 키워드 (3개)**를 **2분 안에** 먼저 적은 뒤 펼쳐서 확인하세요. *(두음과 상세 답안은 링노트·서브노트 참고)*",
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
                title = (override.get("title") or c.get("doc_title") or c.get("title", "")).strip()
                # Escape HTML inside summary safely (keep Korean/symbols readable)
                title_disp = title.replace("<", "&lt;").replace(">", "&gt;")
                defn = override.get("definition") or one_line_definition(c.get("definition", ""), max_len=165)
                kws = override.get("keywords") or extract_keywords(c.get("keywords", ""), n=3)
                if not isinstance(kws, list) or len(kws) != 3:
                    raise ValueError(f"anchor keywords must contain exactly 3 items: {c['id']}")
                if "…" in defn:
                    defn = compact_anchor_definition(title, kws, c.get("definition", ""))
                if len(defn) > MAX_RECOMMENDED_DEFINITION_LEN:
                    quality_warnings.append(c["id"])
                kw_disp = " · ".join(f"`{k}`" for k in kws) if kws else "-"
                box3 = override.get("diagram") or build_three_box_diagram(c, kws)
                if len(re.findall(r"\[[^\[\]]+\]", box3)) != 3 or len(set(kws)) != 3:
                    raise ValueError(f"Expected three boxes and distinct keywords: {c['id']}")
                relref_path = sanitize_relref_path(c.get("doc_url", ""), c.get("source_file", ""), cat_id)

                anchor = c["id"]
                if anchor in covered or not re.fullmatch(r"[A-Za-z0-9_-]+", anchor):
                    raise ValueError(f"Invalid or duplicate topic id: {anchor}")
                covered.add(anchor)
                chapter = chapters[anchor]
                lines.append(f'<details id="{anchor}">')
                lines.append(f"<summary><strong>{idx_num:02d}. [{tier}] {title_disp}</strong></summary>")
                lines.append("")
                lines.append(f"- **1. 정의 (1줄)**: {defn}")
                lines.append(f"- **2. 구성도 (네모 3개)**: `{box3}`")
                lines.append(f"- **3. 키워드 (3개)**: {kw_disp}")
                lines.append(f'- **관련 교재**: {{{{< book-chapter "{cat_id}" "{chapter}" >}}}}')
                lines.append(f"- **원문**: [서브노트 보기]({{{{< relref \"{relref_path}\" >}}}})")
                lines.append("")
                lines.append("</details>")
                lines.append("")

        out_file = OUT_DIR / f"{cat_id}.md"
        out_file.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
        print(f"Wrote {out_file.relative_to(WORKSPACE_ROOT)} ({len(cards)} topics: A={cat_tiers['A']}, B={cat_tiers['B']}, C={cat_tiers['C']})")

    if set(chapters) != covered:
        raise ValueError(f"Unused chapter mappings: {set(chapters) - covered}")

    # Write _index.md
    idx_lines = [
        "---",
        'title: "3줄 앵커노트"',
        "bookCollapseSection: true",
        "weight: 2",
        "---",
        "",
        f"# 3줄 앵커노트 (전 토픽 {total_count}개 · 링노트 1:1 매칭)",
        "",
        "토픽명만 보고 **2분 안에 1교시 답안의 첫 뼈대**를 쓰는 훈련입니다. 복합 서브노트 62개를 나눠 링노트와 같은 주제로 구성했습니다.",
        "",
        "## 2분 ‘3줄 시작 틀’ 규칙",
        "",
        "토픽명에서 설명할 대상을 확인하고, 아래 **3칸**을 빈 종이에 채운 뒤 카드를 펼쳐 보세요.",
        "",
        "1. **정의 (1줄)** — 개념의 유형과 구별되는 기능·원리를 내 말로 한 문장에 적습니다.",
        "2. **구성도 (네모 3개)** — 절차는 화살표, 구성·대안은 분기나 병렬, 비교는 두 대상과 실제 비교 기준으로 표현합니다.",
        "3. **키워드 (3개)** — 토픽명에 나온 범위를 빠짐없이 덮고, 각각 본문 한 줄로 풀어 쓸 수 있는 용어를 고릅니다.",
        "",
        "3칸을 다 채운 뒤에는 키워드마다 설명 한 줄을 붙여 1교시 답안 본문으로 확장합니다.",
        "",
        "카드의 **관련 교재**를 누르면 해당 장의 첫 쪽으로 이동합니다. [전권 통합 색인과 연습문제](../../resources/books/index.html)에서도 개념을 검색할 수 있습니다.",
        "",
        "## 영역별 앵커노트 목록",
        "",
        f"총 **{total_count}개** 단일 토픽 수록 (서브노트 343개 기반, 복합 62개 분리 · **A급 {total_tiers['A']} · B급 {total_tiers['B']} · C급 {total_tiers['C']}**)",
        "",
        "| 영역 | 합계 | A급 | B급 | C급 | 학습 범위 |",
        "| :--- | ---: | ---: | ---: | ---: | :--- |",
        *index_rows,
        "",
        "## 추천 활용 순서",
        "",
        "1. 매일 **A급 2~3토픽**을 골라 토픽당 2분 동안 토픽명만 보고 3줄을 적습니다.",
        "2. 카드를 펼쳐 **정의의 핵심 원리, 도식의 화살표·비교 기준, 키워드의 범위**를 확인합니다.",
        "3. 빠졌거나 틀린 부분은 **서브노트 보기**에서 확인한 뒤, 카드를 다시 접고 그 부분을 써 봅니다.",
        "4. 전체 학습 흐름은 [기술사 단계별 학습 가이드]({{< relref \"/docs/posts/study-guide\" >}})를 참고하세요.",
        "",
    ]
    idx_file = OUT_DIR / "_index.md"
    idx_file.write_text("\n".join(idx_lines), encoding="utf-8")
    print(f"Wrote {idx_file.relative_to(WORKSPACE_ROOT)} (total={total_count}, tiers={dict(total_tiers)})")

    unused_override_ids = sorted(set(anchor_overrides) - used_override_ids - split_parent_ids)
    if unused_override_ids:
        raise ValueError(f"Unused anchor override ids: {', '.join(unused_override_ids)}")
    print(f"Applied {len(used_override_ids)} hand-curated anchor overrides (split parents={len(split_parent_ids)})")
    if quality_warnings:
        warning_counts = Counter(card_id.split("_", 1)[0] for card_id in quality_warnings)
        summary = ", ".join(f"{category}={count}" for category, count in sorted(warning_counts.items()))
        print(f"Definition length review needed: {len(quality_warnings)} topic(s) ({summary})")


if __name__ == "__main__":
    main()
