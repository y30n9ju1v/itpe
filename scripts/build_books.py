"""Rebuild the study PDFs with Asciidoctor, Playwright Chromium and Poppler."""
from html import escape
from pathlib import Path
import re
import json
import subprocess
import tempfile

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1] / 'static/resources/books'


SUBJECTS = ['정보전략 및 관리', '소프트웨어공학', '데이터처리', '컴퓨터시스템',
            '네트워크', '정보보안', '전산시스템 평가', '최신기술']
ROUTES = {
    '사업과 검수': [('발주', 1, 3), ('요구사항', 2, 2), ('시험', 2, 6), ('감리', 1, 5), ('판정', 7, 2)],
    '응답 지연': [('전송', 5, 3), ('인덱스', 3, 2), ('캐시', 4, 2), ('병목 측정', 7, 1)],
    '가용성': [('SLA', 1, 6), ('SLO', 2, 5), ('이중화', 4, 4), ('복구', 1, 7)],
    'AI 서비스': [('벡터 검색', 3, 10), ('RAG', 8, 3), ('도구 권한', 6, 5), ('공공 AX', 8, 6)],
    '데이터 관리': [('품질', 3, 6), ('개인정보', 6, 7), ('거버넌스', 1, 8), ('효과 검정', 1, 9)],
}


def chapter_index(page, pdf, pages, count):
    number = int(pdf.name[:2])
    records = {}
    sections = page.locator('.sect1').filter(has=page.locator('.practice'))
    for j in range(1, count + 1):
        section = sections.nth(j - 1)
        title = section.locator('h2').first.inner_text()
        topics = section.locator('h3,h4').all_text_contents()
        practice = section.locator('.practice')
        links = practice.locator('a').evaluate_all('items => items.map(a => a.href)')
        practice_text = practice.inner_text()
        question, answer = [
            escape(section.locator('.practice p').nth(k).inner_text().split(maxsplit=offset)[-1])
            for k, offset in enumerate((1, 2))
        ]
        year = re.search(r'[(]((?:정보관리|컴시응).*?회)[)]', practice_text)[1]
        start = max(n for n, text in enumerate(pages, 1) if text.lstrip().startswith(f'{j}장.'))
        exercise = next(n for n, text in enumerate(pages, 1) if f'종합 연습 {number:02}–{j:02}' in text)
        href = f'{pdf.parent.name}/{pdf.name}#page='
        names = ''.join(f'<li>{escape(t)}</li>' for t in topics)
        article = f"""<article data-book="{number}">
<small>{number:02} · {SUBJECTS[number - 1]}　/　{escape(year)}</small>
<h3>{escape(title)}</h3>
<div><a href="{href}{start}">본문 {start}쪽</a><a href="{href}{exercise}">종합 연습 {exercise}쪽</a>
<a href="{escape(links[0])}">기출 해설</a><a href="{escape(links[1])}">앵커노트</a><a href="{escape(links[2])}">서브노트</a></div>
<details><summary>문제 풀기</summary><p>{question}</p>
<details><summary>채점 기준 보기</summary><p>{answer}</p></details></details>
<details><summary>세부 주제</summary><ul>{names}</ul></details></article>"""
        records[number, j] = (href + str(start), article)
    return records


def make_index(records):
    template = Path(__file__).with_name('books_index.html').read_text()
    routes = []
    for title, steps in ROUTES.items():
        nodes = [f'<a href="{records[i, j][0]}">{i}권 {label}</a>' for label, i, j in steps]
        routes.append(f'<section><b>{title}</b>' + ' → '.join(nodes) + '</section>')
    options = [f'<option value="{n}">{n}권 {name}</option>' for n, name in enumerate(SUBJECTS, 1)]
    return (template.replace('<!-- routes -->', '\n'.join(routes))
            .replace('<!-- options -->', ''.join(options))
            .replace('<!-- chapters -->', '\n'.join(article for _, article in records.values())))


