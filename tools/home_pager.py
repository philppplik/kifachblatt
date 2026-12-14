"""Numbered archive paths; page one is always the canonical homepage."""
from html import escape
from pathlib import Path
import re

ANCHOR = '#archiv'

def route(page):
    return '/' if page == 1 else f'/thema/archiv/{page}/'


def pager(page, total):
    if total <= 1:
        return ''
    chosen = sorted({1, total, *range(max(1, page-1), min(total, page+1)+1)})
    nums, prev = [], 0
    for num in chosen:
        if num > prev + 1:
            nums.append('<span class="hp-gap" aria-hidden="true">…</span>')
        nums.append(f'<span aria-current="page" aria-label="Seite {num}">{num}</span>' if num == page else
                    f'<a href="{route(num)}{ANCHOR}" aria-label="Seite {num}">{num}</a>')
        prev = num
    back = f'<a rel="prev" href="{route(page-1)}{ANCHOR}">‹ Neuere</a>' if page > 1 else ''
    forward = f'<a rel="next" href="{route(page+1)}{ANCHOR}">Ältere ›</a>' if page < total else ''
    return ('<nav class="hp-pager" aria-label="Archivseiten">'
            f'<span>Seite {page} von {total}</span><div class="hp-actions">{back}{forward}</div>'
            f'<div class="hp-numbers">{"".join(nums)}</div></nav>')


def write_pages(root, chunks, render):
    """Update only owned paths, removing orphaned pages after a collection shrinks."""
    archive = Path(root) / 'thema' / 'archiv'
    archive.mkdir(parents=True, exist_ok=True)
    for n, chunk in enumerate(chunks, 2):
        f = archive / str(n) / 'index.html'
        f.parent.mkdir(exist_ok=True)
        f.write_text(render(n, chunk), encoding='utf-8')
    for child in archive.iterdir():
        if re.fullmatch(r'[2-9]|[1-9][0-9]+', child.name) and child.is_dir() and int(child.name) >= len(chunks) + 2:
            f = child / 'index.html'
            if f.exists() and 'id="archiv"' in f.read_text(encoding='utf-8'):
                f.unlink()
                if not any(child.iterdir()): child.rmdir()


def archive_intro(label, title, detail, heading='Archiv'):
    return (f'<div class="hp-archive-intro"><a href="/{ANCHOR}">← Zur aktuellen Ausgabe</a>'
            f'<p class="hp-kicker">{escape(label)} · {escape(heading)}</p><h1>{escape(title)}</h1>'
            f'<p>{escape(detail)}</p></div>')
