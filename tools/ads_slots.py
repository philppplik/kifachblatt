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


def patch(text):
    """Return patched HTML for an article page, or None when nothing to do."""
    if BODY_MARK not in text:
        return None
    changed = False
    if 'data-ad-slot' not in text:
        start = text.index(BODY_MARK)
        end = text.find('</article>', start)
        if end == -1:
            return None
        # Inline placeholder after the second paragraph of the article body.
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
        # Bottom placeholder directly after the article.
        text = text[:end] + '</article>' + BOTTOM + text[end + len('</article>'):]
        changed = True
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
