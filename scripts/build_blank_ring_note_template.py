#!/usr/bin/env python3
"""Generate A4 10-up (2x5) double-sided blank handwriting ring-note template PDF.

Exact dimensions & punch-hole alignment match scripts/build_ring_notes.py:
  - A4 portrait (210mm x 297mm), 0mm margin
  - 10 cards per page (105mm x 59.4mm each), dashed cut lines
  - Mirrored punch-hole guides (front: left 9.5mm, back: right 9.5mm; top 9.2mm)

Pages:
  - Pages 1-2 (Sheet 1, Front/Back): Ruled blank lines (라벨 없는 깔끔한 빈 줄 7줄)
  - Pages 3-4 (Sheet 2, Front/Back): Free 4mm grid card (도식·표 자유 필기용 모눈)

Output:
  static/resources/ring-notes/00_Blank_Template.pdf
"""

import subprocess
import tempfile
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
OUT_PDF = WORKSPACE_ROOT / "static" / "resources" / "ring-notes" / "00_Blank_Template.pdf"
CHROME_BIN = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <title>기술사 수기 링노트 양식 (A4 10분할 양면)</title>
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
      color: #334155;
      font-family: "Apple SD Gothic Neo", "Pretendard", "Noto Sans KR", -apple-system, sans-serif;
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

    /* 링 펀칭 구멍 가이드 마크 (build_ring_notes.py 와 100% 동일 좌표) */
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

    /* 상단 헤더: 번호칸 + 등급 선택(A/B/C) + 토픽명 빈칸 + 1·2·3 체크박스 */
    .card-header {{
      position: absolute;
      top: 4.8mm;
      height: 8.2mm;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 1.3mm;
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
    .num-blank {{
      width: 9.5mm;
      height: 4.2mm;
      border: 0.25mm solid #94a3b8;
      border-radius: 0.7mm;
      font-size: 5.5pt;
      color: #cbd5e1;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}
    .tier-pick {{
      display: inline-flex;
      align-items: center;
      gap: 0.5mm;
      flex-shrink: 0;
    }}
    .tier-dot {{
      width: 3.2mm;
      height: 3.2mm;
      border: 0.22mm solid #cbd5e1;
      border-radius: 50%;
      font-size: 5.2pt;
      font-weight: 700;
      color: #94a3b8;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      line-height: 1;
    }}
    .title-blank {{
      flex: 1;
      min-width: 0;
      font-size: 6.2pt;
      color: #cbd5e1;
      padding-left: 0.8mm;
      letter-spacing: 0.02em;
    }}
    .checks {{
      display: flex;
      align-items: center;
      gap: 0.85mm;
      flex-shrink: 0;
    }}
    .check-box {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 2.8mm;
      height: 2.8mm;
      border: 0.25mm solid #94a3b8;
      border-radius: 0.4mm;
      font-size: 5.2pt;
      font-weight: 700;
      color: #94a3b8;
      line-height: 1;
    }}

    /* 본문 영역 */
    .body-area {{
      position: absolute;
      top: 14.2mm;
      left: 5.5mm;
      right: 5.5mm;
      bottom: 4.2mm;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 1.4mm;
    }}

    /* 1) 줄노트형: 라벨 없이 깔끔한 빈 줄 7줄 */
    .ruled-lines {{
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding-top: 0.4mm;
    }}
    .write-line {{
      flex: 1;
      border-bottom: 0.22mm solid #cbd5e1;
    }}

    /* 2) 자유 모눈형: 전체 4mm 모눈 */
    .full-grid {{
      flex: 1;
      border: 0.25mm solid #cbd5e1;
      border-radius: 0.8mm;
      background-image:
        linear-gradient(to right, #e2e8f0 0.2mm, transparent 0.2mm),
        linear-gradient(to bottom, #e2e8f0 0.2mm, transparent 0.2mm);
      background-size: 4mm 4mm;
    }}
  </style>
</head>
<body>
{pages_html}
</body>
</html>
"""


def render_ruled_card() -> str:
    lines = "\n".join('          <div class="write-line"></div>' for _ in range(7))
    return f"""
    <div class="card">
      <div class="punch-hole"></div>
      <div class="card-header">
        <span class="num-blank"></span>
        <span class="tier-pick">
          <span class="tier-dot">A</span>
          <span class="tier-dot">B</span>
          <span class="tier-dot">C</span>
        </span>
        <span class="title-blank"></span>
        <div class="checks">
          <span class="check-box">1</span>
          <span class="check-box">2</span>
          <span class="check-box">3</span>
        </div>
      </div>
      <div class="body-area">
        <div class="ruled-lines">
{lines}
        </div>
      </div>
    </div>"""


def render_grid_card() -> str:
    return """
    <div class="card">
      <div class="punch-hole"></div>
      <div class="card-header">
        <span class="num-blank"></span>
        <span class="tier-pick">
          <span class="tier-dot">A</span>
          <span class="tier-dot">B</span>
          <span class="tier-dot">C</span>
        </span>
        <span class="title-blank"></span>
        <div class="checks">
          <span class="check-box">1</span>
          <span class="check-box">2</span>
          <span class="check-box">3</span>
        </div>
      </div>
      <div class="body-area">
        <div class="full-grid"></div>
      </div>
    </div>"""


def build_page(cls: str, card_fn) -> str:
    cards = "".join(card_fn() for _ in range(10))
    return f'<div class="page {cls}">{cards}</div>'


def main() -> None:
    pages = [
        build_page("page-front", render_ruled_card),
        build_page("page-back", render_ruled_card),
        build_page("page-front", render_grid_card),
        build_page("page-back", render_grid_card),
    ]
    html = HTML_TEMPLATE.format(pages_html="\n".join(pages))

    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmpdir:
        html_path = Path(tmpdir) / "blank_template.html"
        html_path.write_text(html, encoding="utf-8")
        cmd = [
            str(CHROME_BIN),
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--print-to-pdf-no-header",
            f"--print-to-pdf={OUT_PDF}",
            html_path.as_uri(),
        ]
        subprocess.run(cmd, check=True)
    print(f"Wrote {OUT_PDF.relative_to(WORKSPACE_ROOT)} ({OUT_PDF.stat().st_size:,} bytes, 4 pages)")


if __name__ == "__main__":
    main()
