#!/usr/bin/env python3
"""hreflang annotations for the German pages.

Adds de, de-DE, de-AT, de-CH and x-default for every indexable German page whose
canonical URL points at kifachblatt.de. Pages that already carry hreflang (the
English, Spanish and Dutch versions) keep their own complete set. Pages with
noindex, without canonical, or in the local preview stay untouched.

Runs at the end of tools/build.py; idempotent because the generators rewrite the
head of every page on each build.

Usage: python3 tools/hreflang.py [root, default .]
"""
import re
import sys
from pathlib import Path

BASE = 'https://kifachblatt.de'
LANGS = ['de', 'de-DE', 'de-AT', 'de-CH']
SKIP_DIRS = {'en', 'es', 'nl', 'assets', 'api', 'leadwall', 'report-archive'}
SKIP_FILES = {'404.html'}


def head_part(html):
    i = html.find('</head>')
    return html[:i] if i != -1 else html[:6000]


def annotate(path, url):
    block = ''.join('<link rel="alternate" hreflang="%s" href="%s">' % (l, url) for l in LANGS)
    block += '<link rel="alternate" hreflang="x-default" href="%s">' % url
    return block


def main(root='.'):
    root = Path(root)
    files = []
    for p in root.rglob('*.html'):
        rel = p.relative_to(root)
        if rel.parts and rel.parts[0] in SKIP_DIRS:
            continue
        if p.name in SKIP_FILES:
            continue
        files.append(p)
    changed = skipped = 0
    for p in files:
        try:
            html = p.read_text(encoding='utf-8')
        except Exception:
            continue
        head = head_part(html)
        if 'hreflang=' in head:
            skipped += 1
            continue
        m = href = None
        m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*>', head)
        if m:
            href = re.search(r'href=["\']([^"\']+)["\']', m.group(0))
        if not m or not href:
            skipped += 1
            continue
        url = href.group(1)
        if not url.startswith(BASE + '/'):
            skipped += 1
            continue
        if re.search(r'<meta name="robots" content="[^"]*noindex', head):
            skipped += 1
            continue
        new = html.replace(m.group(0), m.group(0) + annotate(p, url), 1)
        p.write_text(new, encoding='utf-8')
        changed += 1
    print('hreflang: %d pages annotated, %d skipped' % (changed, skipped))
    return changed


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
