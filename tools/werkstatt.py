"""Local-only fixture. Does not enter the publication, search or sitemap pipeline."""
from pathlib import Path
import json
import re
from threading import Lock
from html import escape
import article_blocks as blocks
import build
import quellen

render_lock = Lock()


def sample():
    a = json.loads(Path('docs/beispiel.json').read_text(encoding='utf8'))
    blocks.validate(a['body'])
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', a['slug']):
        raise ValueError('Ungültiger Slug')
    if any(not s['url'].startswith('https://') for s in a['sources']):
        raise ValueError('Quellen brauchen HTTPS')
    # The static generator stores its citation counters at module level.
    with render_lock:
        build.CITE.update(n=len(a['sources']), ids={}, seq=0)
        body, toc = build.body_html(a)
        body = quellen.install(body, a['sources'])
    page = Path('halluzinationen.html').read_text(encoding='utf8')
    top = page[page.index('<body>'):page.index('<main id="main">')]
    bottom = page[page.index('</main>'):]
    nav = ''.join(f'<a href="#{key}">{escape(title)}</a>' for key,title in toc)
    refs = ''.join(f'<li id="q{i}"><a href="{escape(s["url"])}">{escape(s["title"])}</a></li>'
                   for i,s in enumerate(a['sources'],1))
    return f'''<!doctype html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Artikelwerkstatt | KI Fachblatt</title>
<link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/assets/monetization/consent.css">
<link rel="stylesheet" href="/assets/magazin/site.css"><link rel="stylesheet" href="/assets/magazin/article.css">
<script defer src="/assets/magazin/site.js"></script></head>{top}
<main id="main"><div class="wrap"><article class="workshop">
<div class="art-head"><div class="cap">Artikelwerkstatt · Lokale Vorschau</div>
<h1>{escape(a["title"])}</h1><p class="deck">{escape(a["dek"])}</p></div>
{blocks.GUIDE.format(slug=a["slug"])}
<div class="art"><aside class="toc" aria-label="Inhalt"><b>Inhalt</b>{nav}</aside>
<div class="body" itemprop="articleBody">{body}<h2>Weiterlesen</h2><ol class="refs">{refs}</ol></div>
</div></article></div>{bottom}'''
