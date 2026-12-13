#!/usr/bin/env python3
"""Generate A4 10-up (2x5) double-sided ultra-concise, large-font study ring-note PDFs.

Each 105x59.4mm card shows only what matters for fast memorization at readable size:
1. Title + 3 review checkboxes
2. Primary mnemonic (두음) in a highlighted box
3. Short one-sentence core definition
4. Key exam keywords as clean pills/tags
"""

import html
import json
import re
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
DATA_JSON = WORKSPACE_ROOT / "static" / "flashcards" / "data.json"
SPLITS_JSON = WORKSPACE_ROOT / "scripts" / "ring_note_splits.json"
OUT_DIR = WORKSPACE_ROOT / "static" / "resources" / "ring-notes"
TMP_HTML_DIR = Path("/tmp/itpe-ring-notes-html")


def clean_latex_math(text: str) -> str:
    """Convert common inline LaTeX math snippets to clean Unicode for print."""
    def _rep(m: re.Match) -> str:
        s = m.group(1)
        replacements = [
            (r"\\times", "×"),
            (r"\\cdot", "·"),
            (r"\\lambda", "λ"),
            (r"\\rightarrow", "→"),
            (r"\\infty", "∞"),
            (r"\\le", "≤"),
            (r"\\ge", "≥"),
            (r"\\neq", "≠"),
            (r"\\approx", "≈"),
            (r"\\mu", "μ"),
            (r"\\sigma", "σ"),
            (r"\\theta", "θ"),
            (r"\\alpha", "α"),
            (r"\\beta", "β"),
            (r"\\Delta", "Δ"),
            (r"\\sum", "Σ"),
            (r"\\frac\{([^}]+)\}\{([^}]+)\}", r"(\1)/(\2)"),
        ]
        for pat, dst in replacements:
            s = re.sub(pat, dst, s)
        return s.replace("{", "").replace("}", "").strip()

    return re.sub(r"\$([^$]+)\$", _rep, text)


