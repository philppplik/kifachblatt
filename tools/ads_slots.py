"""Ad slots for the KI Fachblatt magazine (first-party ads served by lp.kifachblatt.de).

Adds two invisible placeholders to every article page plus the ad loader.
Without an active campaign the loader leaves the placeholders empty and hides
them, so this pass changes nothing visible. Idempotent. Runs at the end of
tools/build.py; can also be run standalone: python3 tools/ads_slots.py <dir>
"""
import pathlib
import sys

LOADER = '<script async src="https://lp.kifachblatt.de/_ads/serve.js"></script>'
INLINE = '<div data-ad-slot="inline"></div>'
BOTTOM = '<div data-ad-slot="bottom"></div>'
SKIP = {'404.html', 'abmelden.html', 'cookies.html', 'impressum.html', 'werben.html',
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


def patch(text):
    """Return patched HTML, or None when nothing to do.

    Article pages: top (before the TL;DR box), sidebar (before the table of
    contents), inline (after 2nd paragraph), bottom (after the article).
    Hub and listing pages (home, topics, lists): top (start of main) and
    bottom (end of main).
    """
    changed = False
    if BODY_MARK in text:
        start = text.index(BODY_MARK)
        end = text.find('</article>', start)
        if end == -1:
            return None
        if 'data-ad-slot="inline"' not in text:
            pos, count = start, 0
            while count < 2:
                pos = text.find('</p>', pos, end)
                if pos == -1:
                    break
                pos += 4
                count += 1
            if count == 2:
                text = text[:pos] + INLINE + text[pos:]
                end += len(INLINE)
                changed = True
        if 'data-ad-slot="bottom"' not in text:
            text = text[:end] + '</article>' + BOTTOM + text[end + len('</article>'):]
            changed = True
        text, c = _add(text, 'top', '<div class="tldr">')
        changed = changed or c
        text, c = _add(text, 'sidebar', '<aside class="toc"')
        changed = changed or c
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
