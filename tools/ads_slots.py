"""Ad slots for the KI Fachblatt magazine (first-party ads served by lp.kifachblatt.de).

Adds two invisible placeholders to every article page plus the ad loader.
Without an active campaign the loader leaves the placeholders empty and hides
them, so this pass changes nothing visible. Idempotent. Runs at the end of
tools/build.py; can also be run standalone: python3 tools/ads_slots.py <dir>
"""
import pathlib
import re
import sys

LOADER = '<script async src="https://lp.kifachblatt.de/_ads/serve.js"></script>'
INLINE = '<div data-ad-slot="inline"></div>'
BOTTOM = '<div data-ad-slot="bottom"></div>'
SKIP = {'llm-kostenrechner.html', '404.html', 'abmelden.html', 'cookies.html', 'impressum.html', 'werben.html',
        'werbung.html', 'suche.html', 'korrekturen.html'}
BODY_MARK = '<div class="body" itemprop="articleBody">'


def _slot(name):
    return '<div data-ad-slot="%s"></div>' % name


def _add(text, name, marker, before=True):
    """Insert slot `name` at the first `marker`, unless it already exists."""
    if 'data-ad-slot="%s"' % name in text:
        return text, False
    i = text.find(marker)
    if i == -1:
        return text, False
    if not before:
        i += len(marker)
    return text[:i] + _slot(name) + text[i:], True


_NEXT_OK = re.compile(r'\s*<(p|h2|h3)[\s>]')


def _article(text):
    """Re-place the article slots. Returns (text, changed)."""
    orig = text
    # Clean slate for slots that move: inline family and the old sidebar slot.
    text = re.sub(r'<div data-ad-slot="(?:inline[23]?|sidebar)"></div>', '', text)
    start = text.index(BODY_MARK)
    end = text.find('</article>', start)
    if end == -1:
        return orig, False
    body = text[start:end]
    spots = [m.end() for m in re.finditer(r'</p>', body) if _NEXT_OK.match(body, m.end())]
    # Manual placements survive every build and suppress automatic inline slots.
    if ' data-manual' in body:
        spots = []
    n = len(spots)
    picks = []
    if n >= 4:
        picks.append(('inline', spots[max(1, n // 3)]))
        picks.append(('inline2', spots[max(2, 2 * n // 3)]))
    elif n >= 2:
        picks.append(('inline', spots[1]))
    if n >= 18:
        picks.append(('inline3', spots[max(3, n * 5 // 6)]))
    # Keep slots apart and unique.
    used, final = [], []
    for name, pos in picks:
        if all(abs(pos - u) > 600 for u in used):
            used.append(pos)
            final.append((name, pos))
    for name, pos in sorted(final, key=lambda x: -x[1]):
        body = body[:pos] + _slot(name) + body[pos:]
    text = text[:start] + body + text[end:]
    if 'data-ad-slot="bottom"' not in text:
        text = text.replace('</article>', '</article>' + BOTTOM, 1)
    text, _ = _add(text, 'top', '<div class="tldr">')
    # Skyscraper lives inside the table-of-contents column (a bare sibling would break the grid).
    if 'data-ad-slot="skyscraper"' not in text:
        i = text.find('<aside class="toc"')
        j = text.find('</aside>', i) if i != -1 else -1
        if j != -1:
            text = text[:j] + _slot('skyscraper') + text[j:]
    return text, text != orig


def patch(text):
    """Return patched HTML, or None when nothing to do.

    Article pages: top (before the TL;DR box), inline / inline2 (after about a
    third / two thirds of the paragraphs), inline3 (long articles only),
    skyscraper (inside the contents column) and bottom (after the article).
    Hub and listing pages: top (start of main) and bottom (end of main).
    """
    changed = False
    if BODY_MARK in text:
        text, changed = _article(text)
    elif '<main id="main">' in text and '</main>' in text and 'kfbf' in text:
        text, c = _add(text, 'top', '<main id="main">', before=False)
        changed = changed or c
        text, c = _add(text, 'bottom', '</main>')
        changed = changed or c
    else:
        return None
    if LOADER not in text and '</body>' in text:
        text = text.replace('</body>', LOADER + '</body>', 1)
        changed = True
    return text if changed else None


def main(out):
    out = pathlib.Path(out).resolve()
    patched = 0
    for f in sorted(out.rglob('*.html')):
        rel = f.relative_to(out)
        if any(part.startswith('.') for part in rel.parts):
            continue
        name = f.name
        if (name in SKIP or name.endswith(('-anmelden.html', '-bestaetigt.html'))
                or name.startswith('datenschutz')):
            continue
        new = patch(f.read_text(encoding='utf-8'))
        if new is not None:
            f.write_text(new, encoding='utf-8')
            patched += 1
    print('ads_slots: %d page(s) patched' % patched)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