def md_inline_to_html(text: str) -> str:
    text = clean_latex_math(text)
    text = text.replace("<br>", " ").replace("&nbsp;", " ")
    text = re.sub(r"\s+", " ", text).strip()
    text = text.replace("`", "")
    text = html.escape(text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    return text


def clean_plain(text: str) -> str:
    text = clean_latex_math(text)
    text = text.replace("<br>", " ").replace("&nbsp;", " ")
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def auto_bold_keywords(def_text: str, kw_text: str, max_bold: int = 4) -> str:
    """If definition lacks **bold** markers, highlight up to max_bold exam keywords found in it."""
    if "**" in def_text or not kw_text:
        return def_text
    plain_kw = clean_plain(kw_text)
    raw_parts = re.split(r"[,/]", plain_kw)
    candidates: list[str] = []
    for p in raw_parts:
        p = p.strip()
        if not p:
            continue
        # Extract both outer phrase and inner parenthetical term if meaningful
        base = re.sub(r"\s*\([^)]*\)", "", p).strip()
        if len(base) >= 2:
            candidates.append(base)
        for inner in re.findall(r"\(([^)]+)\)", p):
            inner = inner.strip()
            if 2 <= len(inner) <= 18 and not re.search(r"[·→]", inner):
                candidates.append(inner)
    # Deduplicate and sort longest-first so longer terms match before substrings
    seen: set[str] = set()
    ordered: list[str] = []
    for c in sorted(candidates, key=len, reverse=True):
        if c not in seen:
            seen.add(c)
            ordered.append(c)

    result = def_text
    count = 0
    for term in ordered:
        if count >= max_bold:
            break
        # Avoid matching inside already bolded spans
        parts = re.split(r"(\*\*[^*]+\*\*)", result)
        matched = False
        for i in range(0, len(parts), 2):
            if term in parts[i]:
                parts[i] = parts[i].replace(term, f"**{term}**", 1)
                matched = True
                break
        if matched:
            result = "".join(parts)
            count += 1
    return result


def short_definition(text: str, kw_text: str = "", max_len: int = 185) -> str:
    first_seg = clean_latex_math(text.split("<br>")[0].strip())
    first_seg = auto_bold_keywords(first_seg, kw_text)
    if len(clean_plain(first_seg)) <= max_len:
        return md_inline_to_html(first_seg)
    for sep in (". ", "다. ", "다.", "며, ", "으로, "):
        idx = first_seg.find(sep)
        if 28 <= idx <= max_len:
            cut = first_seg[: idx + (1 if sep.startswith("다") else 0)].rstrip(", ")
            return md_inline_to_html(cut)
    cut = first_seg[:max_len]
    if cut.count("**") % 2 == 1:
        cut = cut[: cut.rfind("**")]
    cut = cut.rsplit(" ", 1)[0].rstrip(",·: ")
    return md_inline_to_html(cut)


def compact_mnemonic(item: str) -> str:
    """Keep full initial decoding readable in 1-2 slim lines without '...' truncation."""
    s = re.sub(r"^-\s*", "", item.strip()).rstrip("| ").strip()
    s = s.replace("➔", "→")
    # Strip trailing commentary after em-dash when long
    if len(clean_plain(s)) > 62 and " — " in s:
        s = s.split(" — ", 1)[0].strip()
        if s.count("(") > s.count(")"):
            s += ")"
    # Compact redundant English words right after Korean terms when still long
    if len(clean_plain(s)) > 68:
        s = re.sub(r"([가-힣])\s+[A-Za-z][A-Za-z0-9&/\- ]{2,22}(?=[,·)→])", r"\1", s)
        s = re.sub(r"\s*\([^()]{1,20}\)", lambda m: m.group(0) if ":" in m.group(0) else "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def parse_mnemonics(mnemonics: list[str], max_items: int = 2) -> list[str]:
    if not mnemonics:
        return []
    out: list[str] = []
    total_chars = 0
    for item in mnemonics[:max_items]:
        cleaned = compact_mnemonic(item)
        if not cleaned:
            continue
        plain_len = len(clean_plain(cleaned))
        # Always include 1st mnemonic; include 2nd only if both fit cleanly in <= 115 chars
        if out and (total_chars + plain_len > 115):
            break
        out.append(md_inline_to_html(cleaned))
        total_chars += plain_len
    return out


def parse_keyword_pills(kw_text: str, max_pills: int = 5) -> list[str]:
    plain = clean_plain(kw_text)
    if not plain:
        return []
    # Split on commas outside parentheses
    parts = [p.strip() for p in re.split(r",\s*(?![^()]*\))", plain) if p.strip()]
    pills = []
    for p in parts[:max_pills]:
        # Keep each pill concise (strip long parenthetical explanations if > 22 chars)
        if len(p) > 22:
            p = re.sub(r"\s*\([^)]*\)", "", p).strip()
        if p:
            pills.append(html.escape(p))
    return pills


def render_study_card(card: dict, card_num: str = "") -> str:
    if card.get("is_empty"):
        return """
        <div class="card card-empty">
          <div class="punch-hole"></div>
          <div class="card-header">
            <span class="card-title-empty">메모</span>
            <div class="checks"><span class="check-box"></span><span class="check-box"></span><span class="check-box"></span></div>
          </div>
          <div class="empty-grid"></div>
        </div>"""

    title = html.escape(card.get("doc_title") or card.get("title", ""))
    kw_raw = card.get("keywords", "")
    def_html = short_definition(card.get("definition", ""), kw_text=kw_raw, max_len=185)
    pills = parse_keyword_pills(kw_raw, max_pills=5)
    mnemonic_items = parse_mnemonics(card.get("mnemonics") or [], max_items=2)

    num_badge = f'<span class="card-num">{card_num}</span>' if card_num else ""
    pills_html = "".join(f'<span class="kw-pill">{p}</span>' for p in pills)
    kw_block = f'<div class="kw-wrap">{pills_html}</div>' if pills_html else ""
    if mnemonic_items:
        m_rows = "".join(f'<div class="m-row">{m}</div>' for m in mnemonic_items)
        mnemonic_block = f'<div class="mnemonic-box">{m_rows}</div>'
    else:
        mnemonic_block = ""

    return f"""
    <div class="card">
      <div class="punch-hole"></div>
      <div class="card-header">
        {num_badge}
        <span class="card-title">{title}</span>
        <div class="checks">
          <span class="check-box"></span>
          <span class="check-box"></span>
          <span class="check-box"></span>
        </div>
      </div>
      <div class="study-body">
        <div class="def-box">{def_html}</div>
        {kw_block}
        {mnemonic_block}
      </div>
    </div>"""


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <title>{doc_title}</title>
  <style>
    @page {{
      size: A4 portrait;
      margin: 0;
    }}
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}
    html, body {{
      width: 210mm;
      background: #ffffff;
      color: #0f172a;
      font-family: "Apple SD Gothic Neo", "Pretendard", "Noto Sans KR", -apple-system, sans-serif;
      word-break: keep-all;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}
    .page {{
      width: 210mm;
      height: 297mm;
      display: grid;
      grid-template-columns: repeat(2, 105mm);
      grid-template-rows: repeat(5, 59.4mm);
      page-break-after: always;
      break-after: page;
      position: relative;
      overflow: hidden;
    }}
    .page:last-child {{
      page-break-after: auto;
      break-after: auto;
    }}
    .card {{
      width: 105mm;
      height: 59.4mm;
      position: relative;
      overflow: hidden;
    }}
    .card:nth-child(odd) {{
      border-right: 0.25mm dashed #94a3b8;
    }}
    .card:nth-child(-n+8) {{
      border-bottom: 0.25mm dashed #94a3b8;
    }}

    /* 링 펀칭 구멍 가이드 마크 */
    .punch-hole {{
      position: absolute;
      top: 9.2mm;
      width: 5.5mm;
      height: 5.5mm;
      border: 0.25mm dashed #94a3b8;
      border-radius: 50%;
      pointer-events: none;
    }}
    .punch-hole::before, .punch-hole::after {{
      content: "";
      position: absolute;
      background: #94a3b8;
    }}
    .punch-hole::before {{
      width: 3mm; height: 0.2mm; top: 50%; left: 50%; transform: translate(-50%, -50%);
    }}
    .punch-hole::after {{
      width: 0.2mm; height: 3mm; top: 50%; left: 50%; transform: translate(-50%, -50%);
    }}
    .page-front .punch-hole {{
      left: 9.5mm;
      transform: translate(-50%, -50%);
    }}
    .page-back .punch-hole {{
      right: 9.5mm;
      transform: translate(50%, -50%);
    }}

    /* 상단 헤더 */
    .card-header {{
      position: absolute;
      top: 4.8mm;
      height: 8.2mm;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 1.4mm;
      border-bottom: 0.4mm solid #94a3b8;
      padding-bottom: 0.7mm;
    }}
    .page-front .card-header {{
      left: 14.2mm;
      right: 5.5mm;
    }}
    .page-back .card-header {{
      left: 5.5mm;
      right: 14.2mm;
    }}
    .card-num {{
      font-size: 7.8pt;
      font-weight: 800;
      color: #ffffff;
      background: #334155;
      padding: 0.4mm 1.4mm;
      border-radius: 0.8mm;
      flex-shrink: 0;
      letter-spacing: 0.02em;
    }}
    .card-title {{
      font-size: 10.6pt;
      font-weight: 800;
      color: #0f172a;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      flex: 1;
      min-width: 0;
    }}
    .card-title-empty {{
      font-size: 8pt;
      font-weight: 700;
      color: #94a3b8;
    }}
    .checks {{
      display: flex;
      align-items: center;
      gap: 1.1mm;
      flex-shrink: 0;
    }}
    .check-box {{
      display: inline-block;
      width: 2.5mm;
      height: 2.5mm;
      border: 0.25mm solid #94a3b8;
      border-radius: 0.4mm;
    }}

    /* 본문: 토픽명·정의가 주인공(70%+), 키워드·두음은 맨 아래 슬림 보조 */
    .study-body {{
      position: absolute;
      top: 13.8mm;
      left: 5.5mm;
      right: 5.5mm;
      bottom: 4.3mm;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 1.1mm;
      overflow: hidden;
    }}
    .def-box {{
      font-size: 9.8pt;
      font-weight: 500;
      line-height: 1.38;
      color: #0f172a;
      padding: 0.2mm 0.3mm 0 0.3mm;
      flex: 1;
      overflow: hidden;
    }}
    .def-box strong {{
      font-weight: 800;
      color: #1e3a8a;
      background: #eff6ff;
      padding: 0 0.35mm;
      border-radius: 0.4mm;
    }}
    .kw-wrap {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.75mm;
      flex-shrink: 0;
    }}
    .kw-pill {{
      font-size: 7.1pt;
      font-weight: 700;
      color: #334155;
      background: #f1f5f9;
      padding: 0.25mm 1.25mm;
      border-radius: 0.7mm;
      white-space: nowrap;
    }}
    .mnemonic-box {{
      font-size: 6.7pt;
      line-height: 1.24;
      color: #475569;
      background: #fefce8;
      border-left: 0.65mm solid #eab308;
      padding: 0.35mm 1.15mm;
      border-radius: 0.4mm;
      flex-shrink: 0;
    }}
    .mnemonic-box strong {{
      color: #854d0e;
      font-weight: 800;
    }}
    .m-row {{
      overflow: hidden;
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
    }}
    .m-row + .m-row {{
      margin-top: 0.25mm;
    }}
    .m-row::before {{
      content: "🧠 ";
      font-size: 6.3pt;
    }}

    /* 빈 여분 카드 */
    .empty-grid {{
      position: absolute;
      top: 14.8mm; left: 6mm; right: 6mm; bottom: 5.5mm;
      background-image:
        linear-gradient(to right, #e2e8f0 0.2mm, transparent 0.2mm),
        linear-gradient(to bottom, #e2e8f0 0.2mm, transparent 0.2mm);
      background-size: 5mm 5mm;
    }}
  </style>
</head>
<body>
{pages_html}
</body>
</html>
"""


def main() -> None:
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    splits = json.loads(SPLITS_JSON.read_text(encoding="utf-8")) if SPLITS_JSON.exists() else {}
    categories = data["categories"]
    cards_by_cat: dict[str, list[dict]] = {cid: [] for cid in categories}
    split_count = 0
    for card in data["cards"]:
        cid = card.get("category_id")
        if cid not in cards_by_cat:
            continue
        card_id = card.get("id", "")
        if card_id in splits:
            split_count += 1
            for sub in splits[card_id]:
                cards_by_cat[cid].append({
                    "category_id": cid,
                    "doc_title": sub["title"],
                    "title": sub["title"],
                    "definition": sub["definition"],
                    "keywords": sub.get("keywords", ""),
                    "mnemonics": sub.get("mnemonics", []),
                })
        else:
            cards_by_cat[cid].append(card)
    print(f"Applied {split_count} bundled-topic splits from {SPLITS_JSON.name}")

    TMP_HTML_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    total = 0
    for cid in sorted(cards_by_cat.keys()):
        cards = list(cards_by_cat[cid])
        count = len(cards)
        total += count

        cat_prefix = cid.split("_")[0]
        numbered = [(c, f"{cat_prefix}-{idx:02d}") for idx, c in enumerate(cards, start=1)]
        rem = len(numbered) % 20
        if rem:
            numbered.extend([({"is_empty": True}, "") for _ in range(20 - rem)])

        pages: list[str] = []
        for page_idx, i in enumerate(range(0, len(numbered), 10)):
            chunk = numbered[i : i + 10]
            cls = "page-front" if (page_idx % 2 == 0) else "page-back"
            cards_html = "".join(render_study_card(c, num) for c, num in chunk)
            pages.append(f'<div class="page {cls}">{cards_html}</div>')

        html_path = TMP_HTML_DIR / f"{cid}.html"
        doc_title = categories[cid].get("name", cid)
        html_path.write_text(
            HTML_TEMPLATE.format(doc_title=doc_title, pages_html="\n".join(pages)),
            encoding="utf-8",
        )
        print(f"HTML ready: {cid} ({count} subnotes, {len(pages)} pages / {len(pages)//2} sheets)")
    print(f"Total subnote cards: {total}")


if __name__ == "__main__":
    main()