def render(page, book, staging, records, page_map, mapping):
    with tempfile.NamedTemporaryFile(dir=book, suffix='.html') as doc:
        subprocess.run(['asciidoctor', '--failure-level', 'WARN', '-a',
                        'stylesheet=book_print.css', '-o', doc.name, 'final_book.adoc'],
                       cwd=book, check=True)
        page.goto(Path(doc.name).as_uri())
        page.evaluate('document.fonts.ready')
        missing = page.locator('img').evaluate_all('imgs => imgs.filter(i => !i.naturalWidth).map(i => i.src)')
        if missing:
            raise ValueError(missing)
        count = len(list((book / 'chapters').glob('*.adoc'))) - 2
        for link in ('past-exams', 'anchor-notes', 'subnotes'):
            if page.locator(f'.practice a[href*="/docs/{link}/"]').count() != count:
                raise ValueError(f'{book}: expected {count} {link} links')
        anchor_urls = page.locator('.practice a[href*="/docs/anchor-notes/"]').evaluate_all(
            'links => links.map(link => link.href)')
        note = ROOT.parents[2] / 'content/docs/anchor-notes' / f'{book.name}.md'
        anchors = dict(re.findall(
            r'<details id="([^"]+)">\s*<summary><strong>(\d+)\.', note.read_text()))
        labels = page.locator('.practice a[href*="/docs/anchor-notes/"]').all_text_contents()
        subnote_urls = page.locator('.practice a[href*="/docs/subnotes/"]').evaluate_all(
            'links => links.map(link => link.href)')
        for j, url in enumerate(anchor_urls, 1):
            anchor = url.partition('#')[2]
            if (anchor not in anchors or mapping.get(anchor) != j
                    or not labels[j - 1].startswith(f'앵커노트 {anchors[anchor]} · ')
                    or f'/anchor-notes/{book.name.lower()}/#' not in url):
                raise ValueError(f'{book.name} chapter {j}: check anchor {url}')
            slug = anchor.removeprefix(book.name + '_').split('__')[0]
            source = ROOT.parents[2] / 'content/docs/subnotes' / book.name / f'{slug}.md'
            if not source.exists() or not subnote_urls[j - 1].endswith(f'/subnotes/{book.name.lower()}/{slug}/'):
                raise ValueError(f'{book.name} chapter {j}: check subnote for {anchor}')
        pdf = staging / f'{book.name}_Book.pdf'
        page.pdf(path=pdf, prefer_css_page_size=True, print_background=True,
                 outline=True, tagged=False)
        text = subprocess.check_output(['pdftotext', '-q', pdf, '-'], text=True)
        for marker in ('image::', '**', '|===', 'Unresolved directive', 'include::', '�'):
            if marker in text:
                raise ValueError(f'{pdf.name}: literal {marker}')
        pages = text.rstrip('\f').split('\f')
        chapters = [int(m[1]) for p in pages if (m := re.match(r'^\s*(\d+)장\.', p))]
        if chapters[-count:] != list(range(1, count + 1)):
            raise ValueError((pdf.name, chapters))
        print(pdf.name, len(pages), 'pages', count, 'exercises', flush=True)
        target = book / pdf.name
        records.update(chapter_index(page, target, pages, count))
        page_map[book.name] = {
            str(j): int(records[int(book.name[:2]), j][0].split('#page=')[1])
            for j in range(1, count + 1)
        }
        return pdf, target


def main():
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp, sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page()
        records = {}
        mapping = json.loads((ROOT.parents[2] / 'data/anchor_chapters.json').read_text())
        page_map = {}
        built = [render(page, f.parent, Path(tmp), records, page_map, mapping)
                 for f in sorted(ROOT.glob('0*/final_book.adoc'))]
        manifest = Path(tmp) / 'book_pages.json'
        manifest.write_text(json.dumps(page_map, indent=2) + '\n')
        built.append((manifest, ROOT.parents[2] / 'data/book_pages.json'))
        index = Path(tmp) / 'index.html'
        index.write_text(make_index(records))
        built.append((index, ROOT / 'index.html'))
        page.goto(index.as_uri())
        page.locator('input').fill('OLAP')
        assert page.locator('article:visible').count()
        browser.close()
        for source, target in built:
            source.replace(target)


if __name__ == '__main__':
    main()
